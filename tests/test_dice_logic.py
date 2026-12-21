import re

import pytest

from dice_logic import get_dice_variant, get_frame_duration_ms, roll_die, get_dice_sum


def test_roll_die_in_range():
    for _ in range(100):
        result = roll_die()
        assert 1 <= result <= 6


def test_get_dice_variant_format():
    for dots in range(1, 7):
        filename = get_dice_variant(dots)
        assert re.match(rf"^dice_{dots}\([1-4]\)\.png$", filename)


def test_get_dice_variant_invalid():
    with pytest.raises(ValueError):
        get_dice_variant(7)


def test_get_frame_duration_ms():
    assert get_frame_duration_ms(1) == 50
    assert get_frame_duration_ms(2) == 25
    assert get_frame_duration_ms(4) == 12


def test_get_frame_duration_invalid_speed():
    with pytest.raises(ValueError):
        get_frame_duration_ms(3)

def test_get_dice_sum():
    assert get_dice_sum(1, 1) == 2
    assert get_dice_sum(3, 4) == 7
    assert get_dice_sum(6, 6) == 12


def test_get_dice_sum_invalid():
    with pytest.raises(ValueError):
        get_dice_sum(0, 4)
    with pytest.raises(ValueError):
        get_dice_sum(2, 7)