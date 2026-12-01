# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


import common


def solve_part1(filename:str) -> int:
    frequency_map = common.input_file_to_frequency_map(filename)

    frequent_values = common.get_most_frequent_values(frequency_map)

    ans = common.calculate_multiple(frequent_values)
    return ans


def solve_part2(filename:str) -> int:
    frequency_map = common.input_file_to_frequency_map(filename)

    frequent_values = common.get_least_frequent_values(frequency_map)

    ans = common.calculate_multiple(frequent_values)
    return ans
