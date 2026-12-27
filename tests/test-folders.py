"""Exercise assignment and reset without a desktop session."""
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch
from subprocess import CompletedProcess

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import folders as f

def fake_gio(cmd, **kwargs):
    if cmd[1]=='info':
        out=''.join(f'  {key}: {val}\n' for key,val in attrs.get(cmd[-1],{}).items())
        return CompletedProcess(cmd,0,out)
    if cmd[3]=='unset':
        del attrs[cmd[4]][cmd[5]]
    else:
        attrs.setdefault(cmd[4],{})[cmd[5]]=cmd[6]
    return CompletedProcess(cmd,0)

def call(*args):
    with patch.object(sys,'argv',['folders.py',*args]), patch.object(f.subprocess,'run',fake_gio):
        f.main()

with tempfile.TemporaryDirectory() as tmp:
    f.HOME=Path(tmp).resolve()
    f.STATE=f.HOME/'state/folders.json'
    f.ICONS=f.HOME/'icons'
    f.ICONS.mkdir()
    for icon in set(f.NAMES.values()):
        (f.ICONS/(icon+'.png')).touch()
    for path in ('Documents/Codex','Backups','Projects','Sources','go','unrelated/Codex'):
        (f.HOME/path).mkdir(parents=True)
    (f.HOME/'Backup').symlink_to(f.HOME/'Backups')
    existing=str(f.HOME/'Projects')
    custom=str(f.HOME/'Sources')
    codex=str(f.HOME/'Documents/Codex')
    attrs={existing:{f.KEY:'original'},custom:{f.URI:'file:///original.png'}}
    call()
    assert len(attrs)==2
    call('--apply')
    call('--apply')
    assert len(attrs)==5 and attrs[codex][f.KEY]=='folder-codex'
    assert attrs[str(f.HOME/'Backups')][f.KEY]=='folder-backup'
    attrs[codex][f.KEY]='user-change'
    call('--undo')
    assert attrs[existing][f.KEY]=='original' and attrs[custom][f.URI]=='file:///original.png'
    assert attrs[codex][f.KEY]=='user-change' and not attrs[str(f.HOME/'Backups')]
    for n, icon in f.PICTURES.items():
        (f.HOME/'Pictures'/n).mkdir(parents=True)
        (f.ICONS/(icon+'.png')).touch()
    (f.HOME/'Stage').mkdir()
    (f.HOME/'Pictures'/'Other').mkdir()
    call('--apply')
    for n, icon in f.PICTURES.items():
        assert attrs[str(f.HOME/'Pictures'/n)][f.KEY]==icon
    assert str(f.HOME/'Stage') not in attrs
    assert str(f.HOME/'Pictures'/'Other') not in attrs
    call('--undo','--pictures-only')
    assert attrs[str(f.HOME/'Backups')][f.KEY]=='folder-backup'
    assert all(not attrs[str(f.HOME/'Pictures'/n)] for n in f.PICTURES)
    call('--apply','--pictures-only')
    assert attrs[str(f.HOME/'Pictures'/'снимки экрана')][f.KEY]=='folder-screenshots'
    for n, icon in f.VIDEOS.items():
        (f.HOME/'Videos'/n).mkdir(parents=True)
        (f.ICONS/(icon+'.png')).touch()
    (f.HOME/'Videos'/'Screenshots').mkdir()
    call('--apply','--media-only')
    assert len(list(f.candidates('media')))==8
    assert attrs[str(f.HOME/'Pictures'/'camera')][f.KEY]=='folder-camera'
    for n, icon in f.VIDEOS.items():
        assert attrs[str(f.HOME/'Videos'/n)][f.KEY]==icon
    call('--undo','--videos-only')
    assert attrs[str(f.HOME/'Pictures'/'camera')][f.KEY]=='folder-camera'
    assert not attrs[str(f.HOME/'Videos'/'camera')]
    call('--undo','--media-only')
    assert attrs[str(f.HOME/'Backups')][f.KEY]=='folder-backup'
    for icon in set(f.APP_NAMES.values()):
        (f.ICONS/(icon+'.png')).touch()
    cases = {
        "Documents/Claude":"claude", ".claude":"claude", "Postman":"postman",
        "Postman/files":"postman", "Downloads/Telegram Desktop":"telegram",
        "Projects/PyCharmProjects":"pycharm", "Documents/OBSIDIAN VAULT":"obsidian",
        "Документы/Библиотека calibre":"calibre", "Documents/Zoom":"zoom",
    }
    for path in [*cases, "Projects/files", "Other/Claude", "Documents/.claude",
                 "Claude archive", "Downloads/Print-2026-12-27", "Documents/Dropbox"]:
        (f.HOME/path).mkdir(parents=True)
    (f.HOME/"VSCode").symlink_to(f.HOME/"Postman")
    dropbox=str(f.HOME/"Documents/Dropbox")
    attrs[dropbox]={f.URI:"file:///special.png"}
    before=dict(attrs)
    call("--apply","--apps-only")
    call("--apply","--apps-only")
    assert set(attrs)-set(before)=={str(f.HOME/path) for path in cases}
    for path, kind in cases.items():
        assert attrs[str(f.HOME/path)][f.KEY]=="folder-"+kind
    call("--undo","--apps-only")
    assert all(not attrs[str(f.HOME/path)] for path in cases)
    assert attrs[dropbox][f.URI]=="file:///special.png"
    assert attrs[str(f.HOME/"Backups")][f.KEY]=="folder-backup"
    assert attrs[codex][f.KEY]=="user-change"
    print('Folder tests passed')
