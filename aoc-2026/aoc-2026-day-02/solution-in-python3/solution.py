# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def next_position(current):
    if current == "r":
        return "o"
    elif current == "o":
        return "y"
    elif current == "y":
        return "g"
    elif current == "g":
        return "b"
    elif current == "b":
        return "v"
    elif current == "v":
        return "r"
    raise ValueError(f"Invalid current position: {current}")


def calculate_robot_path_length(program):
    current = 'r'
    path = current
    total_length = 0
    for ch in program:
        length = 0
        while ch != current or length < 1 :
            current = next_position(current)
            path += current
            length += 1
            total_length += 1
        #logger.debug(f"ch={ch} current={current} current path: {path} length={length}")
    #logger.debug(f"program={program} robot path: {path} total_length={total_length}")
    return total_length


# Collections libraries
from collections import Counter


def to_frequency_map(str:str) -> Counter:
    frequency_map  = Counter()
    for ch in str:
        frequency_map[ch] += 1
    return frequency_map


def calculate_max_rearranged_robot_path_length(program):
    frequency_map = to_frequency_map(program)

    rearranged_program = ""
    for ch in "rvbgyo":
        if ch not in frequency_map:
            continue
        for _ in range(frequency_map[ch]):
            rearranged_program += ch
    logger.debug(f"program: {program} rearranged_program: {rearranged_program}")

    return calculate_robot_path_length(rearranged_program)


def solve_part1(filename):
    logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)
    program = lines[0].strip('\n')
    return calculate_robot_path_length(program)


def solve_part2(filename):
    logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)
    program = lines[0].strip('\n')
    return calculate_max_rearranged_robot_path_length(program)
