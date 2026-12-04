import os
import sys
import json



def _save_dir():
    """Folder where the save file lives. It is OUTSIDE the game folder so that it retains when the .exe is rebuilt, moved or run from a temp folder."""
    if sys.platform.startswith('win'):
        base = os.environ.get('APPDATA',os.path.expanduser('~'))
    elif sys.platform == 'darwin':
        base = os.path.expanduser('~/Library/Application Support')
    else:
        base = os.environ.get('XDG_DATA_HOME',os.path.expanduser('~/.local/share'))
    path = os.path.join(base,'ShinobiRush')

    try:
        os.makedirs(path,exist_ok=True)
    except OSError:
        pass
    return path

SAVE_FILE = os.path.join(_save_dir(),'save.json')


def load_best_level():
    """Returns the highest level reached so far(0 if the player never played)."""
    try:
        with open(SAVE_FILE,'r') as f:
            return max(0,int(json.load(f).get('best_level',0)))

    except (OSError,ValueError,TypeError,AttributeError):
        return 0 #No save yet or the file has been broken os it is starting afresh


def save_best_level(level):
    try:
        with open(SAVE_FILE,'w') as f:
            json.dump({'best_level': int(level)},f)

    except OSError:
        pass #DO NOT CRASH the game just because saving failed
    