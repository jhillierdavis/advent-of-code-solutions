import pytest

import solution

input_example = "AOC-2026-Day-06_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-06_Puzzle-Input-Full.txt"


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, 6),
        pytest.param(input_full, 1631),
    ],    
)
def test_solve_part1(filename, expected):
    value = solution.solve_part1(filename)
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, intial_id_to_position_map, position, expected",
    [
        pytest.param(input_example, {1:(11,22), 2:(10,22), 3:(12,20)}, 7, (12,22)),
        #pytest.param(input_full, {1:(47,30), 2:(29,59), 3:(56,35)}, 2026, -1),
    ],    
)
def test_solve_part2(filename, intial_id_to_position_map, position, expected):
    value = solution.solve_part2(filename, intial_id_to_position_map, position)
    assert expected == value
