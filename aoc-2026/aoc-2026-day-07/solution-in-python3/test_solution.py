import pytest

import solution

input_example = "AOC-2026-Day-07_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-07_Puzzle-Input-Full.txt"
    

#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, (10185,13797)),
        pytest.param(input_full, (19621,15815)),
    ],    
)
def test_solve_part1(filename, expected):
    value = solution.solve_part1(filename)
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, target_label,expected",
    [
        pytest.param(input_example, 'SHOVEL', (10185,13797)), # As for Part 1
        pytest.param(input_full, 'SHOVEL', (19621,15815)), # As for Part 1
        pytest.param(input_full, 'X', (18190, 16368)),
    ],    
)
def test_solve_part2_using_z3(filename, target_label, expected):
    # Test the Z3 solver approach
    value = solution.solve_part2_using_z3(filename, target_label)
    assert expected == value


#@pytest.mark.skip(reason="Ignore for now")
@pytest.mark.parametrize(
    "filename, target_label,expected",
    [
        pytest.param(input_example, 'SHOVEL', (10185,13797)), # As for Part 1
        pytest.param(input_full, 'SHOVEL', (19621,15815)), # As for Part 1
        pytest.param(input_full, 'X', (18190, 16368)),
    ],    
)
def test_solve_part2_using_gaussian_elimination(filename, target_label, expected):    
    # Test the AI generated Gaussian elimination solver approach
    value = solution.solve_part2_using_gaussian_elimination(filename, target_label)
    assert expected == value
