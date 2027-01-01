# It's Giving + Virtual Hand Clone integration

## Product decision
It's Giving remains the primary Windows/OBS application. Virtual Hand Clone is treated as a source of hand-tracking capabilities, not a second runtime or UI. The integration uses MediaPipe Tasks already present in It's Giving and keeps face, pose, overlay, custom gesture, tray, and virtual-camera paths intact.

## What the source audit found
- The current It's Giving v2 already creates a MediaPipe HandLandmarker with `num_hands=2`.
- The existing `Hand` wrapper reduces the skeleton to palm/thumb/index/middle and a coarse open-hand flag.
- Virtual Hand Clone's Python reference tracks two hands, preserves all 21 landmarks and handedness, and emits normalized coordinates. Its UDP/Godot transport is unnecessary for the merged desktop app.
- The merged design therefore reuses the existing in-process detector and imports the useful full-landmark/handedness semantics; it does not add a second camera capture or UDP server.

## First vertical slice
`workstreams/computer-vision/itsgiving/hand_gestures.py` provides a pure 21-landmark shape classifier. It recognizes distinct static shapes (peace, point, open palm, fist, rock, call-me, pinch, thumbs-up, three and four where geometry is clear). Ambiguous geometry returns no label. Hand labels retain MediaPipe handedness.

The app adapter maps recognized shapes onto existing It's Giving reaction assets through `hand_gesture_reactions` in config. Defaults are conservative aliases, not new image assets. Users can remap each recognized shape to any existing built-in reaction key. Existing custom-gesture recording remains available for compound/dynamic gestures and user-specific calibration.

## Runtime contract
- One camera owner; one MediaPipe hand detector; maximum two hands.
- VIDEO timestamps remain strictly increasing via the existing Clock.
- Hand geometry runs only when gesture detection is enabled.
- The existing output frame dimensions, OBS virtual camera, delay, tray, and preview paths are unchanged.
- No network socket, UDP listener, Godot runtime, or second webcam is started.
- Full landmark arrays are used transiently; no camera frames or biometric templates are uploaded.

## Verification
Offline checks:
```powershell
python -m unittest discover -s tests -v
python -m py_compile its_giving_v2.py hand_gestures.py
```
The pure classifier tests cover peace, point, open palm, and malformed landmark counts. These tests do not establish real-camera accuracy. Before claiming accuracy, capture a consented, representative validation set across users, handedness, lighting, distance, occlusion, and backgrounds; report per-class precision/recall, confusion matrix, false-trigger rate, and p50/p95 inference latency.

## Known limitations / next work
1. Static shape rules are a starter recognizer, not a trained gesture model; thumb/finger extension heuristics can fail under rotation and occlusion.
2. Add landmark temporal smoothing and debounce, then dynamic gestures (swipe, wave, circle) as a separately tested state machine.
3. Add UI controls for enabling/disabling individual hand shapes and editing reaction mappings.
4. Add test fixtures from consented, labeled captures; do not claim a 1–5% error rate until measured.
5. Run the complete Windows Python 3.12 dependency, webcam, OBS Virtual Camera, minimize-to-tray, and streaming tests on target hardware.

## Source provenance
The companion Virtual Hand Clone Python implementation was supplied as `virtual-hand-clone.zip` in the Computer vision project. Its Python hand tracker uses MediaPipe Tasks VIDEO mode, two hands, and 21 normalized landmarks per hand. The Godot clone and UDP demo are not included in the primary app runtime.
