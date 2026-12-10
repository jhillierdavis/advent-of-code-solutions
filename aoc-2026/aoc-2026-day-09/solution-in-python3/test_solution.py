import pytest

import solution

input_example_initial = "AOC-2026-Day-09-Puzzle-Input-Example-Initial.txt"
input_example = "AOC-2026-Day-09_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-09_Puzzle-Input-Full.txt"


example_fixed_tiny_grid_lines = """F-7
|#|
L-J"""

example_fixed_grid_lines = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""

example_fixed_larger_grid_lines = """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""

@pytest.mark.parametrize(
    "grid_lines, expected",
    [
        pytest.param(example_fixed_tiny_grid_lines, 50104),
        pytest.param(example_fixed_grid_lines, 290521),
        pytest.param(example_fixed_larger_grid_lines, 1853455),
    ],    
)
def test_calculate_print_time_from_grid_text(grid_lines, expected):
    value = solution.calculate_print_time_from_grid_text(grid_lines)
    assert expected == value

@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example_initial, 290521),
    ],    
)
def test_fix_grid_from_filename(filename, expected):
    value = solution.fix_grid_from_filename(filename)
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example_initial, 290521),
        pytest.param(input_example, 1853455),
        pytest.param(input_full, 8039704492), # 8235054731 too high! , 8029336848 too low!
    ],    
)
def test_solve_part1(filename, expected):
    value = solution.solve_part1(filename)
    assert expected == value


input_example_initial_repaired = "AOC-2026-Day-09-Puzzle-Input-Example-Initial-Repaired.txt"
input_example_repaired = "AOC-2026-Day-09_Puzzle-Input-Example-Repaired.txt"
input_example_with_sub_loop = "AOC-2026-Day-09_Puzzle-Input-Example-With-Sub-Loop.txt"

@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example_initial, False),
        pytest.param(input_example, False),
        pytest.param(input_example_initial_repaired, True),
        pytest.param(input_example_repaired, True),
        pytest.param(input_example_with_sub_loop, False),
    ],    
)
def test_has_single_closed_loop_path(filename, expected):
    # Given
    grid_text = solution.fileutils.get_text_from(filename)
    g2d = solution.grid_helper.to_grid2d(grid_text)

    # Then
    value = solution.has_single_closed_loop_path(g2d)
    assert expected == value


@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example_initial, False),
        pytest.param(input_example, False),
        pytest.param(input_example_initial_repaired, False),
        pytest.param(input_example_repaired, False),
        pytest.param(input_example_with_sub_loop, True),
    ],    
)
def test_has_sub_loop(filename, expected):
    # Given
    grid_text = solution.fileutils.get_text_from(filename)
    g2d = solution.grid_helper.to_grid2d(grid_text)

    # Then
    value = solution.has_sub_loop(g2d)
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example_initial, 662985),
        pytest.param(input_example, 2663193),
        #pytest.param(input_full, 8713616219), # Too slow!
    ],    
)
def test_solve_part2(filename, expected):
    value = solution.solve_part2(filename)
    assert expected == value
