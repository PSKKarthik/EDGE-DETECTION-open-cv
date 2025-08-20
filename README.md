
-----

# Real-time Edge Detection with OpenCV

A Python script that uses OpenCV to perform live edge detection on a webcam feed using the Canny algorithm.

-----

## Requirements

  * Python 3.x
  * OpenCV

-----

## Installation

Install the necessary Python package using pip:

```bash
pip install opencv-python
```

-----

## Usage

Run the script from your terminal:

```bash
python edge_detector.py
```

Two windows will appear: one with the original webcam feed and one with the edge-detected feed.

-----

## How It Works

The script processes each video frame through the following steps:

1.  **Grayscale Conversion**: Removes color, as edge detection works on intensity.
2.  **Gaussian Blur**: Smooths the image to reduce noise and prevent false edge detection.
3.  **Canny Algorithm**: Applies the Canny edge detector to find and draw the sharpest edges.

-----

## Controls

  * Press the **'q'** key with one of the video windows active to quit the application.
