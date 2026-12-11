# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def cacluate_acc_expression(acc, expression):
       if " if " in expression and " else " not in expression:
           expression = f"{expression} else {acc}"       
       result = eval(expression)        
       return result


def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    lines = fileutils.get_file_lines_from(filename)
    
    acc = 2026
    for line in lines:
       parts = line.split(' = ')
       acc = cacluate_acc_expression(acc, parts[1])

    return acc


def solve_part2(filename):
    logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)

    return "TODO"
