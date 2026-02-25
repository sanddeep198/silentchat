# SilentChat — Hand Gesture Communication System

> Assistive communication tool for deaf and mute individuals using 
> real-time hand gesture recognition, personalized gesture training, 
> and text-to-speech output. Fully offline — no internet required.

---

## Features

- Real-time hand gesture recognition (9 built-in gestures)
- Personalized account with custom gesture training
- Text-to-speech output for recognized gestures
- 2-way communication (speech-to-text for caregivers/doctors)
- Picture communication mode (tap pictures to speak)
- Emergency alert system with alarm
- Fully offline — all processing on your device
- Multi-user support with isolated profiles

---

## System Requirements

- **OS:** Windows 10 or Windows 11 (64-bit)
- **Python:** 3.10 or 3.12
- **Webcam:** Required for gesture recognition
- **Microphone:** Required for speech-to-text (Listen tab)
- **RAM:** Minimum 4GB recommended
- **Storage:** ~2GB for dependencies

---

## Installation — Step by Step

### 1. Install Python
Download Python 3.12 from https://www.python.org/downloads/
During installation — check "Add Python to PATH"

### 2. Clone This Repository
Open Command Prompt and run:
```
git clone https://github.com/YOUR_USERNAME/silentchat.git
cd silentchat
```

### 3. Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate
```
You should see `(venv)` appear in your terminal.

### 4. Install Dependencies
```
pip install -r requirements.txt
```
This will take 5-10 minutes — it installs MediaPipe, PyTorch, Whisper etc.

### 5. Run the Application
```
python main.py
```

---

## First Time Use

**Guest Mode** — No account needed. Click START AS GUEST and show any 
of the 9 built-in hand gestures to the camera.

**Create Account** — Click CREATE NEW ACCOUNT to set up your personal 
profile with custom gesture training.

**Built-in Gestures:**

| Gesture | Message |
|---------|---------|
| HELP | I need help |
| YES | Yes |
| NO | No |
| PAIN | I am in pain |
| THANK YOU | Thank you |
| WATER | I need water |
| FOOD | I need food |
| MEDICINE | I need medicine |
| TOILET | I need to use the bathroom |

---

## Project Structure
```
silentchat/
├── main.py                        # Application entry point
├── requirements.txt               # Python dependencies
├── ui/                            # All screen/interface files
│   ├── theme.py                   # Centralized color/font constants
│   ├── base_screen.py             # Base screen class
│   ├── welcome_screen.py
│   ├── how_to_use_screen.py
│   ├── guest_communication.py
│   ├── user_communication.py
│   ├── picture_gallery.py
│   ├── account_selection.py
│   ├── account_creation_step1-4.py
│   ├── user_dashboard.py
│   ├── custom_gesture_step1-4.py
│   ├── emergency_screen.py
│   └── text_to_speech_screen.py
├── utils/                         # Core logic
│   ├── camera.py                  # Camera handler
│   ├── hand_detector.py           # MediaPipe hand detection
│   ├── audio.py                   # Text-to-speech and audio
│   ├── user_manager.py            # User profiles and data
│   ├── hand_adaptive_model_builder.py  # ML model training
│   ├── hand_normalizer.py         # Hand landmark normalization
│   ├── picture_manager.py         # Gesture picture loading
│   └── gesture_picture_generator.py   # Auto picture generation
├── models/
│   └── gesture_models/
│       └── basic_model.pkl        # Pre-trained gesture model
└── data/
    ├── gesture_samples/           # Training data (9 gestures)
    ├── images/
    │   ├── basic_gestures/        # Gesture card images
    │   └── hand_signs/            # How-to-use manual images
    └── sounds/                    # Emergency alarm audio
```

---

## Troubleshooting

**Camera not detected:**
Check webcam is connected and not used by another app.
Try changing camera index in `utils/camera.py` from `0` to `1`.

**PyAudio installation fails:**
Download the correct .whl file from:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
Then: `pip install PyAudio‑0.2.11‑cp312‑cp312‑win_amd64.whl`

**Whisper model download on first run:**
The speech-to-text model (~140MB) downloads automatically 
on first use of the Listen tab. Requires internet once only.

**Gestures not recognized accurately:**
Ensure good lighting. Keep hand 30-80cm from camera.
Use a plain background. Create an account and calibrate 
your hand for better accuracy.

---

## Academic Publication

This project is developed for academic research in assistive 
communication technology for individuals with speech and hearing 
impairments.

---

## License

MIT License — Free to use, modify, and distribute with attribution.
```

---

### File 4 — `LICENSE`

Create this file in your project root:
```
MIT License

Copyright (c) 2024 [Your Full Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.