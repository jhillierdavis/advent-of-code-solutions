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
        #logger.debug(f"Processing line: {line} with label: {label} and instruction: {instruction}")
        if instruction.startswith( "at "):
            coordinates = instruction[3:]
            x,y = map(int, coordinates.split(","))
            #logger.debug(f"Coordinates for label {label}: {coordinates} x={x} y={y}")
            location_map[label] = (x, y)    
        else:
            instruction_map[label] = instruction

    return instruction_map, location_map


def set_equivalent_location(location_map, label, equivalent_map):
    for eq_label in equivalent_map.get(label, set()):
        if eq_label not in location_map:
            location_map[eq_label] = location_map[label]    


def get_location_or_equivalent(location_map, label, equivalent_map):
    if label in location_map:
        return location_map[label]
    for eq_label in equivalent_map.get(label, set()):
        if eq_label in location_map:
            return location_map[eq_label]
    return None


def process_instructions(instruction_map, location_map, equivalent_map={}):

    for label, instruction in instruction_map.items():
        #logger.debug(f"Processing instruction for label: {label} with instruction: {instruction}")
        # Implement the logic to process each instruction based on the location_map

        if " from " in instruction:
            parts = instruction.split(" from ")
            action = parts[0]
            source_label = parts[1]
            source_location = get_location_or_equivalent(location_map, source_label, equivalent_map)
            if source_location is not None:
                #logger.debug(f"Instruction for label {label}: action={action}, source_location={source_location}")
                offset_x, offset_y = tuple(map(int, action.split(',')))
                new_location = (source_location[0] + offset_x, source_location[1] + offset_y)
                location_map[label] = new_location
                set_equivalent_location(location_map, label, equivalent_map)

        if instruction.startswith("between "):
            parts = instruction[len("between "):].split(" and ")
            if len(parts) == 2:
                label1, label2 = parts
                source_label1 = get_location_or_equivalent(location_map, label1, equivalent_map)
                source_label2 = get_location_or_equivalent(location_map, label2, equivalent_map)
                if source_label1 is not None and source_label2 is not None:
                    loc1 = source_label1
                    loc2 = source_label2
                    new_location = tuple(((loc1[0] + loc2[0]) // 2, (loc1[1] + loc2[1]) // 2))
                    location_map[label] = new_location
                    set_equivalent_location(location_map, label, equivalent_map)
                    #logger.debug(f"Updated location for label {label}: {new_location}")

    # Remove processed instructions from the instruction_map
    for label in location_map.keys():
        if label in instruction_map.keys():
            del instruction_map[label]

    return instruction_map, location_map


def get_equivalent_map(instruction_map):
    # Find equivalent location for target_label if it exists in location_map
    equivalent_map = {}
    for ok, ov in instruction_map.items():
        for ik, iv in instruction_map.items():
            if ok == ik:
                continue

            if ov == iv:
                #logger.debug(f"Equivalent instruction found for {ok} and {ik}: {ov}")
                if ok not in equivalent_map:
                    equivalent_map[ok] = set()
                equivalent_map[ok].add(ik)
                if ik not in equivalent_map:
                    equivalent_map[ik] = set()
                equivalent_map[ik].add(ok)    

    return equivalent_map


def update_location_map_with_equivalents(location_map, equivalent_map):
    new_location_map = location_map.copy()
    for li, lv in location_map.items():
        for e, ev in equivalent_map.items():
            if li in ev and not new_location_map.get(e):
                new_location_map[e] = lv

    location_map = new_location_map    
    return location_map


def solve_coordinates(lines, target_label='SHOVEL'):
    instruction_map, location_map = initial_processing(lines)

    equivalent_map = get_equivalent_map(instruction_map)

    max_iterations = len(instruction_map.keys())
    for _ in range(max_iterations):  # Arbitrary number of iterations to process instructions
        if target_label in location_map.keys():
            #logger.debug(f"location map: {location_map}")
            #logger.debug(f"instruction map: {instruction_map}")            
            return location_map[target_label]
        instruction_map, location_map = process_instructions(instruction_map, location_map, equivalent_map)   

    #logger.debug(f"location map: {location_map}")
    #logger.debug(f"instruction map: {instruction_map}")

    return (-1,-1) # Not found    