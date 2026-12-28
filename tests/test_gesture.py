import numpy as np
import pytest

from gesture import (
    BAR_BOTTOM, BAR_TOP, INDEX_TIP, PINKY_BASE, THUMB_TIP, WRIST,
    draw_volume, pinch_ratio, volume_percent,
)
from hand_tracking import HandDetector


def hand(pinch: int, palm: int = 100, scale: int = 1) -> list[tuple[int, int]]:
    points = [(0, 0)] * 21
    points[WRIST] = (0, 0)
    points[PINKY_BASE] = (0, palm * scale)
    points[THUMB_TIP] = (0, 0)
    points[INDEX_TIP] = (pinch * scale, 0)
    return points


def test_distance_from_the_camera_does_not_matter():
    assert pinch_ratio(hand(80)) == pinch_ratio(hand(80, scale=3)) == pytest.approx(0.8)


def test_a_palm_without_size_is_ignored():
    assert pinch_ratio(hand(50, palm=0)) is None


@pytest.mark.parametrize("ratio, percent", [(0, 0), (0.2, 0), (0.85, 50), (1.5, 100), (4, 100)])
def test_pinch_sets_the_volume(ratio, percent):
    assert volume_percent(ratio) == pytest.approx(percent)


@pytest.mark.parametrize("percent, filled", [(0, False), (50, True), (100, True)])
def test_the_bar_fills_from_the_bottom(percent, filled):
    image = np.zeros((480, 640, 3), np.uint8)
    draw_volume(image, percent)
    assert image[BAR_BOTTOM - 20, 67].any() == filled
    assert image[BAR_TOP + 20, 67].any() == (percent == 100)


def test_an_image_without_a_hand_has_no_landmarks():
    assert HandDetector().find_landmarks(np.zeros((480, 640, 3), np.uint8)) == []
