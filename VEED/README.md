# VEED

![Version](https://img.shields.io/badge/Version-v0.1-blue)

__VEED__ stands for __VisionEngine Edge Detection__. It is the second part of VisionEngine.

Just like VECD, I wanted to build my own edge detector instead of using the ones already available in OpenCV.

VEED uses a gradient-based approach inspired by the Harris corner detection algorithm and is written using NumPy.

It also uses Depth-First Search (DFS) to remove small groups of connected edge pixels. Numba is used to make DFS faster.

OpenCV is mainly used for reading, resizing and displaying video frames.

For demo click <a href="https://youtu.be/yCr9xQoSE-k">here</a>.

---

## Running VEED

Install the required libraries.

```bash
pip install numpy opencv-python numba
```

Make sure you are inside the `VEED` folder and set the video path in `main.py`.

Run the program.

```bash
python main.py
```

You can see the detected edges, FPS, total frames, processed frames and edge pixel count in the video window.

Press `Q` to close it.

---

## Current State

VEED is still in its early stage and there is a lot of room for improvement.