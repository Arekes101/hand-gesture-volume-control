"""Thin wrapper around MediaPipe Hands."""

import cv2
import mediapipe as mp


class HandDetector:
    def __init__(self, max_hands: int = 1, detection_confidence: float = 0.7, tracking_confidence: float = 0.5):
        self._solution = mp.solutions.hands
        self._draw = mp.solutions.drawing_utils
        self._hands = self._solution.Hands(
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )

    def find_landmarks(self, image, draw: bool = True) -> list[tuple[int, int]]:
        """Return the pixel position of the first hand's 21 landmarks, or an empty list."""
        found = self._hands.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB)).multi_hand_landmarks
        if not found:
            return []
        hand = found[0]
        if draw:
            self._draw.draw_landmarks(image, hand, self._solution.HAND_CONNECTIONS)
        height, width = image.shape[:2]
        return [(int(point.x * width), int(point.y * height)) for point in hand.landmark]
