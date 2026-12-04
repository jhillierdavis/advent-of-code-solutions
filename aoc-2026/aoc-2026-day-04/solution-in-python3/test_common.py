import pytest

import common


#@pytest.mark.skip(reason="Ignoring this test for now")
@pytest.mark.parametrize(
    "input, expected",
    [
        pytest.param("rgbrgbrgbr", 3),
        pytest.param("?rv", 2),
        pytest.param("o??v???y", 5),
        pytest.param("??bg?v??", 4),
        pytest.param("??b?????", 1),
        pytest.param("???", 1),
        pytest.param("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
        pytest.param("abcdefghijklmnopqrstuvwxyz", 26), # No repeating pattern, so the length is the string itself
    ],    
)
def test_get_shortest_repeating_pattern_length(input, expected):
    value = common.get_shortest_repeating_pattern_length(input)
    assert expected == value