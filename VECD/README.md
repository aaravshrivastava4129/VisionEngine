# VECD

![Version](https://img.shields.io/badge/Version-v0.1-blue)

__VECD__ stands for __VisionEngine Corner Detection__. It is the first part of VisionEngine.

I wanted to build my own corner detector instead of using the one already available in OpenCV. VECD is based on the Harris corner detection algorithm and is written using NumPy.

It also uses grid-based spatial suppression so that too many corners are not detected in the same area.

OpenCV is mainly used for reading, resizing and displaying video frames.

For demo click <a href="https://youtu.be/Nh6ICg9EtRY">here</a>.

---

## Running VECD

Install the required libraries.

```bash
pip install numpy opencv-python
```

Make sure you are inside the `VECD` folder and set the video path in `main.py`.

Run the program.

```bash
python main.py
```

You can see the detected corners, FPS, total frames and processed frames in the video window.

Press `Q` to close it.

---

## Current State

VECD is still in its early stage and there is a lot of room for improvement.