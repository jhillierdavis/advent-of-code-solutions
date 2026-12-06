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


@pytest.mark.parametrize(
    "filename, id, expected",
    [
        pytest.param(input_example, 6, {1, 5, 8, 9}),
        pytest.param(input_example, 1, {3, 4, 6}),
        pytest.param(input_example, 5, {2, 6, 7}),
        pytest.param(input_example, 8, {3, 6, 7}),
        pytest.param(input_example, 9, {2, 4, 6}),
        pytest.param(input_example, 2, {5, 9}),
        pytest.param(input_example, 3, {1, 8}),
        pytest.param(input_example, 4, {1, 9}),
        pytest.param(input_example, 7, {5, 8}),
        pytest.param(input_full, 1631, {179, 424, 611, 947}), # Determined from central ID (1631) from part 1 solution
        pytest.param(input_full, 179, {1534, 1631, 441, 1227}),
        pytest.param(input_full, 424, {1317, 1631, 1418, 533}),
        pytest.param(input_full, 611, {1418, 65, 1631, 1227}),
        pytest.param(input_full, 947, {1534, 1317, 1179, 1631}),
    ],    
)
def test_get_id_map_values(filename, id, expected):
    id_map = solution.lines_to_id_map(solution.fileutils.get_file_lines_from(filename))
    assert expected == id_map.get(id)

@pytest.mark.parametrize(
    "filename, id, neighbour_id, expected",
    [
        pytest.param(input_full, 1631, 179, 424),
        pytest.param(input_full, 1631, 424, 179),
        pytest.param(input_full, 1631, 611, 947),
        pytest.param(input_full, 1631, 947, 611),
    ],    
)
def test_get_opposing_cardinal_neighbour_id(filename, id, neighbour_id, expected):
    id_map = solution.lines_to_id_map(solution.fileutils.get_file_lines_from(filename))
    opposite_cardinal_neighbour_id = solution.get_opposite_cardinal_neighbour_id(id_map, id, neighbour_id)
    assert expected == opposite_cardinal_neighbour_id
    

#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "filename, intial_id_to_position_map, position, expected",
    [
        pytest.param(input_example, {1:(11,20), 2:(10,22), 3:(12,20) }, 7, (12,22)),
        pytest.param(input_full, {1:(47,30), 2:(29,59), 3:(56,35)}, 2026, (33,50)),
    ],    
)
def test_solve_part2(filename, intial_id_to_position_map, position, expected):
    value = solution.solve_part2(filename, intial_id_to_position_map, position)
    assert expected == value
