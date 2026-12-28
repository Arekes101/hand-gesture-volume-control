"""Set the Windows system volume by pinching thumb and index finger in front of a webcam."""

import time

import cv2
from pycaw.pycaw import AudioUtilities

from gesture import PINK, draw_pinch, draw_volume, pinch_ratio, volume_percent
from hand_tracking import HandDetector

WINDOW = "Hand Gesture Volume Control"


def main() -> None:
    volume = AudioUtilities.GetSpeakers().EndpointVolume
    percent = volume.GetMasterVolumeLevelScalar() * 100
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise SystemExit("No webcam found.")

    detector = HandDetector()
    previous = time.perf_counter()
    try:
        while True:
            ok, image = camera.read()
            if not ok:
                break
            if points := detector.find_landmarks(image):
                ratio = pinch_ratio(points)
                if ratio is not None:
                    percent = volume_percent(ratio)
                    # The scalar is the percentage that Windows shows. The decibel scale is not linear.
                    volume.SetMasterVolumeLevelScalar(percent / 100, None)
                draw_pinch(image, points)
            draw_volume(image, percent)

            now = time.perf_counter()
            fps = int(1 / max(now - previous, 1e-6))
            cv2.putText(image, f"FPS: {fps}", (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, PINK, 3)
            previous = now
            cv2.imshow(WINDOW, image)
            if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
                break
            # The close button hides the window, and imshow would open it again.
            if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
