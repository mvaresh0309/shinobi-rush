import os
import sys
import json

#Detect whether the game is running inside a browser
IS_WEB = sys.platform == "emscripten"

#Browser Storage Key
WEB_SAVE_KEY = "shinobi_rush_save_v1"


if IS_WEB:
    from platform import window
    SAVE_FILE = None

else:
    def _save_dir():
        #Folder where the desktop save file lives.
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
    #Loads the highest level reached

    try:
        if IS_WEB:
            saved_data = window.localStorage.getItem(WEB_SAVE_KEY)
            if not saved_data:
                return 0
            data = json.loads(saved_data)

        else:

            with open(SAVE_FILE,'r',encoding = 'utf-8') as f:
                data = json.load(f)

        return max(0,int(data.get('best_level',0)))
    except Exception:
        return 0

def save_best_level(level):
    #Saves the highest level reached
    try:
        data = json.dumps({'best_level':int(level)})
        if IS_WEB:
            window.localStorage.setItem(WEB_SAVE_KEY,data)

        else:
            with open(SAVE_FILE,'w',encoding='utf-8') as f:
                f.write(data)

    except Exception:
        pass