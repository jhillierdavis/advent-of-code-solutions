# Shared helper libraries
from helpers import file_helper , grid_helper, grid_path_helper

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')

def get_room_id(text):
    parts = text.split()
    if len(parts) > 1:
        return parts[1][1]
    return None


def solve_in_mundane_mode(filename):
    text = file_helper.get_text(filename)
    #logger.debug("Read text from file: %s", text)

    sections = text.split('\n\n\n')


    room_map = {}
    template_map = {}
    for section in sections:
        logger.debug("Processing section: %s", section)

        sub_sections = section.split("\n\n")
        logger.debug("Sub-sections: %s", sub_sections)
        assert len(sub_sections) == 3, f"Sub-section must have at least 3 lines : {sub_sections}"
        room_id = get_room_id(sub_sections[0])
        template_map[room_id] = grid_helper.to_grid2d(sub_sections[1])
        room_map[room_id] = grid_helper.to_grid2d(sub_sections[2])


    for room_id in room_map:
        room = room_map[room_id]
        template = template_map[room_id]
        # Perform some processing with room and template
        logger.debug("Processing room_id: %s", room_id)
        logger.debug("Room grid: %s", room)
        logger.debug("Template grid: %s", template) 
  

    g2d_template = template_map['T']
    mundane_grid = [list('?' * (g2d_template.width * g2d_template.width)) for _ in range(g2d_template.height * g2d_template.height)]



    for y in range(g2d_template.height):
        for x in range(g2d_template.width):
            cell_value = g2d_template.grid[y][x]
            #logger.debug(f"Processing template cell at ({x}, {y}): {cell_value}")
            g2d_room = room_map[cell_value]
            for sub_y in range(g2d_room.height):
                for sub_x in range(g2d_room.width):
                    mundane_grid[y * g2d_room.height + sub_y][x * g2d_room.width + sub_x] = g2d_room.grid[sub_y][sub_x]

    #logger.debug("Mundane grid: %s", mundane_grid)
    mundane_grid_str = grid_helper.to_string(mundane_grid)
    logger.debug("Mundane grid string: \n%s", mundane_grid_str)

    start_positions = set()
    end_positions = set()
    width = len(mundane_grid[0])
    height = len(mundane_grid)
    for y in range(height):
            x = 0
            if mundane_grid[y][0] == '.':
                start_positions.add((y,x))
            if mundane_grid[y][width - 1] == '.':
                end_positions.add((y, width - 1))
    logger.debug("Start positions: %s", start_positions)
    logger.debug("End positions: %s", end_positions)

    shortest_path_length = set()

    for start in start_positions:
        for end in end_positions:
            # Implement pathfinding logic here to find the shortest path from start to end
            # For now, just add a placeholder value
            result = grid_path_helper.shortest_path(mundane_grid, start, end)
            if result is not None:
                steps, path = result
                shortest_path_length.add(steps)

    return min(shortest_path_length) if shortest_path_length else None


def solve_in_recursive_mode(filename):

    return "TODO"
