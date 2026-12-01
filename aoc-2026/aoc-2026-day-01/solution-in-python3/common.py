# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def input_file_to_frequency_map(filename:str) -> dict:
    lines = fileutils.get_file_lines_from(filename)
    value_map  = dict()
    for line in lines:
        num = int(line)
        value_map[num] = value_map.get(num, 0) + 1
    return value_map


def get_frequent_values(frequency_map:dict, n:int=3, reverse:bool=True) -> list:
    # Sort the values by their frequency, either in descending or ascending order based on 'reverse'
    # Using the value component (x[1])of each (key, value) pair passed into the lambda (as x) as the sort key
    sorted_values = sorted(frequency_map.items(), key=lambda x: x[1], reverse=reverse)
    #logger.debug("Sorted values: %s", sorted_values)

    # Extract the top 'n' values based on frequency
    result = []
    for i in range(n):
        result.append(sorted_values[i][0] if i < len(sorted_values) else 0)
    return result


def get_most_frequent_values(value_map:dict, n:int=3) -> list:
    return get_frequent_values(value_map, n=n, reverse=True)


def get_least_frequent_values(value_map:dict, n:int=3) -> list:
    return get_frequent_values(value_map, n=n, reverse=False)


def calculate_multiple(values:list) -> int:
    result = 1
    for v in values:
        result *= v
    return result