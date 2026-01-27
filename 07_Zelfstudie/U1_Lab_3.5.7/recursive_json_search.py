# Fill the Python code in this file
from test_data import *

def json_search(key, input_object):
    """
    Search a key from JSON object
    Return a list of key:value pairs
    """

    ret_val = []

    def inner_function(key, input_object):
        if isinstance(input_object, dict):
            for k, v in input_object.items():
                if k == key:
                    ret_val.append({k: v})

                if isinstance(v, dict):
                    inner_function(key, v)
                elif isinstance(v, list):
                    for item in v:
                        if not isinstance(item, (str, int)):
                            inner_function(key, item)

        elif isinstance(input_object, list):
            for item in input_object:
                if not isinstance(item, (str, int)):
                    inner_function(key, item)

    inner_function(key, input_object)
    return ret_val
