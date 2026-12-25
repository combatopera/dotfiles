from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path, PurePosixPath
from unittest.mock import Mock
import os

def loadinstall():
    loader = SourceFileLoader('install', str(Path(__file__).parent / 'install'))
    loader.exec_module(module := module_from_spec(spec_from_loader('install', loader)))
    return module

install = loadinstall()

def linkables(paths, attrs):
    git = Mock()
    git.paths.return_value = [PurePosixPath(p) for p in paths]
    git.dotfileattrs.side_effect = lambda queried: {p: attrs.get(str(p), 'unspecified') for p in queried}
    return [str(p) for p in install.Git.linkables(git)]

def test_filesarelinkedindividuallybydefault():
    # The installer's long-standing behaviour: a home dir that also holds runtime state (~/.claude) can't be linked whole.
    assert ['smeg/head', 'smeg/craggy'] == linkables(['smeg/head', 'smeg/craggy'], {})

def test_unsetleavesoutpath():
    assert ['rimmer'] == linkables(['install', 'rimmer'], {'install': 'unset'})

def test_unsetleavesoutdirectory():
    assert ['rimmer'] == linkables(['lister/cat', 'lister/kryten', 'rimmer'], {'lister': 'unset'})

def test_setlinksdirectorywhole():
    # Linking a directory whole saves a link per file and picks up new files without reinstalling.
    assert ['craggy/island', 'craggy/rugged'] == linkables(['craggy/island/ted', 'craggy/island/dougal', 'craggy/rugged'], {'craggy/island': 'set'})

def test_outermostsetattributewins():
    assert ['basil/sybil'] == linkables(['basil/sybil/manuel/polly'], {'basil/sybil': 'set', 'basil/sybil/manuel': 'set'})

def test_linkmakesrelativedotfilelink(tmp_path):
    (repo := tmp_path / 'projects' / 'dotfiles').mkdir(parents = True)
    (home := tmp_path / 'home').mkdir()
    install.link(repo, home, PurePosixPath('trigger'))
    assert '../projects/dotfiles/trigger' == os.readlink(home / '.trigger')

def test_linkmakeslinkinnestedhomedir(tmp_path):
    (repo := tmp_path / 'dotfiles').mkdir()
    (tmp_path / '.rodney').mkdir()
    install.link(repo, tmp_path, PurePosixPath('rodney/delboy'))
    assert '../dotfiles/rodney/delboy' == os.readlink(tmp_path / '.rodney' / 'delboy')

def test_linkleavesexistingfilealone(tmp_path):
    (repo := tmp_path / 'dotfiles').mkdir()
    (tmp_path / '.ecclesiastes').write_text('grandad')
    install.link(repo, tmp_path, PurePosixPath('ecclesiastes'))
    assert 'grandad' == (tmp_path / '.ecclesiastes').read_text()

def test_linkskipsmissinghomedir(tmp_path):
    # A missing parent means the tool isn't installed on this machine.
    (repo := tmp_path / 'dotfiles').mkdir()
    install.link(repo, tmp_path, PurePosixPath('alan/partridge'))
    assert not (tmp_path / '.alan').exists()

def test_linkreplacesbrokenlink(tmp_path):
    # A broken link is stale, e.g. from before the repo moved.
    (repo := tmp_path / 'dotfiles').mkdir()
    (tmp_path / '.trotter').symlink_to('nowhere')
    install.link(repo, tmp_path, PurePosixPath('trotter'))
    assert 'dotfiles/trotter' == os.readlink(tmp_path / '.trotter')
