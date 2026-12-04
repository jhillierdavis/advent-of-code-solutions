import pytest

import solution

input_example = "AOC-2026-Day-04_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-04_Puzzle-Input-Full.txt"


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, 16),
        pytest.param(input_full, 7909),
    ],    
)
def test_solve_part1(filename, expected):
    value = solution.solve_part1(filename)
    assert expected == value


input_example_part2 = "AOC-2026-Day-04_Puzzle-Input-Example_Part2.txt"


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example_part2, 16),
        pytest.param(input_full, 1989),
    ],    
)
def test_solve_part2(filename, expected):
    value = solution.solve_part2(filename)
    assert expected == value
