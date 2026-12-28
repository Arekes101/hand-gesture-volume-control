# Hand Gesture Volume Control

Change the Windows volume by pinching your thumb and index finger in front of a webcam. Fingers together is quiet, fingers apart is loud.

## How it works

MediaPipe finds 21 points on your hand in each frame. The app measures the gap between the thumb and index fingertips and divides it by the size of your palm, so moving closer to the camera does not change the volume. Pycaw then sets the system volume.

**Built with:** Python, OpenCV, MediaPipe, Pycaw

## Run it

You need Windows, a webcam and Python 3.12 or earlier.

```bash
git clone https://github.com/Arekes101/hand-gesture-volume-control.git
cd hand-gesture-volume-control
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Press `q` or `Esc` in the video window to quit.

If the range feels wrong for your hand, adjust `PINCH_RANGE` in `gesture.py`.

## Test

```bash
pip install -r requirements-dev.txt
pytest
```

The tests do not need a webcam and do not change your volume.

## License

[MIT](LICENSE)
