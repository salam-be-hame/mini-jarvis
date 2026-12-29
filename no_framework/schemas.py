get_current_time_json = {
    'name': 'get_current_time',
    'description': 'use this tool to get current time',
    'parameters': {
        'type': 'object',
        'properties': {},
        'required': []
    }
}


create_folder_json = {
    'name': 'create_folder',
    'description': 'Create a new folder inside the JARVIS folder.',
    'parameters': {
        'type': 'object',
        'properties': {
            'folder_name': {'type': 'string', 'description': 'name of folder'}
        },
        'required': ['folder_name']
    }
}


list_files_json = {
    'name': 'list_files',
    'description': 'use this tool to see list of files and folders in JARVIS folder',
    'parameters': {
        'type': 'object',
        'properties': {},
        'required': []
    }
}



tools = [{'type': 'function', 'function': get_current_time_json},
         {'type': 'function', 'function': list_files_json},
         {'type': 'function', 'function': create_folder_json}]