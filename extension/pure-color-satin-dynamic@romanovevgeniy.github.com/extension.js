import Gio from 'gi://Gio';
import GLib from 'gi://GLib';
import Shell from 'gi://Shell';
import St from 'gi://St';
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {desiredScheme} from './schedule.js';

const CALENDAR = 'org.gnome.Calendar.desktop';
const SATIN = 'PureColor-Satin-Crisp';

export default class SatinDynamic extends Extension {
    enable() {
        this._settings = this.getSettings();
        this._interface = new Gio.Settings({schema_id: 'org.gnome.desktop.interface'});
        this._actors = new Map();
        this._active = true;
        this._currentDay = new Date().getDate();
        this._target = null;
        this._calendarActive = false;
        this._patchCalendar();
        this._settingSignal = this._settings.connect('changed', (_settings, key) => {
            if (key !== 'calendar-enabled') this._target = null;
            this._sync();
        });
        this._themeSignal = this._interface.connect('changed::icon-theme', () => this._sync());
        this._sync();
        // A single timer for all actors, also catches wake from suspend/time-zone changes.
        this._timer = GLib.timeout_add_seconds(GLib.PRIORITY_DEFAULT, 15, () => {
            this._sync();
            return GLib.SOURCE_CONTINUE;
        });
    }

    _patchCalendar() {
        const original = Shell.App.prototype.create_icon_texture;
        if (typeof original !== 'function') {
            console.warn('Pure Color Satin: calendar icon hook unavailable');
            return;
        }
        this._original = original;
        const extension = this;
        this._wrapper = function (size) {
            if (!extension._active || !extension._calendarActive || this.get_id() !== CALENDAR)
                return original.call(this, size);
            const gicon = extension._dayIcon(extension._currentDay);
            const actor = new St.Icon({gicon, icon_size: size});
            const app = this;
            const signal = actor.connect('destroy', () => extension._actors?.delete(actor));
            extension._actors.set(actor, {app, signal});
            return actor;
        };
        Shell.App.prototype.create_icon_texture = this._wrapper;
    }

    _dayIcon(day) {
        return Gio.FileIcon.new(Gio.File.new_for_path(
            GLib.build_filenamev([this.path, 'days', String(day) + '.png'])));
    }

    _restoreActors() {
        for (const [actor, record] of this._actors) {
            const {app, signal} = record;
            actor.disconnect(signal);
            // Existing actors remain Shell-owned; restore their regular themed icon.
            actor.gicon = app.get_app_info()?.get_icon() ?? Gio.ThemedIcon.new('org.gnome.Calendar');
        }
        this._actors.clear();
    }

    _refreshCalendar() {
        // BaseIcon's theme-change handler does not recreate existing St.Icon
        // actors. Refresh matching app icons explicitly, including dock delegates.
        const updated = new Set();
        const refresh = item => {
            if (!item || updated.has(item)) return;
            updated.add(item);
            if (item.app?.get_id?.() === CALENDAR && typeof item.icon?.update === 'function')
                item.icon.update();
        };
        const controls = Main.overview?._overview?._controls ?? Main.overview?._controls;
        const display = controls?._appDisplay;
        for (const item of display?._orderedItems ?? []) refresh(item);
        for (const folder of display?._folderIcons ?? []) {
            const apps = folder.view?._orderedItems ?? [];
            for (const item of apps) refresh(item);
            if (apps.some(item => item.app?.get_id?.() === CALENDAR))
                folder.icon?.update?.();
        }
        // Dash to Dock is not owned by Main.overview; search existing stage
        // actors once on enable/disable, not on every timer tick.
        const pending = [global.stage];
        while (pending.length) {
            const actor = pending.pop();
            if (!actor) continue;
            refresh(actor);
            refresh(actor._delegate);
            for (const child of actor.get_children?.() ?? []) pending.push(child);
        }
    }

    _sync() {
        const now = new Date();
        const enabled = this._settings.get_boolean('calendar-enabled') &&
            this._interface.get_string('icon-theme') === SATIN && !!this._wrapper;
        if (enabled !== this._calendarActive) {
            this._calendarActive = enabled;
            if (!enabled)
                this._restoreActors();
            this._refreshCalendar();
        }
        if (this._currentDay !== now.getDate()) {
            this._currentDay = now.getDate();
            if (this._calendarActive) {
                const icon = this._dayIcon(this._currentDay);
                for (const actor of this._actors.keys())
                    actor.gicon = icon;
            }
        }
        if (!this._settings.get_boolean('appearance-enabled')) {
            this._target = null;
            return;
        }
        const s = this._settings;
        const target = desiredScheme(now, {
            mode: s.get_string('schedule-mode'),
            locationSet: s.get_boolean('solar-location-set'),
            latitude: s.get_double('latitude'),
            longitude: s.get_double('longitude'),
            lightMinute: s.get_int('light-minute'),
            darkMinute: s.get_int('dark-minute'),
        });
        // Only write at transitions (or settings changes), preserving manual overrides
        // until the next scheduled boundary. No writes when the value is unchanged.
        if (target !== this._target) {
            this._target = target;
            if (this._interface.get_string('color-scheme') !== target &&
                this._interface.is_writable('color-scheme'))
                this._interface.set_string('color-scheme', target);
        }
    }

    disable() {
        this._active = false;
        if (this._timer)
            GLib.source_remove(this._timer);
        this._settings.disconnect(this._settingSignal);
        this._interface.disconnect(this._themeSignal);
        if (this._wrapper && Shell.App.prototype.create_icon_texture === this._wrapper)
            Shell.App.prototype.create_icon_texture = this._original;
        this._restoreActors();
        if (this._calendarActive)
            this._refreshCalendar();
        this._timer = 0;
        this._calendarActive = false;
        this._actors = this._settings = this._interface = this._wrapper = this._original = null;
        // Deliberately leave the current color scheme unchanged.
    }
}
