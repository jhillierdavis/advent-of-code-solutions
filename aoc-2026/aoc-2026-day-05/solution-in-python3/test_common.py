import pytest

import common


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "input, button_press, expected",
    [
        pytest.param(0, "[1]", 1),
        pytest.param(0, "[2]", 2),
        pytest.param(0, "[9]", 9),
        pytest.param(0, "[3]", 3),
        pytest.param(3, "[3]", 33),
        pytest.param(0, "[*11]", 0),
        pytest.param(123, "[*11]", 1353),
        pytest.param(0, "[/7]", 0),
        pytest.param(16, "[/7]", 2),
        pytest.param(118, "[/7]", 16),
        pytest.param(0, "[0->8]", 8),
        pytest.param(101, "[1->8]", 808),
        pytest.param(123, "[oct]", 173),
        pytest.param(173, "[oct]", 255),
        pytest.param(2, "[bksp]", 0),
        pytest.param(26, "[bksp]", 2),
    ],    
)
def test_process_button_press(input, button_press, expected):
    value = common.process_button_press(input, button_press)
    assert expected == value


#@pytest.mark.skip(reason="TODO: Ignore until implemented")
@pytest.mark.parametrize(
    "button_press_sequence, expected",
    [
        pytest.param("", 0),
        pytest.param("[9] [oct] [bksp]", 1),
        pytest.param("[9] [/2] [/2]", 2),
        pytest.param("[9] [/2]", 4),
        pytest.param("[9] [oct] [/2]", 5),
        pytest.param("[9] [*9] [bksp]", 8),
        pytest.param("[9]", 9),
        pytest.param("[9] [oct]", 11),
        pytest.param("[9] [oct] [oct]", 13),
        pytest.param("[9] [/2] [*9]", 36),
        pytest.param("[9] [*9] [/2]", 40),
        pytest.param("[9] [9] [/2]", 49),
        pytest.param("[9] [*9]", 81),
        pytest.param("[9] [*9] [1->9]", 89),
        pytest.param("[9] [9]", 99),
        pytest.param("[9] [oct] [9]", 119),
        pytest.param("[9] [*9] [oct]", 121),
        pytest.param("[9] [9] [oct]", 143),
        pytest.param("[9] [*9] [*9]", 729),
        pytest.param("[9] [*9] [9]", 819),
        pytest.param("[9] [9] [*9]", 891),
        pytest.param("[9] [9] [9]", 999),
    ],    
)
def test_process_button_press_sequence(button_press_sequence, expected):
    value = common.process_button_press_sequence(button_press_sequence)
    assert expected == value
