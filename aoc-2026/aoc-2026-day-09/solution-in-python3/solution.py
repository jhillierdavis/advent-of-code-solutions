# Shared helper libraries
from copy import deepcopy
import re
from unittest import case

from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')

north_open = ('F', '7', '|')
south_open = ('J', 'L', '|')
east_open = ('7', 'J', '-')
west_open = ('L', 'F', '-')
north_closed = (None, '#', '-', 'L', 'J') 
south_closed = (None, '#', '-', 'F', '7')
west_closed = (None, '#', '|', '7', 'J')
east_closed = (None, '#', '|', 'L', 'F')


def get_print_time_map():
    print_time_map = {}
    print_time_map['|'] = 2
    print_time_map['-'] = 3
    print_time_map['F'] = 5
    print_time_map['7'] = 7
    print_time_map['L'] = 11
    print_time_map['J'] = 13
    return print_time_map


from helpers import grid_helper


def count_unknown_grid_cells(grid2d):
    count = 0
    for row in range(grid2d.height):
        for col in range(grid2d.width):
            if grid2d.grid[row][col] == '.':
                count += 1
    return count


def calculate_grid_print_time(grid2d):
    ptm = get_print_time_map()

    grid = grid2d.grid
    total_time = 0
    for row in range(grid2d.height):
        for col in range(grid2d.width):
            cell = grid[row][col]
            if cell in ptm:
                position_factor = 1 + row + (col * 1000)
                time = ptm[cell] * position_factor
                total_time += time
    return total_time


def calculate_print_time_from_grid_text(grid_text) -> int:
    g2d = grid_helper.to_grid2d(grid_text)
    #logger.debug(f"Grid 2D: {g2d}")

    return calculate_grid_print_time(g2d)

def fix_corners_of_grid(g):
    if '.' == g.grid[0][0]:
        g.grid[0][0] = 'F'  

    if '.' == g.grid[0][g.width - 1]:
        g.grid[0][g.width - 1] = '7'

    if '.' == g.grid[g.height - 1][0]:
        g.grid[g.height - 1][0] = 'L'

    if '.' == g.grid[g.height - 1][g.width - 1]:
        g.grid[g.height - 1][g.width - 1] = 'J'

    return g


def fix_edge_blocks_in_grid(g):  
    #logger.debug(f"Fixing blocks in grid of width {g.width} and height {g.height}")

    for col in range(g.width):
        cell = g.grid[0][col]
        #logger.debug(f"Checking cell at col {col}, row 0: {cell}")
        if cell == '#':
            #logger.debug(f"Found block at col {col}, row 0")
            if col > 0 and g.grid[0][col-1] == '.':
                #logger.debug(f"Fixing block at col {col-1}, row 0")
                g.grid[0][col-1] = '7'
            if col < g.width - 1 and g.grid[0][col+1] == '.':
                g.grid[0][col+1] = 'F'

        cell = g.grid[g.height - 1][col]
        #logger.debug(f"Checking cell at col {col}, row {g.height - 1}: {cell}")
        if cell == '#':
            #logger.debug(f"Found block at col {col}, row {g.height - 1}")
            if col > 0 and g.grid[g.height - 1][col-1] == '.':
                g.grid[g.height - 1][col-1] = 'J'
            if col < g.width - 1 and g.grid[g.height - 1][col+1] == '.':
                g.grid[g.height - 1][col+1] = 'L'

    for row in range(g.height):
        cell = g.grid[row][0]
        if cell == '#':
            if row > 0 and g.grid[row-1][0] == '.':
                g.grid[row-1][0] = 'L'
            if row < g.height - 1 and g.grid[row+1][0] == '.':
                g.grid[row+1][0] = 'F'

        cell = g.grid[row][g.width - 1]
        if cell == '#':
            if row > 0 and g.grid[row-1][g.width - 1] == '.':
                g.grid[row-1][g.width - 1] = 'J'
            if row < g.height - 1 and g.grid[row+1][g.width - 1] == '.':
                g.grid[row+1][g.width - 1] = '7'    
    return g


def get_cell_value(current_value, north, south, east, west):


    # case '#'
    if north in north_closed and south in south_closed and east in east_closed and west in west_closed:
        return '#'

    # case '|':
    if not (north in north_closed or south in south_closed): 
        if (east in east_closed and west in west_closed) or (north in north_open and south in south_open):
            return '|'

    # case '-':
    if (north in north_closed and south in south_closed) or (east in east_open and west in west_open):
        return '-'

    # case '7'
    if (west in west_open and south in south_open) or (north in north_closed and east in east_closed):
        return '7'

    # case 'F'
    if (east in east_open and south in south_open) or (north in north_closed and west in west_closed):
        return 'F'

    # case 'L'
    if (north in north_open and east in east_open) or ( west in west_closed and south in south_closed):
        return 'L'

    # case 'J'
    if (north in north_open and west in west_open) or (east in east_closed and south in south_closed):
        return 'J'

    return current_value


def fix_connectors_in_grid(g):

    for row in range(g.height):
        for col in range(g.width):
            cell = g.grid[row][col]
            if cell == '.':
                north, south, east, west = None, None, None, None
                if row > 0:
                    north = g.grid[row-1][col]
                if row < g.height - 1:
                    south = g.grid[row+1][col]
                if col > 0:
                    west = g.grid[row][col-1]
                if col < g.width - 1:
                    east = g.grid[row][col+1]    

                g.grid[row][col] = get_cell_value(g.grid[row][col], north, south, east, west)
    return g


def fix_grid(grid2d):
    fix_corners_of_grid(grid2d)
    last_unknown_count = count_unknown_grid_cells(grid2d)
    current_unknown_count = 0
    while current_unknown_count != last_unknown_count:
        last_unknown_count = current_unknown_count
        fix_edge_blocks_in_grid(grid2d)
        fix_connectors_in_grid(grid2d)     
        current_unknown_count = count_unknown_grid_cells(grid2d)

    #grid_str = grid_helper.to_string(grid2d.grid)
    #logger.debug(f"Fixed grid:\n{grid_str}")
    return grid2d


def fix_grid_from_filename(filename):
    #lines = fileutils.get_file_lines_from(filename)
    grid_text = fileutils.get_text_from(filename)
    g2d = grid_helper.to_grid2d(grid_text)

    g2d = fix_grid(g2d)

    return calculate_grid_print_time(g2d)

    
def solve_part1(filename):
    grid_text = fileutils.get_text_from(filename)
    g2d = grid_helper.to_grid2d(grid_text)

    g2d = fix_grid(g2d)

    return calculate_grid_print_time(g2d)


def get_grid_path_cells(g2d):
    valid = ['-','|','7', 'F', 'L', 'J']
    path_cells = []
    for row in range(g2d.height):
        for col in range(g2d.width):
            if g2d.grid[row][col] in valid:
                path_cells.append((row, col))
    return path_cells


def get_neigbour_north(g2d, cell):
    row, col = cell
    if row > 0 and g2d.grid[row-1][col]:
        return (row-1, col)
    return None

def get_neigbour_south(g2d, cell):
    row, col = cell
    if row < g2d.height - 1 and g2d.grid[row+1][col]:
        return (row+1, col)
    return None

def get_neigbour_west(g2d, cell):
    row, col = cell
    if col > 0 and g2d.grid[row][col-1]:
        return (row, col-1)
    return None

def get_neigbour_east(g2d, cell):
    row, col = cell
    if col < g2d.width - 1 and g2d.grid[row][col+1]:
        return (row, col+1)
    return None

def is_valid_path_cell(g2d, cell):
    row, col = cell
    valid = ['-','|','7', 'F', 'L', 'J']
    return g2d.grid[row][col] in valid


def get_neighbouring_path_cells(g2d, cell, value):
    #row, col = cell

    north = get_neigbour_north(g2d, cell)
    south = get_neigbour_south(g2d, cell)
    west = get_neigbour_west(g2d, cell)
    east = get_neigbour_east(g2d, cell)
    neighbours = set()
    if value == '|':
        if north and is_valid_path_cell(g2d, north):
            neighbours.add(north)
        if south and is_valid_path_cell(g2d, south):
            neighbours.add(south)
    elif value == '-':
        if west and is_valid_path_cell(g2d, west):
            neighbours.add(west)
        if east and is_valid_path_cell(g2d, east):
            neighbours.add(east)
    elif value == 'L':
        if north and is_valid_path_cell(g2d, north):
            neighbours.add(north)
        if east and is_valid_path_cell(g2d, east):
            neighbours.add(east)
    elif value == 'F':
        if south and is_valid_path_cell(g2d, south):
            neighbours.add(south)
        if east and is_valid_path_cell(g2d, east):
            neighbours.add(east)
    elif value == '7':
        if south and is_valid_path_cell(g2d, south):
            neighbours.add(south)
        if west and is_valid_path_cell(g2d, west):
            neighbours.add(west)
    elif value == 'J':
        if north and is_valid_path_cell(g2d, north):
            neighbours.add(north)
        if west and is_valid_path_cell(g2d, west):
            neighbours.add(west) 

    #if cell in neighbours:
    #    neighbours.remove(cell)

    return neighbours


def has_sub_loop(g2d, start_position=None):
    path_cells = get_grid_path_cells(g2d)
    size_to_match = len(path_cells)


    start_cells = set()
    if start_position:
        if start_position not in path_cells:
            raise ValueError("Start position is not a valid path cell")
        start_cells.add(start_position)

    for cell in [c for c in path_cells if g2d.grid[c[0]][c[1]] != 'F']:
        start_cells.add(cell)

    for start_cell in start_cells:
        loop_size = get_loop_size(g2d, start_cell)
        if loop_size >=4 and loop_size != size_to_match:
            return True
    return False

 

def get_loop_size(g2d, start_position=None):
    path_cells = get_grid_path_cells(g2d)
    max_path_size = len(path_cells)
    #logger.debug(f"Path cells: {path_cells} size_to_match: {size_to_match}")

    if max_path_size < 4: # Smallest possible closed loop requires 4 cells
        return 0

    steps = 0
    processed_cells = list()
    current_cell = start_position if start_position else path_cells[0]
    for _ in range(max_path_size):
        # Implement path traversal logic here
        row, col = current_cell
        value = g2d.grid[row][col]
        #logger.debug(f"Processing current_cell: {current_cell} with value: {value}")
        processed_cells.append(current_cell)

        path_cells = get_neighbouring_path_cells(g2d, current_cell, value)
        if len(path_cells) != 2:
            #logger.debug(f"Invalid number of neighbouring path cells: {len(path_cells)} for current_cell: {current_cell}")
            return 0

        current_cell = path_cells.pop()
        if current_cell in processed_cells:
            current_cell = path_cells.pop() 
        
        
        steps += 1
        if not current_cell or current_cell in processed_cells:
            break
        
    return steps


def has_single_closed_loop_path(g2d):
    path_cells = get_grid_path_cells(g2d)
    size_to_match = len(path_cells)
    #logger.debug(f"Path cells: {path_cells} size_to_match: {size_to_match}")

    if size_to_match < 4: # Smallest possible closed loop requires 4 cells
        return False

    steps = 0
    processed_cells = list()
    current_cell = path_cells[0]
    for i in range(size_to_match):
        # Implement path traversal logic here
        row, col = current_cell
        value = g2d.grid[row][col]
        #logger.debug(f"Processing current_cell: {current_cell} with value: {value}")
        processed_cells.append(current_cell)

        path_cells = get_neighbouring_path_cells(g2d, current_cell, value)
        if len(path_cells) != 2:
            #logger.debug(f"Invalid number of neighbouring path cells: {len(path_cells)} for current_cell: {current_cell}")
            return False

        current_cell = path_cells.pop()
        if current_cell in processed_cells:
            current_cell = path_cells.pop() 
        
        
        steps += 1
        if not current_cell or current_cell in processed_cells:
            break
        
    #logger.debug(f"steps: {steps}")
    return steps == size_to_match


def get_unknown_cell_positions(g2d):
    unknowns = []
    for row in range(g2d.height):
        for col in range(g2d.width):
            if g2d.grid[row][col] == '.':
                unknowns.append((row, col))
    return unknowns


def get_feasible_values_for_cell(g2d, cell):
    feasible = ['-','|','7', 'F', 'L', 'J', '#']
    
    north = get_neigbour_north(g2d, cell)
    north_value = g2d.grid[north[0]][north[1]] if north else None
    south = get_neigbour_south(g2d, cell)
    south_value = g2d.grid[south[0]][south[1]] if south else None
    west = get_neigbour_west(g2d, cell)
    west_value = g2d.grid[west[0]][west[1]] if west else None
    east = get_neigbour_east(g2d, cell)
    east_value = g2d.grid[east[0]][east[1]] if east else None

    if north_value in north_open or south_value in south_open or west_value in west_open or east_value in east_open:
        feasible = [f for f in feasible if f != '#']

    if north_value in north_closed:
        feasible = [f for f in feasible if f not in ['L', 'J', '|']]

    if south_value in south_closed:
        feasible = [f for f in feasible if f not in ['7', 'F', '|']]

    if west_value in west_closed:
        feasible = [f for f in feasible if f not in ['7', 'J', '-']]    

    if east_value in east_closed:
        feasible = [f for f in feasible if f not in ['F', 'L', '-']]

    return feasible



def repair_grid(g2d):   
    g2d = fix_grid(g2d)
    #grid_str = grid_helper.to_string(g2d.grid)
    #logger.debug(f"Fixed grid (in repair):\n{grid_str}") 

    unknown_cells = get_unknown_cell_positions(g2d)
    if len(unknown_cells) == 0:
        if has_single_closed_loop_path(g2d):   
            grid_str = grid_helper.to_string(g2d.grid)
            logger.debug(f"Repaired grid:\n{grid_str}")              
            return g2d
        return None

    for uc in unknown_cells:
        row, col = uc
        feasible = get_feasible_values_for_cell(g2d, uc)

        for fc in feasible:
            candidate_g2d = deepcopy(g2d)
            candidate_g2d.grid[row][col] = fc
            if has_sub_loop(candidate_g2d):
                continue
            result = repair_grid(candidate_g2d)
            if result:
                return result
    return None


def solve_part2(filename):
    grid_text = fileutils.get_text_from(filename)
    g2d = grid_helper.to_grid2d(grid_text)

    g2d = fix_grid(g2d)
    grid_str = grid_helper.to_string(g2d.grid)
    logger.debug(f"Fixed grid:\n{grid_str}") 

    # Attempt complete repair
    unknown_count = count_unknown_grid_cells(g2d)
    logger.debug(f"Unknown count after repair attempt: {unknown_count}")

    g2d = repair_grid(g2d)
    if g2d is None:
        logger.debug("Failed to repair grid.")
        return None


    return calculate_grid_print_time(g2d)