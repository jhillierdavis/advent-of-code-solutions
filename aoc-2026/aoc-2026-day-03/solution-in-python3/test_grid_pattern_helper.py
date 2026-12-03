import pytest

import grid_pattern_helper

part1_example_grid0 = [
    ".....",
    ".....",
    ".....",
    ".....",
    ".....",
]

part1_example_grid1 = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#",
]

part1_example_grid2 = [
    ".#..#",
    ".....",
    ".....",
    ".#..#",
    ".....",
]

part1_example_grid3 = [
    ".....",
    ".....",
    ".##..",
    ".##..",
    ".....",
]

part1_example_grid4 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#",
]

part1_example_grid5 = [
    "#..#",
    ".##.",
    ".##.",
    "#..#",
]

part1_example_grid6 = [
    "#...#",
    ".....",
    "..#.#",
    ".....",
    "#.#.#",
]

part1_example_grid7 = [
    "#...#..",
    ".......",
    "..#...#",
    ".......",
    "#...#..",
    ".......",
    "..#...#",
]

part1_example_grid8 = [
    ".##..",
    ".##.#",
    ".....",
    "#.##.",
    "..##.",
]

part1_example_grid9 = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#",
]

part1_example_grid10 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####",
]


part2_example_grid0 = [
    ".....",
    ".....",
    ".....",
    ".....",
    ".....",
]


part2_example_grid1 = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#",
]

part2_example_grid2 = [
    ".#...",
    "....#",
    ".....",
    "#....",
    "...#.",
]


part2_example_grid3 = [
    "..#..",
    ".....",
    "#...#",
    ".....",
    "..#..",
]

part2_example_grid4 = [
    "....#..",
    ".......",
    "#......",
    ".......",
    "......#",
    ".......",
    "..#....",
]

part2_example_grid5 = [
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
]

part2_example_grid6 = [
    "..#....",
    "....#..",
    ".#....#",
    "...#...",
    "#....#.",
    "..#....",
    "....#..",
]
part2_example_grid7 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#",
]

part2_example_grid8 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
]


@pytest.mark.parametrize(
    "input, expected",
    [
        pytest.param(part1_example_grid0, 0),
        pytest.param(part1_example_grid1, 1),
        pytest.param(part1_example_grid2, 1),
        pytest.param(part1_example_grid3, 1),
        pytest.param(part1_example_grid4, 1),
        pytest.param(part1_example_grid5, 2),
        pytest.param(part1_example_grid6, 2),
        pytest.param(part1_example_grid7, 2),
        pytest.param(part1_example_grid8, 2),
        pytest.param(part1_example_grid9, 5),
        pytest.param(part1_example_grid10, 30),
    ],    
)
def test_count_cells_forming_square_corners(input, expected):
    value = grid_pattern_helper.count_cells_forming_square_corners(input)
    assert expected == value


part2_example_grid0 = [
    ".....",
    ".....",
    ".....",
    ".....",
    ".....",
]


part2_example_grid1 = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#",
]

part2_example_grid2 = [
    ".#...",
    "....#",
    ".....",
    "#....",
    "...#.",
]


part2_example_grid3 = [
    "..#..",
    ".....",
    "#...#",
    ".....",
    "..#..",
]

part2_example_grid4 = [
    "....#..",
    ".......",
    "#......",
    ".......",
    "......#",
    ".......",
    "..#....",
]

part2_example_grid5 = [
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
    ".......",
    ".......",
    "#..#..#",
]

part2_example_grid6 = [
    "..#....",
    "....#..",
    ".#....#",
    "...#...",
    "#....#.",
    "..#....",
    "....#..",
]
part2_example_grid7 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#",
]

part2_example_grid8 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
]



@pytest.mark.parametrize(
    "input, expected",
    [
        pytest.param(part2_example_grid0, 0),
        pytest.param(part2_example_grid1, 1),
        pytest.param(part2_example_grid2, 1),
        pytest.param(part2_example_grid3, 1),
        pytest.param(part2_example_grid4, 1),
        pytest.param(part2_example_grid5, 6),
        pytest.param(part2_example_grid6, 6),
        pytest.param(part2_example_grid7, 5),
        pytest.param(part2_example_grid8, 196),
    ],    
)
def test_count_cells_forming_rhombus_corners(input, expected):
    value = grid_pattern_helper.count_cells_forming_rhombus_corners(input)   
    assert expected == value