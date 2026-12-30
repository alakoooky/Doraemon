from pathlib import Path
import time
import turtle as t

import pygame as py


PROJECT_DIR = Path(__file__).resolve().parent
AUDIO_FILE = PROJECT_DIR / "Doraemon.mp3"


def play():
    """Start the project's audio track."""
    if not AUDIO_FILE.is_file():
        raise FileNotFoundError(
            f"Audio file not found: {AUDIO_FILE}. "
            "Keep Doraemon.mp3 beside Doraemon.py."
        )

    py.mixer.music.load(str(AUDIO_FILE))
    py.mixer.music.play(loops=0)


def coord(x, y):
    """Move the turtle to a coordinate without drawing."""
    t.penup()
    t.goto(x, y)
    t.pendown()


def ellipse(rad):
    """Draw an ellipse-like shape using two pairs of arcs."""
    for _ in range(2):
        t.circle(rad, 90)
        t.circle(rad // 2, 90)


def dora():
    """Draw the Doraemon illustration."""
    play()
    t.getscreen()
    t.pensize(4)
    t.hideturtle()
    time.sleep(1)
    t.speed(1)

    # Left eye
    coord(-11, 200)
    t.seth(45)
    ellipse(30)

    # Right eye
    coord(30, 200)
    ellipse(30)

    # Eye dots
    coord(-15, 210)
    t.dot()
    coord(15, 210)
    t.dot()

    # Nose
    coord(8, 180)
    t.circle(12)
    coord(0, 176)
    t.goto(0, 133)

    t.speed(10)

    # Inner face
    coord(90, 20)
    t.circle(120, 119)
    t.penup()
    t.circle(120, 40)
    t.pendown()
    t.circle(120, 210)

    # Outer face
    coord(122, 44)
    t.circle(150)

    t.speed(1)

    # Left hand
    coord(-80, 0)
    t.circle(-400, -35)
    t.circle(-25)

    # Right hand
    t.speed(6)
    coord(80, 0)
    t.seth(130)
    t.circle(400, -35)
    t.circle(25)

    # Bell
    coord(25, -40)
    t.circle(25)
    coord(-25, -40)
    t.goto(25, -40)

    # Belt
    coord(25, -40)
    t.seth(20)
    t.circle(120, 35)
    coord(-25, -40)
    t.seth(-20)
    t.circle(120, -35)

    # Tummy
    t.speed(3)
    coord(-80, 0)
    t.seth(60)
    t.circle(-290, -60)
    coord(80, 0)
    t.seth(123)
    t.circle(290, -60)

    # Feet
    coord(-7, -300)
    t.seth(135)
    ellipse(60)
    coord(98, -300)
    ellipse(60)

    # Pocket
    t.speed(1)
    t.seth(50)
    coord(-80, 0)
    t.circle(-100, -260)
    t.seth(-90)
    coord(-60, -75)
    t.circle(60, 180)
    t.goto(-60, -75)

    # Smile
    coord(-80, 120)
    t.circle(-80, -180)
    t.goto(-80, 120)

    # Moustache
    coord(-20, 170)
    t.goto(-160, 190)
    coord(-20, 150)
    t.goto(-160, 150)
    coord(-20, 130)
    t.goto(-160, 110)

    coord(20, 170)
    t.goto(160, 190)
    coord(20, 150)
    t.goto(160, 150)
    coord(20, 130)
    t.goto(160, 110)

    t.exitonclick()


def main():
    """Initialise audio and start the drawing."""
    py.mixer.init()
    try:
        dora()
    finally:
        py.mixer.music.stop()
        py.mixer.quit()


if __name__ == "__main__":
    main()
