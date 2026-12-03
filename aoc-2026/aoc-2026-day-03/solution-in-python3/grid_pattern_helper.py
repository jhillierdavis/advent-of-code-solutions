def get_matching_cells(grid: list[str], cell_to_match:str='#') -> set[tuple[int, int]]:
    # Return a set of coordinates (x, y) for cells that match the specified character in the grid

    matching_location_set = set()
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == cell_to_match:
                matching_location_set.add((x, y))
    return matching_location_set


def count_cells_forming_square_corners(grid: list[str], occupied_cell:str='#') -> int: 
    # Count the number of cells that form the corners of squares

    occupied = get_matching_cells(grid, occupied_cell)

    # Iterate over all pairs of occupied cells to check for square corners
    count = 0
    for x1, y1 in occupied:
        for x2, y2 in occupied:
            if x2 > x1 and y2 > y1 and (x2 - x1) == (y2 - y1):
                if ((x1, y2) in occupied and (x2, y1) in occupied):
                    count += 1

    return count


def count_cells_forming_rhombus_corners(grid: list[str], occupied_cell:str='#') -> int:
    # Count the number of cells that form the corners of rhombuses

    occupied = get_matching_cells(grid, occupied_cell)

    count = 0
    for x1, y1 in occupied:
        for x2, y2 in occupied:

            # Look for diagonal, checking (x2,y2) is right & down relative to (x1,y1)
            if x2 > x1 and y2 > y1:
                x_diff = x2 - x1
                y_diff = y2 - y1

                # Check if (x1, y1) and (x2, y2) can form the diagonal of a square
                if x_diff == y_diff:
                    # Check if the other two corners of the square exist
                    if ((x1, y2) in occupied and (x2, y1) in occupied):
                        count += 1

                # Check for rhombus corners based on the diagonal (x1, y1) to (x2, y2)
                x4 = x1 - y_diff
                y4 = y1 + x_diff
                x3 = x4 + x_diff
                y3 = y4 + y_diff
                if (x3, y3) in occupied and (x4, y4) in occupied:
                    count += 1
                    continue

    return count