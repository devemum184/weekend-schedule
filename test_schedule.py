import pytest
from schedule import get_activity

@pytest.mark.parametrize("hour,minute,expected", [
    (0, 0, "время сна"),
    (7, 0, "гигиенические процедуры"),
    (7, 30, "завтрак"),
    (12, 0, "обед"),
    (12, 30, "проверка почты"),
    (15, 0, "прогулка с друзьями"),
    (18, 0, "досуг"),
    (23, 59, "досуг"),
])
def test_boundaries(hour, minute, expected):
    assert get_activity(hour, minute) == expected

@pytest.mark.parametrize("hour,minute", [
    (-1, 0), (24, 0), (0, -1), (0, 60),
])
def test_invalid(hour, minute):
    with pytest.raises(ValueError):
        get_activity(hour, minute)