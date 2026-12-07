from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')

import part1_solver

def solve_part1(filename):
    lines = fileutils.get_file_lines_from(filename)
    return part1_solver.solve_coordinates(lines, 'SHOVEL')
    

import z3_solver

def solve_part2_using_z3(filename, target_label='SHOVEL'):
    lines = fileutils.get_file_lines_from(filename)
    return z3_solver.solve_coordinates(lines, target_label)


import gaussian_elimination_solver

def solve_part2_using_gaussian_elimination(filename, target_label='SHOVEL'):
    lines = fileutils.get_file_lines_from(filename)
    return gaussian_elimination_solver.solve_coordinates(lines, target_label)