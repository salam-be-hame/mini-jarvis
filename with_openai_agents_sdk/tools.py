from datetime import datetime
from agents import function_tool
from config import JARVIS_PATH

@function_tool
def get_current_time() ->str:
    '''use this tool to get current time'''
    return datetime.now().strftime("%H:%M:%S")



@function_tool
def create_folder(folder_name:str) ->str:
    '''Create a new folder inside the JARVIS folder.'''
    folder_name = folder_name.strip()

    if not folder_name or folder_name in ('.', '..'):
        return 'Invalid folder name.'

    if any(char in folder_name for char in '\\/:*?"<>|'):
        return 'Invalid folder name.'

    c_path = JARVIS_PATH / folder_name

    if c_path.is_dir():
        return 'This folder already exists.'

    if c_path.exists():
        return 'A file with this name already exists.'

    c_path.mkdir()
    return f'Folder "{folder_name}" created successfully.'



@function_tool
def list_files() ->str:
    '''use this tool to see list of files and folders in JARVIS folder'''
    all_things = ''
    for item in JARVIS_PATH.iterdir():
        if item.is_dir():
            all_things += f"Folder: {item.name}\n"
        elif item.is_file():
            all_things += f"File: {item.name}\n"
        else:
            all_things += f"Unknown: {item.name}\n"
    
    if all_things == '':
        return 'The folder is empty.'
    
    return all_things.rstrip()



tools = [get_current_time, create_folder, list_files]