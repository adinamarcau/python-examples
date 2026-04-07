
messages = {
    'key_exists' : 'Setting {key} already exists! Cannot add a new setting with this name.',
    'setting_created' : 'Setting {key} added with value {value} successfully!',
    'setting_not_found' : 'Setting {key} not found!',
    'setting_updated' : 'Setting {key} updated to {value} successfully!',
    'setting_deleted' : 'Setting {key} deleted successfully!',
    }

def add_setting(settings, key_value_pair):

    if isinstance(settings, dict) == False or isinstance(key_value_pair, (list, tuple)) == False:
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

if __name__ == '__main__':

    
    test_settings = {'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}

    assert add_setting(test_settings, ('language', 'English')) == 'Setting language added with value english successfully!'
    assert add_setting(test_settings, ('theme', 'light')) == 'Setting theme already exists! Cannot add a new setting with this name.'
    assert add_setting(test_settings, 'invalid') == 'Invalid settings format: expected a dictionary.'
    assert add_setting('invalid', ('key', 'value')) == 'Invalid settings format: expected a dictionary.'

    assert update_setting(test_settings, ('volume', 'medium')) == 'Setting volume updated to medium successfully!'
    assert update_setting(test_settings, ('brightness', 'high')) == 'Setting brightness not found!'
    assert delete_setting(test_settings, 'notifications') == 'Setting notifications deleted successfully!'
    assert delete_setting(test_settings, 'contrast') == 'Setting contrast not found!'
    assert view_settings(test_settings) == 'Current User Settings:\nTheme: dark\nVolume: medium\nLanguage: english\n'