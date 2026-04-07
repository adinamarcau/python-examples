
messages = {
    'key_exists' : 'Setting {key} already exists! Cannot add a new setting with this name.',
    'setting_created' : 'Setting {key} added with value {value} successfully!',
    'setting_not_found' : 'Setting {key} not found!',
    'setting_updated' : 'Setting {key} updated to {value} successfully!',
    'setting_deleted' : 'Setting {key} deleted successfully!',
    }

test_settings = {'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}

def add_setting(settings, key_value_pair):

    if isinstance(settings, dict) == False and isinstance(key_value_pair, (list, tuple)) == False:
        return 'Invalid settings format: expected a dictionary.'

    key = key_value_pair[0].lower()
    value = key_value_pair[1].lower()

    if key in settings:
        return messages['key_exists'].format(key=key)

    settings.update({key: value})
    return messages['setting_created'].format(key=key, value=value)


def update_setting(settings, key_value_pair):

    key = key_value_pair[0].lower()
    value = key_value_pair[1].lower()

    if key not in settings.keys():
        return messages['setting_not_found'].format(key=key)
    
    settings[key] = value
    return messages['setting_updated'].format(key=key, value=value)

def delete_setting(settings, key):

    key = key.lower()

    if key not in settings:
        return messages['setting_not_found'].format(key=key)

    settings.pop(key)
    return messages['setting_deleted'].format(key=key)


def view_settings(settings):
    
    if not settings:
        return 'No settings available.'
    
    return_message = 'Current User Settings:\n'
    for key, value in settings.items():
        key = key.capitalize()
        return_message += f'{key}: {value}\n'

    return return_message

print(view_settings(test_settings))