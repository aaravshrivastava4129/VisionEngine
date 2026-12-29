# VisionEngine

![Version](https://img.shields.io/badge/Version-v0.1-blue)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

VisionEngine is a spatial perception engine that I'm building from scratch using Python.

The idea behind this project is to understand how computers can make sense of their surroundings using camera input. I want to build the core algorithms myself instead of relying on pretrained models or existing computer vision algorithms.

The project is currently in its early stages.

---

## VECD

![Version](https://img.shields.io/badge/Version-v0.1-blue)

VECD stands for VisionEngine Corner Detection. It is the first part of VisionEngine.

It is based on the Harris corner detection algorithm and is implemented using NumPy. OpenCV is only used for reading, resizing and displaying video frames.

VECD also uses grid-based spatial suppression to avoid detecting too many corners close to each other.

For demo click <a href="https://youtu.be/Nh6ICg9EtRY">here</a>.

---

## How to run

Clone the repository.

```bash
git clone https://github.com/aaravshrivastava4129/VisionEngine.git
cd VisionEngine/VECD
```

Install the required libraries.

```bash
pip install numpy opencv-python
```

Run the program.

```bash
python main.py
```

You can change the video path and corner detection settings in `main.py`.

Press `Q` to close the video window.

---

## Future plans

- Improve corner detection speed
- Feature tracking across frames
- Motion estimation
- Depth estimation
- Spatial mapping

---

## Current state

VisionEngine is still under development. Currently, only the corner detection part has been implemented.

I'm building this project to learn more about computer vision, mathematics and spatial perception.