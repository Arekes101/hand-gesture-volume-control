"""Set the Windows system volume by pinching thumb and index finger in front of a webcam."""

import math
import time

import cv2
import numpy as np
from pycaw.pycaw import AudioUtilities

from hand_tracking import HandDetector

WRIST, THUMB_TIP, INDEX_TIP, PINKY_BASE = 0, 4, 8, 17
# Pinch distance as a share of palm size, so distance from the camera does not matter.
PINCH_RANGE = (0.2, 1.5)
BAR_TOP, BAR_BOTTOM = 150, 400
PINK, BLUE, ORANGE, RED = (255, 0, 255), (255, 0, 0), (0, 165, 255), (0, 0, 255)


def pinch_ratio(points: list[tuple[int, int]]) -> float:
    palm = math.dist(points[WRIST], points[PINKY_BASE])
    return math.dist(points[THUMB_TIP], points[INDEX_TIP]) / palm if palm else 0.0


def draw_volume(image, percent: float) -> None:
    color = RED if percent > 90 else ORANGE if percent > 75 else BLUE
    top = int(np.interp(percent, (0, 100), (BAR_BOTTOM, BAR_TOP)))
    cv2.rectangle(image, (50, BAR_TOP), (85, BAR_BOTTOM), BLUE, 3)
    cv2.rectangle(image, (50, top), (85, BAR_BOTTOM), color, cv2.FILLED)
    cv2.putText(image, f"{int(percent)} %", (40, 450), cv2.FONT_HERSHEY_PLAIN, 3, BLUE, 3)


def main() -> None:
    volume = AudioUtilities.GetSpeakers().EndpointVolume
    lowest, highest, _ = volume.GetVolumeRange()
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise SystemExit("No webcam found.")

    detector = HandDetector()
    percent = 0.0
    previous = time.perf_counter()
    try:
        while True:
            ok, image = camera.read()
            if not ok:
                break
            if points := detector.find_landmarks(image):
                ratio = pinch_ratio(points)
                percent = float(np.interp(ratio, PINCH_RANGE, (0, 100)))
                volume.SetMasterVolumeLevel(float(np.interp(ratio, PINCH_RANGE, (lowest, highest))), None)
                cv2.line(image, points[THUMB_TIP], points[INDEX_TIP], PINK, 3)
                for tip in (THUMB_TIP, INDEX_TIP):
                    cv2.circle(image, points[tip], 12, PINK, cv2.FILLED)
            draw_volume(image, percent)

            now = time.perf_counter()
            cv2.putText(image, f"FPS: {int(1 / max(now - previous, 1e-6))}", (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, PINK, 3)
            previous = now
            cv2.imshow("Hand Gesture Volume Control", image)
            if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
