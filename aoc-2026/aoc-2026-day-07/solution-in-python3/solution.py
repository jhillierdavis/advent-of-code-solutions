# Shared helper libraries
from shlex import join

from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def initial_processing(lines):
    instruction_map = {}
    location_map = {}

    for line in lines:
        words = line.split(' ')
        label = words[0]               
        instruction = ' '.join(words[2:])
        logger.debug(f"Processing line: {line} with label: {label} and instruction: {instruction}")
        if instruction.startswith( "at "):
            coordinates = instruction[3:]
            x,y = map(int, coordinates.split(","))
            logger.debug(f"Coordinates for label {label}: {coordinates} x={x} y={y}")
            location_map[label] = (x, y)    
        else:
            instruction_map[label] = instruction

    return instruction_map, location_map


def process_instructions(instruction_map, location_map):

    for label, instruction in instruction_map.items():
        logger.debug(f"Processing instruction for label: {label} with instruction: {instruction}")
        # Implement the logic to process each instruction based on the location_map

        if " from " in instruction:
            parts = instruction.split(" from ")
            action = parts[0]
            source_label = parts[1]
            if source_label in location_map:
                source_location = location_map[source_label]
                #logger.debug(f"Instruction for label {label}: action={action}, source_location={source_location}")
                offset_x, offset_y = tuple(map(int, action.split(',')))
                new_location = (source_location[0] + offset_x, source_location[1] + offset_y)
                location_map[label] = new_location
                logger.debug(f"Updated location for label {label}: {new_location}")

        if instruction.startswith("between "):
            parts = instruction[len("between "):].split(" and ")
            if len(parts) == 2:
                label1, label2 = parts
                if label1 in location_map and label2 in location_map:
                    loc1 = location_map[label1]
                    loc2 = location_map[label2]
                    new_location = tuple(((loc1[0] + loc2[0]) // 2, (loc1[1] + loc2[1]) // 2))
                    location_map[label] = new_location
                    logger.debug(f"Updated location for label {label}: {new_location}")

    # Remove processed instructions from the instruction_map
    for label in location_map.keys():
        if label in instruction_map.keys():
            del instruction_map[label]

    return instruction_map, location_map

def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)

    instruction_map, location_map = initial_processing(lines)

    logger.debug(f"location map: {location_map}")
    logger.debug(f"instruction map: {instruction_map}")
    #return (0,0)

    max_iterations = len(instruction_map.keys())
    for _ in range(max_iterations):  # Arbitrary number of iterations to process instructions
        if 'SHOVEL' in location_map.keys():
            logger.debug(f"location map: {location_map}")
            logger.debug(f"instruction map: {instruction_map}")            
            return location_map['SHOVEL']
        instruction_map, location_map = process_instructions(instruction_map, location_map)   

    logger.debug(f"location map: {location_map}")
    logger.debug(f"instruction map: {instruction_map}")

    return "TODO"


def solve_part2(filename):
    logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)

    return "TODO"
