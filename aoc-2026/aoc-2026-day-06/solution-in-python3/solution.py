# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def lines_to_id_map(lines):
    id_map = dict()

    for line in lines:
        #logger.debug(f"Processing line: {line}")
        parts = line.split('-')
        id = int(parts[0])
        if id not in id_map.keys():
            id_map[id] = set()
        values = [int(x) for x in parts[1].split(',')]
        #logger.debug(f"id: {id} values: {values}")
        for v in values:
            if v not in id_map.keys():
                id_map[v] = set()
            id_map[id].add(int(v))
        #logger.debug(f"ID Map after processing line: {id_map}")
        
    for id, values in id_map.items():
        for v in values:
            if v in id_map.keys():
                id_map[v].add(id)

    logger.debug(f"ID Map: {id_map}")
    return id_map


def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)

    id_map = lines_to_id_map(lines)

    # Find corners
    corners = [id for id, values in id_map.items() if len(values) == 2]
    logger.debug(f"Corners: {corners}")

    size = len(id_map)
    logger.debug(f"Size: {size}")


    candidates = [id for id, values in id_map.items() if len(values) == 4]
    logger.debug(f"Candidates: {candidates}")

    # Filter candidates until only those connected to 4 other cells remain
    while len(candidates) > 1:
        to_remove =  [id for id, values in id_map.items() if len(values) < 4]
        removal_set = set()
        for id in id_map.keys():
            values = id_map[id]
            for v in values:
                if v in to_remove:
                    removal_set.add((id, v))

        # Remove entries that are connected to fewer than 4 other cells
        for id, v in removal_set:
            if v in id_map[id]:
                id_map[id].remove(v)

        candidates = [id for id in candidates if len(id_map[id]) == 4]

    logger.debug(f"Final Candidates: {candidates}")
    return candidates[0] if candidates else None


def solve_part2(filename, intial_id_to_position_map, position):
    #logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)
    id_map = lines_to_id_map(lines)

    for id in intial_id_to_position_map.keys():
        logger.debug(f"ID: {id} Position: {intial_id_to_position_map[id]}")
        logger.debug(f"ID: {id} ID Map: {id_map.get(id)}")

    logger.debug(f"Position ID: {position} ID Map: {id_map.get(position)}")
    return "TODO"
