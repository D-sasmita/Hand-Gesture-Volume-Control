<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366F1,100:06B6D4&height=180&section=header&text=Hand%20Gesture%20Volume%20Control&fontSize=40&fontColor=ffffff&fontAlignY=38&desc=Control%20your%20Mac%27s%20volume%20with%20nothing%20but%20your%20hand&descSize=16&descAlignY=60" alt="Hand Gesture Volume Control" />
# 🖐️ Hand Gesture Volume Control
 
### *Pinch to lower. Spread to raise.*
 
Control your **macOS system volume** in real time using hand gestures and computer vision.
<p align="left"> <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" /> <img src="https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=google&logoColor=white" alt="MediaPipe" /> <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" /> <img src="https://img.shields.io/badge/macOS-000000?style=for-the-badge&logo=apple&logoColor=white" alt="macOS" /> <img src="https://img.shields.io/badge/AppleScript-999999?style=for-the-badge&logo=apple&logoColor=white" alt="AppleScript" /> </p>

## Features

- **Real-Time Hand Tracking:** Detects and tracks hand landmarks using MediaPipe.
- **Fingertip Detection:** Tracks the thumb tip and index fingertip.
- **Distance Calculation:** Calculates the distance between fingertips using Euclidean distance.
- **Dynamic Volume Adjustment:** Maps fingertip distance to a volume range of 0–100%.
- **System-Level Integration:** Updates macOS output volume using AppleScript.
- **Visual Feedback:** Displays hand landmarks, fingertip distance, current volume percentage, and a volume progress bar.
- **Optimized Updates:** Uses threshold-based and time-based conditions to reduce unnecessary system volume updates.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection |
| NumPy | Distance-to-volume mapping |
| Math | Euclidean distance calculation |
| AppleScript | macOS system volume control |
| Subprocess | Executes system-level commands |

## System Architecture

1. **Video Acquisition:** OpenCV captures frames from the webcam.
2. **Image Processing:** Frames are converted from BGR to RGB.
3. **Hand Detection:** MediaPipe identifies 21 hand landmarks.
4. **Fingertip Tracking:** The application extracts landmark 4 (thumb tip) and landmark 8 (index fingertip).
5. **Distance Calculation:** Euclidean distance is calculated between the two fingertips.
6. **Volume Mapping:** NumPy interpolation maps the distance to a volume percentage between 0 and 100.
7. **System Integration:** AppleScript updates the macOS output volume.
8. **Visual Feedback:** The application displays the detected hand, distance, and current volume level.

## How Volume Mapping Works

The application uses the distance between the thumb and index fingertip to determine the output volume.

- Minimum distance: 30 pixels
- Maximum distance: 200 pixels
- Volume range: 0–100%

The distance is mapped using NumPy's `interp()` function.

| Fingertip Distance | System Volume |
|---:|---:|
| 30 px | 0% |
| 72.5 px | 25% |
| 115 px | 50% |
| 157.5 px | 75% |
| 200 px | 100% |

## Project Structure

```text
Hand-Gesture-Volume-Control/
│
├── main.py
├── test.py
├── requirements.txt
├── .gitignore
└── README.md
