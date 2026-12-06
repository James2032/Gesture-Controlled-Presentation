
# Gesture-Controlled Presentation System

## Project Overview

This project was developed for CSCI 4250: HumanComputer Interaction at the University of Nebraska Omaha.

The goal of this project is to allow users to control Powerpoint presentations using hand gestures instead of a keyboard or mouse. The application uses a webcam to recognize hand gestures in real time and translates them into keyboard commands to navigate presentation slides.

## Technologies Used

- Python 3.12.5
- OpenCV
- MediaPipe
- PyAutoGUI
- Microsoft Powerpoint
- Built-in webcam

## Milestone 1 - Initial Prototype and Exploration

- Created a low-fidelity paper prototype.
- Explored hand-tracking technology using MediaPipe and OpenCV.
- Completed a hand-tracking tutorial.
- Successfully accessed the webcam and detected hand landmarks.
- Created the initial GitHub repository.

## Milestone 2 – Refined Prototype

- Created a refined digital prototype using Powerpoint.
- Demonstrated the intended user interaction and application interface.
- Changed the original design from left and right hand swipes to specific finger gestures for more consistent recognition.
- Established two fingers for the next slide and one finger for the previous slide.

## Milestone 3 – Initial Implementation

- Implemented real time hand tracking and gesture recognition.
- Added a three second cooldown between accepted commands.
- Implemented a gesture reset feature to prevent repeated commands.
- Added visual feedback showing:
  - Currently detected gesture
  - Cooldown timer
  - System readiness
  - Last accepted command
- Created a usability test plan.

## Milestone 4 – Final Implementation

- Integrated PyAutoGUI to translate recognized gestures into keyboard commands.
- Successfully connected the application to Microsoft Powerpoint.
- Implemented actual slide navigation using hand gestures.
- Conducted usability testing with a participant.
- Identified usability limitations and potential improvements.
- Recorded a demonstration of the working application.

## Installation

Make sure Python is installed on your computer.

Clone the repository:

```bash
git clone https://github.com/James2032/Gesture-Controlled-Presentation.git
cd Gesture-Controlled-Presentation
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required libraries:

```bash
pip install opencv-python mediapipe pyautogui
```

Download the MediaPipe Hand Landmarker model 
(hand_landmarker.task) and place it in the main project directory.

Model download:
https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task

## Running the Application

Run the following command:

```bash
python gesture_control.py
```

Open a Powerpoint presentation and enter slideshow mode. 
Make sure Powerpoint is the active window so it can receive 
keyboard commands from the application.

## Gesture Controls

| Gesture | Action |
| Two fingers (index and middle) | Next slide |
| One finger (index) | Previous slide |
| Lower fingers | Reset gesture |
| Wait three seconds | Allow another command |

To stop the application select the webcam window and press Q.

## Usability Testing

Usability testing was conducted with one participant to evaluate 
the application's ease of use, gesture recognition, and overall 
interaction.

The participant found the application easy to use, remembered 
the gestures without difficulty, and expressed interest in 
using it for an actual presentation.

However two usability issues were identified:

- The three-second cooldown was considered too long.
- Visual feedback was not visible when Powerpoint was in 
  slideshow mode.

## Known Limitations

- Powerpoint must be the active window to receive keyboard commands.
- The application's visual feedback is not visible during 
  full-screen slideshow mode.
- The three-second cooldown can slow down slide navigation.
- Gesture recognition may be affected by lighting and hand positioning.

## Future Improvements

- Reduce the cooldown from three seconds to one second.
- Display system feedback during slideshow mode.
- Improve gesture recognition under different lighting conditions.
- Allow users to customize gestures and cooldown duration.

## Tutorial Reference

Python project: AI hand tracking using Python (MediaPipe) by Arun.

## Author

Jamshed Ismoilov

University of Nebraska Omaha

CSCI 4250 – Human-Computer Interaction


