import sys
from pathlib import Path

import mediapipe as mp

moves = {
    "Open_Palm": "Paper",
    "Closed_Fist": "Rock",
    "Victory": "Scissors",
}

if len(sys.argv) < 2:
    raise SystemExit("Usage: python guess_move.py photo.jpg [more_photos.jpg ...]")

model_path = Path(__file__).with_name("gesture_recognizer.task")
options = mp.tasks.vision.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=model_path.read_bytes()),
    num_hands=1,
)

with mp.tasks.vision.GestureRecognizer.create_from_options(options) as recognizer:
    for filename in sys.argv[1:]:
        image = mp.Image.create_from_file(filename)
        result = recognizer.recognize(image)

        top = result.gestures[0][0] if result.gestures and result.gestures[0] else None
        if top is not None and top.score >= 0.6 and top.category_name in moves:
            print(f"{filename}: {moves[top.category_name]} ({top.score:.0%} score)")
        else:
            print(f"{filename}: Not sure")
