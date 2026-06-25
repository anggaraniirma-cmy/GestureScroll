# GestureScroll

GestureScroll is a Python-based hand gesture controller for scrolling web content using a webcam.  
This project uses computer vision to detect hand gestures and automatically scroll pages such as TikTok, YouTube Shorts, or any vertical feed.

## Features

- Right-hand detection only
- Peace gesture (✌) to scroll down
- One-finger gesture (☝) to scroll up
- Automatic browser focus
- Webcam window stays on top
- Lightweight (no hand landmark drawing)

---

## python version that can support open cv
- 3.11
and others

## Requirements

Install Python packages:

```bash
pip install opencv-python mediapipe pyautogui pywin32