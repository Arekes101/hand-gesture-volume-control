"""Turn hand landmarks into a volume, and draw it."""

import math

import cv2
import numpy as np

WRIST, THUMB_TIP, INDEX_TIP, PINKY_BASE = 0, 4, 8, 17
# Pinch distance as a share of palm size, so distance from the camera does not matter.
PINCH_RANGE = (0.2, 1.5)
BAR_TOP, BAR_BOTTOM = 150, 400
PINK, BLUE, ORANGE, RED = (255, 0, 255), (255, 0, 0), (0, 165, 255), (0, 0, 255)


def pinch_ratio(points: list[tuple[int, int]]) -> float | None:
    """Return the pinch distance divided by the palm size, or None if the palm has no size."""
    palm = math.dist(points[WRIST], points[PINKY_BASE])
    return math.dist(points[THUMB_TIP], points[INDEX_TIP]) / palm if palm else None


def volume_percent(ratio: float) -> float:
    return float(np.interp(ratio, PINCH_RANGE, (0, 100)))


def draw_pinch(image, points: list[tuple[int, int]]) -> None:
    cv2.line(image, points[THUMB_TIP], points[INDEX_TIP], PINK, 3)
    for tip in (THUMB_TIP, INDEX_TIP):
        cv2.circle(image, points[tip], 12, PINK, cv2.FILLED)


def draw_volume(image, percent: float) -> None:
    color = RED if percent > 90 else ORANGE if percent > 75 else BLUE
    top = int(np.interp(percent, (0, 100), (BAR_BOTTOM, BAR_TOP)))
    cv2.rectangle(image, (50, BAR_TOP), (85, BAR_BOTTOM), BLUE, 3)
    cv2.rectangle(image, (50, top), (85, BAR_BOTTOM), color, cv2.FILLED)
    cv2.putText(image, f"{round(percent)} %", (40, 450), cv2.FONT_HERSHEY_PLAIN, 3, BLUE, 3)
