# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def parse_input(lines):
    seed = lines[0].split()[1].strip()
    start = int(lines[1].split()[2].strip())
    length = int(lines[2].split()[2].strip())
    return seed, start, length

def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)

    seed, start, length = parse_input(lines)
    logger.debug(f"Seed: {seed}, Start: {start}, Length: {length}")

    extended  = seed
    n = 1
    size = len(extended)
    while  size < (start + length + 1):
        i = n - 1
        suffix = extended[i:i+n]
        extended += ''.join(reversed(suffix))
        size = len(extended)
        #logger.debug(f"n: {n}, i: {i}, suffix: {suffix}, extended: {extended}, size: {size}")
        n += 1
    
    return extended[start-1:start-1+length]


def solve_part2(filename):
    logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)


    return "TODO"
