# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')

# Collections libraries
from collections import Counter


def input_file_to_frequency_map(filename:str) -> Counter:
    lines = fileutils.get_file_lines_from(filename)
    frequency_map  = Counter()
    for line in lines:
        num = int(line)
        frequency_map[num] += 1
    return frequency_map


def get_frequent_values(frequency_map:Counter, n:int=3, reverse:bool=True) -> list:
    # Sort the values by their frequency, either in descending or ascending order based on 'reverse'
    # Using the value component (key_value_tuple[1]) of each (key, value) pair passed into the lambda (as key_value_tuple) as the sort key
    sorted_values = sorted(frequency_map.items(), key=lambda key_value_tuple: key_value_tuple[1], reverse=reverse)
    #logger.debug("Sorted values: %s", sorted_values)

    # Extract the top 'n' values based on frequency
    result = []
    for i in range(n):
        result.append(sorted_values[i][0] if i < len(sorted_values) else 0)
    return result


def get_most_frequent_ids(frequency_map:Counter, n:int=3) -> list:
    #return get_frequent_values(frequency_map, n=n, reverse=True)
    return [key for key, value in frequency_map.most_common(n)]



def get_least_frequent_ids(frequency_map:Counter, n:int=3) -> list:
    #return get_frequent_values(frequency_map, n=n, reverse=False)
    return [key for key, value in frequency_map.most_common()[-n:]]


def calculate_multiple(values:list) -> int:
    result = 1
    for v in values:
        result *= v
    return result