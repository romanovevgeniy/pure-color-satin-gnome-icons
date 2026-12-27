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
    print('Folder tests passed')
