"""Full 21-landmark hand-shape recognition for It's Giving.

Consumes MediaPipe hand landmarks in normalized image coordinates. This module is
independent of camera/UI code so its geometry can be unit tested.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, Sequence

Point = Sequence[float]

@dataclass(frozen=True)
class HandShape:
    handedness: str
    fingers: tuple[bool, bool, bool, bool]
    thumb_extended: bool
    pinch: bool
    gesture: str | None
    confidence: float


def _distance(a: Point, b: Point) -> float:
    return sum((float(a[i]) - float(b[i])) ** 2 for i in range(2)) ** 0.5


def classify_hand(points: Iterable[Point], handedness: str = "Unknown") -> HandShape | None:
    """Classify a 21-point MediaPipe hand skeleton (x,y[,z]) in image coords."""
    p = list(points)
    if len(p) != 21:
        return None
    wrist = p[0]
    finger_pairs = ((8, 6), (12, 10), (16, 14), (20, 18))
    extended = tuple(_distance(wrist, p[tip]) > _distance(wrist, p[pip]) * 1.12
                     for tip, pip in finger_pairs)
    palm_scale = max(_distance(p[0], p[5]), 1e-5)
    thumb_extended = _distance(p[4], p[5]) / palm_scale > 1.25
    pinch_ratio = _distance(p[4], p[8]) / palm_scale
    pinch = pinch_ratio < 0.38
    i, m, r, pinky = extended
    count = sum(extended) + int(thumb_extended)
    name = None
    if pinch:
        name = "pinch"
    elif thumb_extended and not any(extended) and p[4][1] < p[0][1]:
        name = "thumbs_up"
    elif i and m and not r and not pinky and not thumb_extended:
        name = "peace"
    elif i and not m and not r and not pinky and not thumb_extended:
        name = "point"
    elif i and m and r and pinky and thumb_extended:
        name = "open_palm"
    elif not any(extended) and not thumb_extended:
        name = "fist"
    elif i and pinky and not m and not r:
        name = "rock"
    elif thumb_extended and pinky and not i and not m and not r:
        name = "call_me"
    elif count == 3 and i and m:
        name = "three"
    elif count == 4 and not thumb_extended:
        name = "four"
    margin = abs(pinch_ratio - 0.38) if pinch else min(
        [abs(_distance(wrist, p[t]) / max(_distance(wrist, p[j]), 1e-5) - 1.12)
         for t, j in finger_pairs] + [abs(_distance(p[4], p[5]) / palm_scale - 1.25)])
    confidence = max(0.0, min(1.0, 0.55 + margin))
    return HandShape(str(handedness), extended, thumb_extended, pinch, name, confidence)


def classify_hands(hand_landmarks, handedness_results=None) -> list[HandShape]:
    """Classify detections while retaining MediaPipe handedness labels when present."""
    labels = []
    for item in (handedness_results or []):
        try:
            labels.append(item[0].category_name)
        except (IndexError, AttributeError, TypeError):
            labels.append("Unknown")
    return [shape for idx, landmarks in enumerate(hand_landmarks or [])
            if (shape := classify_hand([(lm.x, lm.y, lm.z) for lm in landmarks],
                                       labels[idx] if idx < len(labels) else "Unknown"))]
