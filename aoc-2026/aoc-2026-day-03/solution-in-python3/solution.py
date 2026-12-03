# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')

import grid_pattern_helper

def file_to_grid(filename):
    lines = fileutils.get_file_lines_from(filename)
    return [line.strip('\n') for line in lines]


def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    grid = file_to_grid(filename)
    return grid_pattern_helper.count_cells_forming_square_corners(grid)



def solve_part2(filename):
    #logger.debug("TODO: Implement Part 2")
    grid = file_to_grid(filename)
    return grid_pattern_helper.count_cells_forming_rhombus_corners(grid)
