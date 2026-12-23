# Rock, Paper, Scissors Recognizer

A Python script that uses MediaPipe to guess a hand gesture from a photo.
It returns **Not sure** when it can't confidently recognize a move.

## Run it

1. Install MediaPipe: `python -m pip install mediapipe`
2. [Download the gesture model](https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task)
   and save it as `gesture_recognizer.task` next to `guess_move.py`.
3. Run it with your own photo:

   ```bash
   python guess_move.py photo.jpg
   ```

## First test

The script correctly identified paper and rock in two test photos.
Scissors and photos without a hand haven't been tested yet.
