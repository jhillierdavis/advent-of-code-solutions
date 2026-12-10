import pytest

import solution

input_example = "AOC-2026-Day-10_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-10_Puzzle-Input-Full.txt"


example_maze_1 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################"""

example_maze_2 = """#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################"""

example_maze_3 = """#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

@pytest.mark.parametrize(
    "maze, expected",
    [
        pytest.param(example_maze_1, 28),
        pytest.param(example_maze_2, 36),
        pytest.param(example_maze_3, 48),
    ],    
)
def test_solve_maze(maze, expected):
    value = solution.solve_maze(maze)
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, 48384),
        pytest.param(input_full, 53528903680),
    ],    
)
def test_solve_part1(filename, expected):
    value = solution.solve_part1(filename)
    assert expected == value


@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, -1),
        #pytest.param(input_full, -1),
    ],    
)
def test_solve_part2(filename, expected):
    value = solution.solve_part2(filename)  
    assert expected == value
