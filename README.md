# VisionEngine

![Version](https://img.shields.io/badge/Version-v0.1-blue)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

VisionEngine is a spatial perception engine that I'm building from scratch using Python.

The idea behind this project is to understand how computers can make sense of their surroundings using camera input. I want to build the core algorithms myself instead of relying on pretrained models or built-in computer vision functions.

The project is currently in its early stages.

---

## VECD

![Version](https://img.shields.io/badge/Version-v0.1-blue)

__VECD__ stands for __VisionEngine Corner Detection__. It is the first part of VisionEngine.

It is based on the Harris corner detection algorithm and is written using NumPy.

VECD also uses grid-based spatial suppression to avoid detecting too many corners close to each other.

For demo click <a href="https://youtu.be/Nh6ICg9EtRY">here</a>.

[Read more about VECD](VECD/README.md)

---

## VEED

![Version](https://img.shields.io/badge/Version-v0.1-blue)

__VEED__ stands for __VisionEngine Edge Detection__. It is the second part of VisionEngine.

It uses a gradient-based approach inspired by the Harris corner detection algorithm and is written using NumPy.

VEED also uses Depth-First Search (DFS) to remove small groups of connected edge pixels. Numba is used to make DFS faster.

For demo click <a href="https://youtu.be/yCr9xQoSE-k">here</a>.

[Read more about VEED](VEED/README.md)

---

## How To Run

Clone the repository.

```bash
git clone https://github.com/aaravshrivastava4129/VisionEngine.git
cd VisionEngine
```

Install the required libraries.

```bash
pip install numpy opencv-python numba
```

To run VECD:

```bash
cd VECD
python VECD/main.py
```

To run VEED from the main project folder:

```bash
python VEED/main.py
```

Make sure the video path in `main.py` points to your video file.

Press `Q` to close the video window.

---

## Future Plans

- Feature tracking across frames
- Motion estimation
- Depth estimation
- Spatial mapping
- Improving existing algorithms

---

## Current State

VisionEngine is still under development. Currently, corner detection and edge detection have been implemented.

I'm building this project to learn more about computer vision, mathematics and spatial perception.

---

## License

This project is licensed under the MIT License.