# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config


# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def get_shortest_repeating_pattern_length(input:str, wildcard:str='?') -> int:
    # Determine the shortest repeating pattern length in the input string, considering wildcards
    size = len(input)

    for i in range(1, size + 1):
        index_map = create_repeating_index_map(input, wildcard, size, i)

        # Check if all positions in the repeating pattern (index map) have at most one unique non-wildcard character
        if is_valid_matching_pattern(index_map):
            repeating_pattern_length = len(index_map.keys())
            #logger.debug(f"At i: {i} found repeating_pattern_length: {repeating_pattern_length} using index_map: {index_map}")     
            return repeating_pattern_length
        
    raise Exception("Should not reach here without finding a matching pattern (at worst the entire string is the pattern)")


def create_repeating_index_map(input:str, wildcard:str, input_size:int, repeating_pattern_size:int):
    index_map = {i: set() for i in range(repeating_pattern_size)}

        # Create the next largest potential repeating pattern (as an index map)
    for j in range(1, input_size+1):
        value = input[j-1]
        if value == wildcard: # Ignore wildcard characters
            continue
        index_map[j % repeating_pattern_size].add(value)
    return index_map


def is_valid_matching_pattern(index_map:dict) -> bool:
    # Check each position in the repeating pattern to ensure it has at most one unique non-wildcard character
    return all(len(v) <= 1 for v in index_map.values())