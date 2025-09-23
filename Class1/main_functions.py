import json
#Converts an object into a JSON string and vice versa

def save_to_file(data, file_name):
    """
    Saves data to a JSON file.
    :param data: The data to save (should be JSON serializable).
    :param file_name: The name of the file to save the data to.
    :return: None
    """
    with open(file_name, 'w') as write_file:
        json.dump(data, write_file, indent=4)
        print('The file {0} was successfully created.'.format(file_name))


def read_from_file(file_name):
    """
    Reads data from a JSON file.
    :param file_name: The name of the file to read the data from.
    :return: The data read from the file.
    """
    with open(file_name, 'r') as read_file:
        data = json.load(read_file)
        print('You successfully read from {0}.'.format(file_name))
        return data