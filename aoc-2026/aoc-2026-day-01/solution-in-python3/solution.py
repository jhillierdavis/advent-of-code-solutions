# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def input_file_to_frequency_map(filename):
    lines = fileutils.get_file_lines_from(filename)
    value_map  = dict()
    for line in lines:
        num = int(line)
        value_map[num] = value_map.get(num, 0) + 1
    return value_map


def get_frequent_values(value_map, n=3, reverse=True):
    sorted_values = sorted(value_map.items(), key=lambda x: x[1], reverse=reverse)
    result = []
    for i in range(n):
        result.append(sorted_values[i][0] if i < len(sorted_values) else 1)
    return result


def get_most_frequent_values(value_map, n=3):
    return get_frequent_values(value_map, n=n, reverse=True)


def get_least_frequent_values(value_map, n=3):
    return get_frequent_values(value_map, n=n, reverse=False)


def calculate_multiple(values):
    result = 1
    for v in values:
        result *= v
    return result


def solve_part1(filename):
    frequency_map = input_file_to_frequency_map(filename)

    frequent_values = get_most_frequent_values(frequency_map)

    ans = calculate_multiple(frequent_values)
    return ans


def solve_part2(filename):
    frequency_map = input_file_to_frequency_map(filename)

    frequent_values = get_least_frequent_values(frequency_map)

    ans = calculate_multiple(frequent_values)
    return ans
