# Shared helper libraries
from collections import deque

from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def generate_button_press_sequence(buttons, depth=3, current=""):
    if depth == 0:
        return [current]
    sequences = []
    for button in buttons:
        sequences.extend(generate_button_press_sequence(buttons, depth-1, current + " " + button if current else button))
    return sequences

import common

def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)

    number_set = set()
    for line in lines:
        # Process each line as needed
        #logger.debug(f"Processing line: {line}")
        buttons = line.split()
        #logger.debug(f"Buttons: {buttons}")
        buttons_press_set = set()
        for i in range(3):
            depth = i + 1
            sequences = generate_button_press_sequence(buttons, depth)
            #logger.debug(f"Generated sequences (depth={depth}): {sequences}")
            buttons_press_set.update(sequences)

        #logger.debug(f"All generated button press sequences: {buttons_press_set}")

        for sequence in buttons_press_set:
            value = common.process_button_press_sequence(sequence)
            logger.debug(f"Processing button press sequence: {sequence} value: {value}")    
            number_set.add(value)

        logger.debug(f"Number set so far: {number_set}")

    return sum(number_set)


def solve_part2(filename):
    #logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)
    buttons = lines[0].split()

    number_set = set()

    process_queue = deque() # Queue to process existing button press sequence input values
    process_queue.append(0) # Initial value

    # Process the queue until all possible button press sequences are evaluated
    while process_queue:
        value = process_queue.popleft()

        if value in number_set: 
            # Skip any value that is already known
            continue

        number_set.add(value)   

        # Explore each buttons press (to determine new possible values)
        for button in buttons:
            new_value = common.process_button_press(value, button)
            if len(str(new_value)) > 4: 
                # Skip values with more than 4 digits
                continue    
            process_queue.append(new_value)

    return sum(number_set)