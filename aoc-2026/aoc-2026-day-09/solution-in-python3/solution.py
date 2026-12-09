# Shared helper libraries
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
                logger.debug(f"Fixing block at col {col-1}, row 0")
                g.grid[0][col-1] = '7'
            if col < g.width - 1 and g.grid[0][col+1] == '.':
                g.grid[0][col+1] = 'F'

        cell = g.grid[g.height - 1][col]
        #logger.debug(f"Checking cell at col {col}, row {g.height - 1}: {cell}")
        if cell == '#':
            logger.debug(f"Found block at col {col}, row {g.height - 1}")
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
    north_open = ('F', '7', '|')
    south_open = ('J', 'L', '|')
    east_open = ('7', 'J', '-')
    west_open = ('L', 'F', '-')
    north_closed = (None, '#', '-', 'L', 'J') 
    south_closed = (None, '#', '-', 'F', '7')
    west_closed = (None, '#', '|', '7', 'J')
    east_closed = (None, '#', '|', 'L', 'F')

    # case '#'
    #if north in north_closed and south in south_closed and east in east_closed and west in west_closed:
    #    return '#'

    # case '|':
    if east in east_closed and west in west_closed:
        return '|'

    # case '-':
    if north in north_closed and south in south_closed:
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

                if north and south:
                    if north in ('F', '7','|') and south in ('J', 'L', '|'):
                        g.grid[row][col] = '|'
                    elif north in ('F', '7', '|') and south in ('F', '7'):
                        if not west:
                            g.grid[row][col] = 'L'
                        if not east:
                            g.grid[row][col] = 'J'
                    elif north in ('J', 'L') and south in ('L', 'J', '|'):
                        if not west:
                            g.grid[row][col] = 'F'
                        if not east:
                            g.grid[row][col] = '7'
                if east and west: 
                    if west in ('F', 'L', '-') and east in ('J', '7','-'):
                        g.grid[row][col] = '-'
                    elif west in ('F', 'L','-') and east in ('F', 'L'):
                        if not north:
                            g.grid[row][col] = '7'
                        if not south:
                            g.grid[row][col] = 'J'
                    elif west in ('7', 'J') and east in ('7', 'J','-'):
                        if not north:
                            g.grid[row][col] = 'F'
                        if not south:
                            g.grid[row][col] = 'L'

                if east in ('F', 'L') and north in ('J', 'L') and south in ('.', '|') and west in ('.', '-'):
                    g.grid[row][col] = '7'
                elif west in ('J', '7') and north in ('J', 'L') and south in ('.', '|') and east in ('.', '-'):
                    g.grid[row][col] = 'F'
                elif east in ('F', 'L') and south in ('J', '7') and north in ('.', '|') and west in ('.', '-'):
                    g.grid[row][col] = 'J'
                elif west in ('J', '7') and south in ('J', '7') and north in ('.', '|') and east in ('.', '-'):
                    g.grid[row][col] = 'L'
                """
                elif (west in ('|', 'J', '7') or east in ('|', 'F', 'L')) and (north in ('|', 'F', '7') or south in ('|', 'L', 'J')):
                    g.grid[row][col] = '|'
                """     

                g.grid[row][col] = get_cell_value(g.grid[row][col], north, south, east, west)
    return g


def fix_grid(grid2d):
    # Implement the logic to fix the grid here

    fix_corners_of_grid(grid2d)
    for _ in range(10):
        fix_edge_blocks_in_grid(grid2d)
        fix_connectors_in_grid(grid2d)


    grid_str = grid_helper.to_string(grid2d.grid)
    logger.debug(f"Fixed grid:\n{grid_str}")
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


def solve_part2(filename):
    logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)

    return "TODO"
