# Shared helper libraries
from os import path

from helpers import fileutils, grid_helper, grid_path_helper as dijkstra, file_helper

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def solve_maze(maze_lines):
    g2d = grid_helper.to_grid2d(maze_lines)
    #logger.debug(f"Grid:\n{g2d}")

    g = g2d.grid
    g_str = grid_helper.to_string(g)
    #logger.debug(f"Grid string:\n{g_str}")

    robot_positions = grid_helper.find_all(g, '@')
    #logger.debug(f"Robot positions: {robot_positions}")

    shelter_positions = grid_helper.find_all(g, 'S')
    #logger.debug(f"Shelter positions: {shelter_positions}")

    for sp in shelter_positions:
        g[sp[0]][sp[1]] = '.'

    g_str = grid_helper.to_string(g)
    #logger.debug(f"Grid string:\n{g_str}")

    steps_map = {}

    for i, rp in enumerate(robot_positions):
        steps_map[i] = 1000000000
        for sp in shelter_positions:
            result = dijkstra.shortest_path(g, rp, sp)
            #logger.debug(f"result: {result}")
            if not result:
                continue

            steps, path = result    
            #logger.debug(f"Robot at {rp} can reach shelter at {sp} after {steps} steps path={path}")
            if steps is not None and steps < steps_map[i]:
                steps_map[i] = steps

    #logger.debug(f"Steps map: {steps_map}")
    ans = 0
    for k,v in steps_map.items():
        ans += v

    return ans  


def solve_part1(filename):
    #logger.debug("TODO: Implement Part 1")
    #lines = fileutils.get_file_lines_from(filename)

    #text = file_helper.get_text(filename)

    sections = file_helper.get_text_sections(filename)

    ans = 1
    for section in sections:
        #logger.debug(f"Processing section:\n{section}")
        result = solve_maze(section)
        #logger.debug(f"Result for section:\n{section}\n{result}")

        ans *= result

    return ans


def solve_part2(filename):
    logger.debug("TODO: Implement Part 2")
    lines = fileutils.get_file_lines_from(filename)

    return "TODO"
