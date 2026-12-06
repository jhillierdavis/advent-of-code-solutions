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

    #logger.debug(f"ID Map: {id_map}")
    return id_map


def get_central_id(id_map):    
    candidates = [id for id, values in id_map.items() if len(values) == 4]
    #logger.debug(f"Candidates: {candidates}")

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

    #logger.debug(f"Final Candidates: {candidates}")
    return candidates[0] if candidates else None


def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)

    id_map = lines_to_id_map(lines)

    # Find corners
    corners = [id for id, values in id_map.items() if len(values) == 2]
    #logger.debug(f"Corners: {corners}")

    size = len(id_map)
    #logger.debug(f"Size: {size}")

    return get_central_id(id_map)


def x_grid_to_string(grid):
    return '\n'.join([' '.join([(str(cell).rjust(4, '.')) if cell is not None else '....' for cell in row]) for row in grid])

def grid_to_string(grid: list[list]) -> str:
    grid_str = ""

    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[c][r] is None:
                grid_str += '....'
            else:
                grid_str += str(grid[c][r]).rjust(4, '.')
            grid_str += ' '
        grid_str += '\n'
    return grid_str


def get_id_with_neighbours(id_map, neighbours:set):
    id_set = set()
    for id, values in id_map.items():
        if all(n in values for n in neighbours):
            id_set.add(id)
    return id_set


def find_opposing_neigbours(map_id, central_id, target_neighbour_id, all_neighbour_id_values):
    for v in all_neighbour_id_values:
            if v == central_id or v == target_neighbour_id:
                continue

            neighbour_ids = get_id_with_neighbours(map_id, {central_id, v})
            logger.debug(f"Checking opposing neighbour candidate {v} target_neighbour_id {target_neighbour_id} central_id {central_id} all_neighbour_id_values {all_neighbour_id_values}")
            if target_neighbour_id not in neighbour_ids:
                return v

    raise ValueError(f"No opposing neighbour found for central_id {central_id} and target_neighbour_id {target_neighbour_id}  all_neighbour_id_values {all_neighbour_id_values}")


def initialise_grid_around_central_id(grid, x, y, central_id, id_map):
    values = list(id_map.get(central_id))
    north_id = values[0]
    south_id = get_opposite_cardinal_neighbour_id(id_map, central_id, north_id)
    values.remove(north_id)
    values.remove(south_id)
    east_id = values[0]
    west_id =  get_opposite_cardinal_neighbour_id(id_map, central_id, east_id)

    north_east_id = get_single_intersection_id(id_map, central_id, north_id, east_id)

    north_west_id = get_single_intersection_id(id_map, central_id, north_id, west_id)

    south_east_id = get_single_intersection_id(id_map, central_id, south_id, east_id)

    south_west_id = get_single_intersection_id(id_map, central_id, south_id, west_id)
    update_map = dict()
    update_map[(x,y-1)] = north_id
    update_map[(x,y+1)] = south_id
    update_map[(x+1,y)] = east_id
    update_map[(x-1,y)] = west_id
    update_map[(x+1, y-1)] = north_east_id
    update_map[(x-1, y-1)] = north_west_id
    update_map[(x+1, y+1)] = south_east_id
    update_map[(x-1, y+1)] = south_west_id

    for (i,j), id in update_map.items():
        grid[i][j] = id

    return update_map


def fill_grid_cell(grid, x, y, id, id_map):
    values = list(id_map.get(id))
    north_id = values[0]
    south_id = get_opposite_cardinal_neighbour_id(id_map, id, north_id)
    values.remove(north_id)
    values.remove(south_id)
    east_id = values[0]
    west_id =  get_opposite_cardinal_neighbour_id(id_map, id, east_id)

    north_east_id = get_single_intersection_id(id_map, id, north_id, east_id)

    north_west_id = get_single_intersection_id(id_map, id, north_id, west_id)

    south_east_id = get_single_intersection_id(id_map, id, south_id, east_id)

    south_west_id = get_single_intersection_id(id_map, id, south_id, west_id)
    update_map = dict()
    update_map[(x,y-1)] = north_id
    update_map[(x,y+1)] = south_id
    update_map[(x+1,y)] = east_id
    update_map[(x-1,y)] = west_id
    update_map[(x+1, y-1)] = north_east_id
    update_map[(x-1, y-1)] = north_west_id
    update_map[(x+1, y+1)] = south_east_id
    update_map[(x-1, y+1)] = south_west_id

    for (i,j), id in update_map.items():
        grid[i][j] = id

    return update_map

def get_north_id(grid, x, y):
    try:
        return grid[x][y-1]
    except IndexError:
        return None

def get_south_id(grid, x, y):
    try:
        return grid[x][y+1]
    except IndexError:
        return None

def get_east_id(grid, x, y):
    try:
        return grid[x+1][y]
    except IndexError:
        return None


def get_west_id(grid, x, y):
    try:
        return grid[x-1][y]
    except IndexError:
        return None

def get_grid_position(grid, id) :
    for i, row in enumerate(grid):
        for j, cell_id in enumerate(row):
            if cell_id == id:
                return (i, j)
    return None


def rotate_grid_90_degrees_clockwise(grid):
    grid_size = len(grid)
    new_grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    for i in range(grid_size):
        for j in range(grid_size):
            new_grid[j][grid_size - 1 - i] = grid[i][j]
    return new_grid

def flip_grid_vertically(grid):
    grid_size = len(grid)
    new_grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    for i in range(grid_size):
        for j in range(grid_size):
            new_grid[grid_size - 1 - i][j] = grid[i][j]
    return new_grid

def flip_grid_horizontally(grid):
    grid_size = len(grid)
    new_grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    for i in range(grid_size):
        for j in range(grid_size):
            new_grid[i][grid_size - 1 - j] = grid[i][j]
    return new_grid


def get_grid_orientation_variants(grid):
    variants = list()
    rotated_grid = rotate_grid_90_degrees_clockwise(grid)
    variants.append(grid)
    variants.append(rotated_grid)
    variants.append(flip_grid_horizontally(grid))
    variants.append(flip_grid_horizontally(rotated_grid))
    variants.append(flip_grid_vertically(grid))
    variants.append(flip_grid_vertically(rotated_grid))
    variants.append(flip_grid_horizontally(flip_grid_vertically(grid)))
    variants.append(flip_grid_horizontally(flip_grid_vertically(rotated_grid)))
    return variants


def get_validation_distance_map(actual_id_to_position_map):
    distance_map = dict()
    for id, position in actual_id_to_position_map.items():
        x, y = position
        for other_id, other_position in actual_id_to_position_map.items():
            if id == other_id:
                continue
            ox, oy = other_position
            distance_map[(id,other_id)] = (x - ox, y - oy)
    return distance_map


def is_valid_grid_orientation(actual_id_to_position_map, grid):
    for id, position in actual_id_to_position_map.items():
        x, y = position
        gx, gy = get_grid_position(grid, id)
        for other_id, other_position in actual_id_to_position_map.items():
            if id == other_id:
                continue

            ox, oy = other_position
            ogx, ogy = get_grid_position(grid, other_id)
            logger.debug(f"Comparing ID {id} at ({x},{y}) with other ID {other_id} at ({ox},{oy}) against grid positions ({gx},{gy}) and ({ogx},{ogy})")
            if  (x - ox, y - oy) != (gx - ogx, gy - ogy):
                return False
    return True

import math

def populate_grid_around_central_id(id_map):
    grid_size = int(math.sqrt(len(id_map)))
    grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]

    central_id = get_central_id(id_map.copy())
    x = grid_size // 2
    y = grid_size // 2
    grid[x][y] = central_id

    # Populate cardinal points (using arbitrary orientation)
    update_map = initialise_grid_around_central_id(grid, x, y, central_id, id_map)  
    logger.debug(f"Initial update map: {update_map}")
    logger.debug(f"Grid after initial update: \n{grid_to_string(grid)}")
    return grid, update_map


def get_grid_ids(grid):
    ids = set()
    for row in grid:
        for cell in row:
            if cell is not None:
                ids.add(cell)
    return ids


def populate_grid_around_id(grid, id, id_map):
    (x, y) = get_grid_position(grid, id)
    north_id = get_north_id(grid, x, y)
    south_id = get_south_id(grid, x, y)

    if north_id is None and south_id is not None:
        north_id = get_opposite_cardinal_neighbour_id(id_map, id, south_id) 
        if north_id is not None:
            grid[x][y-1] = north_id

    if north_id is not None and south_id is None:
        south_id = get_opposite_cardinal_neighbour_id(id_map, id, north_id) 
        if south_id is not None:
            grid[x][y+1] = south_id

    east_id = get_east_id(grid, x, y)
    west_id = get_west_id(grid, x, y)

    if east_id is None and west_id is not None:
        east_id = get_opposite_cardinal_neighbour_id(id_map, id, west_id)
        if east_id is not None:
            grid[x+1][y] = east_id

    if east_id is not None and west_id is None:
        west_id = get_opposite_cardinal_neighbour_id(id_map, id, east_id)
        if west_id is not None:
            grid[x-1][y] = west_id

    return None


def solve_part2(filename, initial_id_to_position_map, target_id):
    #logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)
    id_map = lines_to_id_map(lines)  

    grid, update_map = populate_grid_around_central_id(id_map)
    logger.debug(f"Initial update map: {update_map}")
    logger.debug(f"Grid after initial update: \n{grid_to_string(grid)}")

    is_grid_full = False
    while not is_grid_full:
        current_grid_ids = get_grid_ids(grid)
        #logger.debug(f"Current grid IDs: {current_grid_ids}")
        next_set = set()
        id_map = lines_to_id_map(lines)
        for id in current_grid_ids:
            neighbour_ids = id_map[id]
            for nid in neighbour_ids:
                #logger.debug(f"Processing neighbour ID: {nid} for ID: {id} neighbour IDs: {neighbour_ids}")
                if nid not in current_grid_ids:
                    next_set.add(id)
                    break

        if not next_set:
            is_grid_full = True
            break

        for next_id in next_set:
            #logger.debug(f"Processing next ID: {next_id}")
            populate_grid_around_id(grid, next_id, id_map)

        current_grid_ids.update(next_set)

        for next_id in next_set:
            #logger.debug(f"Processing next ID: {next_id}")
            populate_grid_around_id(grid, next_id, id_map)

    #logger.debug(f"Next set of IDs to process: {next_set}") 
    #logger.debug(f"Initial ID map: {id_map}")


    #logger.debug(f"Grid: \n{grid_to_string(grid)}")

    grid_list = get_grid_orientation_variants(grid)

    for g in grid_list:
        
        if is_valid_grid_orientation(initial_id_to_position_map, g):
            logger.debug(f"Grid variant with matching orientation found: \n{grid_to_string(g)}")
            px, py = get_grid_position(g, 1)
            x_offset = initial_id_to_position_map[1][0] - px
            y_offset = initial_id_to_position_map[1][1] - py
            tx, ty = get_grid_position(g, target_id)
            return tx + x_offset, ty + y_offset 
    return (0,0)


def get_opposite_cardinal_neighbour_id(id_map, id, neighbour_id):
    id_values = id_map[id]
    neighbour_values = id_map[neighbour_id]

    for v in id_values:
        if neighbour_id == v:
            continue       

        candidate_values = id_map[v]
        shared = neighbour_values.intersection(candidate_values)        
        if 1 == len(shared):
            return v
    return None


def get_single_intersection_id(id_map, central_id, a_id, b_id):
    values = (id_map[a_id]).intersection(id_map[b_id])
    logger.debug(f"Getting single intersection ID for central_id={central_id}, a_id={a_id}, b_id={b_id}, values={values}")
    values.remove(central_id)
    if len(values) == 1:
        return values.pop()
    return None 