# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config


# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def find_repeating_pattern(input:str) -> str:
    #
    n = len(input)

    for pattern_length in range(1, n // 2 + 1):
        if n % pattern_length != 0:
            continue

        pattern = input[:pattern_length]

        if pattern * (n // pattern_length) == input:
            return pattern

    return None


"""
def get_shortest_repeating_pattern_length(input):
    input = input.strip()
    for i in range(1, len(input) + 1):
        pattern = input[:i]
        if pattern * (len(input) // i) == input[:i * (len(input) // i)]:
            logger.debug("Found repeating pattern: %s", pattern)
            return i
    return len(input)
"""


def get_shortest_repeating_pattern_length(input:str, wildcard:str='?') -> int:
    # Determine the shortest repeating pattern length in the input string, considering wildcards
    size = len(input)

    for i in range(1, size + 1):
        index_map = {i: set() for i in range(i)}

        # Create the next largest potential repeating pattern (as an index map)
        for j in range(1, size+1):
            value = input[j-1]
            if value == wildcard: # Ignore wildcard characters
                continue
            index_map[j % i].add(value)

        # Check if all positions in the repeating pattern (index map) have at most one unique non-wildcard character
        if all(len(v) <= 1 for v in index_map.values()):
            repeating_pattern_length = len(index_map.keys())
            logger.debug(f"At i: {i} found repeating_pattern_length: {repeating_pattern_length} using index_map: {index_map}")     
            return repeating_pattern_length
    return 1