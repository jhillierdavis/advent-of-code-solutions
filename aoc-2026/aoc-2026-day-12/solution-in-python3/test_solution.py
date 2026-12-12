import pytest

import solution

input_example = "AOC-2026-Day-12_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-12_Puzzle-Input-Full.txt"


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, 40),
        #pytest.param(input_full, ),
    ],    
)
def test_solve_in_mundane_mode(filename, expected):
    value = solution.solve_in_mundane_mode(filename)
    assert expected == value


@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, 19472200),
        #pytest.param(input_full, -1),
    ],    
)
def test_solve_in_recursive_mode(filename, expected):
    value = solution.solve_in_recursive_mode(filename)
    assert expected == value
