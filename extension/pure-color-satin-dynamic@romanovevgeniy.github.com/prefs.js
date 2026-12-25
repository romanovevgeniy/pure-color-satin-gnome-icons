import Adw from 'gi://Adw';
import Gio from 'gi://Gio';
import Gtk from 'gi://Gtk';
import {ExtensionPreferences} from 'resource:///org/gnome/Shell/Extensions/js/extensions/prefs.js';

function switchRow(group, settings, key, title, subtitle) {
    const row = new Adw.SwitchRow({title, subtitle});
    settings.bind(key, row, 'active', Gio.SettingsBindFlags.DEFAULT);
    group.add(row);
    return row;
}

function spin(min, max, step, digits, value) {
    return new Gtk.SpinButton({
        adjustment: new Gtk.Adjustment({lower: min, upper: max, step_increment: step, page_increment: step * 10, value}),
        digits, numeric: true, valign: Gtk.Align.CENTER,
    });
}

function timeRow(group, settings, key, title) {
    const value = settings.get_int(key);
    const row = new Adw.ActionRow({title});
    const h = spin(0, 23, 1, 0, Math.floor(value / 60));
    const m = spin(0, 59, 1, 0, value % 60);
    h.set_tooltip_text('Hours (0–23)');
    m.set_tooltip_text('Minutes (0–59)');
    const change = () => settings.set_int(key, h.get_value_as_int() * 60 + m.get_value_as_int());
    h.connect('value-changed', change);
    m.connect('value-changed', change);
    row.add_suffix(h);
    row.add_suffix(new Gtk.Label({label: ':', valign: Gtk.Align.CENTER}));
    row.add_suffix(m);
    group.add(row);
}

function coordinateRow(group, settings, key, title, min, max) {
    const row = new Adw.ActionRow({title});
    const field = spin(min, max, 0.1, 3, settings.get_double(key));
    settings.bind(key, field, 'value', Gio.SettingsBindFlags.DEFAULT);
    row.add_suffix(field);
    group.add(row);
}

export default class SatinDynamicPrefs extends ExtensionPreferences {
    fillPreferencesWindow(window) {
        const settings = this.getSettings();
        const page = new Adw.PreferencesPage({title: 'Pure Color Satin', icon_name: 'preferences-desktop-appearance-symbolic'});
        window.add(page);
        const features = new Adw.PreferencesGroup({title: 'Features'});
        page.add(features);
        switchRow(features, settings, 'calendar-enabled', 'Live calendar', 'Show today’s date when Pure Color Satin is the active icon theme.');
        switchRow(features, settings, 'appearance-enabled', 'Automatic appearance', 'Switch GNOME’s system color scheme on schedule.');

        const schedule = new Adw.PreferencesGroup({title: 'Appearance schedule'});
        page.add(schedule);
        const modes = ['fixed', 'solar'];
        const row = new Adw.ComboRow({title: 'Schedule', model: Gtk.StringList.new(['Fixed local times', 'Sunrise and sunset'])});
        row.selected = modes.indexOf(settings.get_string('schedule-mode'));
        row.connect('notify::selected', () => settings.set_string('schedule-mode', modes[row.selected]));
        schedule.add(row);

        const times = new Adw.PreferencesGroup({title: 'Fixed times', description: 'Local 24-hour time. Also used as fallback if solar coordinates are not confirmed.'});
        page.add(times);
        timeRow(times, settings, 'light-minute', 'Light appearance');
        timeRow(times, settings, 'dark-minute', 'Dark appearance');

        const location = new Adw.PreferencesGroup({title: 'Sunrise and sunset', description: 'Enter your city coordinates manually. Calculation is offline; north/east are positive, south/west negative.'});
        page.add(location);
        coordinateRow(location, settings, 'latitude', 'Latitude', -90, 90);
        coordinateRow(location, settings, 'longitude', 'Longitude', -180, 180);
        switchRow(location, settings, 'solar-location-set', 'Use these coordinates', 'Confirm the coordinates before activating solar scheduling.');
    }
}
