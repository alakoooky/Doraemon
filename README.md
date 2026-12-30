# Doraemon Drawing with Python Turtle

A small Python graphics project that draws a line-art illustration of Doraemon using the built-in `turtle` graphics module. The drawing is accompanied by an audio track played through Pygame.

## Preview

Run the script locally to see the drawing animation. The Turtle window stays open until you click it.

## Features

- Draws Doraemon using Turtle movement, arcs, circles, and lines.
- Plays an audio file while the illustration is being drawn.
- Uses different drawing speeds for the individual parts of the illustration.

## Tech stack

- **Python** — application logic
- **Turtle** — graphics and drawing
- **Pygame** — audio playback

## Project structure

```text
Doraemon/
├── Doraemon.py       # Main drawing script
├── Doraemon.mp3      # Audio asset used by the script
├── requirements.txt  # Third-party Python dependencies
├── .gitignore
└── README.md
```

The project is intentionally kept small: the script and its audio file remain together so the audio path works when the program is launched from the project directory.

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/alakoooky/Doraemon.git
cd Doraemon
```

### 2. Create and activate a virtual environment (recommended)

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Python's Turtle module is part of the standard library. It also requires a working Tk installation.

### 4. Run the program

```bash
python Doraemon.py
```

Make sure `Doraemon.mp3` is present in the same directory as `Doraemon.py`.

## Notes

- This is a small learning/demo project, not a production application.
- Audio playback depends on the local system's audio support and Pygame.
- The included audio file may be subject to copyright. Check that you have the right to redistribute it before sharing or reusing it publicly.

## Possible improvements

- Add colour and fill to the illustration.
- Separate drawing components into small functions.
- Add a graceful audio stop and window-close flow.
