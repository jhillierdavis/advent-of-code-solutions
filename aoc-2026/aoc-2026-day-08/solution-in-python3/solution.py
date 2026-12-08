# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def generate_password_using_naive_approach(seed, start, length):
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

    return generate_password_using_naive_approach(seed, start, length)


from math import isqrt


def get_nth_char_in_generated_password(seed, start):
    """
    Return character at 0-based position index_position
    in the infinitely extended password sequence.

    Approach based on the pattern of the extended password sequence:

    1) Find the position of the containing expansion block using a square root to solve the quadratic equation for the block number.
    2) Map the position backwards (since every appended character is a copy of an earlier character).
    3) Repeat until position within the original seed string is reached.   
    """

    if start <= 0:
        raise ValueError("Start must be a positive integer")
    
    index_position = start
    size = len(seed)
    while index_position > size:
        # Calculate the block number and offset within the block for the given index position

        x = index_position - size

        # Find block n such that:
        # seed_size + n(n-1)/2 <= index_position < seed_size + n(n+1)/2
        n = int((isqrt(8 * x + 1)-1) // 2) # Solve for block number n using quadratic formula
        if (n * (n+1) // 2) < x:
            n += 1
        offset = x - (n * (n-1) // 2)
        index_position = 2 * n - offset # block n ... (2n -1)
    
    return seed[index_position-1]



def generate_password(seed, start, length):
    return ''.join(get_nth_char_in_generated_password(seed, start + i) for i in range(length))


def solve_part2(filename):
    #logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)

    seed, start, length = parse_input(lines)
    start += 100000000000000
    return generate_password(seed, start, length)
