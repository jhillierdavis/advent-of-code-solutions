from fileinput import filename

import pytest

import solution

input_example = "AOC-2026-Day-08_Puzzle-Input-Example.txt"
input_full = "AOC-2026-Day-08_Puzzle-Input-Full.txt"


@pytest.mark.parametrize(
    "seed, start, length, expected",
    [
        pytest.param("abcde", 60, 8, "dceacbed"),
        pytest.param("vfdshmpk", 1666, 16, "mhsvkpmhfdvksdpm"),
        pytest.param("abcde",  100000000000060, 8, "edebcaac"),
        pytest.param("vfdshmpk",  100000000000000 + 1666, 16, "vkpmshfdvkppdshf"),
    ],    
)
def test_generate_password(seed, start, length, expected):
    value = solution.generate_password(seed, start, length)    
    assert expected == value


@pytest.mark.parametrize(
    "seed, start, expected",
    [
        pytest.param("abcde", 1, "a"),
        pytest.param("abcde", 2, "b"),
        pytest.param("abcde", 3, "c"),
        pytest.param("abcde", 4, "d"),
        pytest.param("abcde", 5, "e"),
        pytest.param("abcde", 6, "a"),
        pytest.param("abcde", 7, "c"),
        pytest.param("abcde", 8, "b"),
        pytest.param("abcde", 9, "e"),
        pytest.param("abcde", 10, "d"),
        pytest.param("abcde", 11, "c"),
        pytest.param("abcde", 60, "d"),
        pytest.param("abcde", 61, "c"),
        pytest.param("abcde", 62, "e"),
        pytest.param("abcde", 63, "a"),
        pytest.param("abcde", 64, "c"),
        pytest.param("abcde", 65, "b"),
        pytest.param("abcde", 66, "e"),
        pytest.param("abcde", 67, "d"),
    ],    
)
def test_get_nth_char_in_generated_password(seed, start, expected):
    value = solution.get_nth_char_in_generated_password(seed, start)    
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, "dceacbed"),
        pytest.param(input_full, "mhsvkpmhfdvksdpm"),
    ],    
)
def test_solve_part1(filename, expected):
    value = solution.solve_part1(filename)    
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, expected",
    [
        pytest.param(input_example, "edebcaac"),
        pytest.param(input_full, "vkpmshfdvkppdshf"),
    ],    
)
def test_solve_part2(filename, expected):
    value = solution.solve_part2(filename)    
    assert expected == value
