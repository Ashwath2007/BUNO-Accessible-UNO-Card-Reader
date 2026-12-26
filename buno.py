#!/usr/bin/env python3

import RPi.GPIO as GPIO
import subprocess
import base64
import os
import time
from openai import OpenAI


# ---------------- Configuration ----------------

CAPTURE_BTN_PIN = 11
MOTOR_PIN = 13

MODEL = "gpt-5-nano-2025-08-07"
IMAGE_PATH = "/home/pi/captured_image.jpg"

# API key is loaded from the environment instead of being stored in the code.
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


# ---------------- Hardware Setup ----------------

def setup():
    GPIO.setmode(GPIO.BOARD)
    GPIO.setwarnings(False)

    # Vibration motor
    GPIO.setup(MOTOR_PIN, GPIO.OUT)
    GPIO.output(MOTOR_PIN, GPIO.LOW)

    # Push button: normal = HIGH, pressed = LOW
    GPIO.setup(
        CAPTURE_BTN_PIN,
        GPIO.IN,
        pull_up_down=GPIO.PUD_UP
    )

    print("BUNO is ready. Waiting for button press...")


# ---------------- Haptic Feedback ----------------

def haptic_feedback(duration):
    GPIO.output(MOTOR_PIN, GPIO.HIGH)
    time.sleep(duration)
    GPIO.output(MOTOR_PIN, GPIO.LOW)


# ---------------- Audio Output ----------------

def speak(text):
    """Speak the detected UNO card through the connected audio device."""
    print(f"VOICE: {text}")
    os.system(f'espeak "{text}" 2>/dev/null')


# ---------------- API Response ----------------

def extract_text(response):
    text = getattr(response, "output_text", None)

    if text:
        return text.strip()

    try:
        for item in getattr(response, "output", []):
            for part in getattr(item, "content", []):
                if (
                    getattr(part, "type", None) in ("output_text", "text")
                    and getattr(part, "text", None)
                ):
                    return part.text.strip()
    except Exception:
        pass

    return str(response)


# ---------------- UNO Card Scan ----------------

def run_uno_scan():
    print("\n--- Scan Triggered ---")

    # Let the user know the button press was detected.
    haptic_feedback(0.2)

    try:
        # Capture an image from the USB camera.
        subprocess.run(
            [
                "fswebcam",
                "-r",
                "640x480",
                "-S",
                "2",
                "--no-banner",
                IMAGE_PATH,
            ],
            check=True,
        )

        # Convert the image to Base64.
        with open(IMAGE_PATH, "rb") as image_file:
            encoded_image = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        data_url = f"data:image/jpeg;base64,{encoded_image}"

        # Ask the vision model to identify the UNO card.
        prompt = (
            "Identify the UNO card color and number. "
            "Reply with just the color and number, e.g., 'Red 8'."
        )

        response = client.responses.create(
            model=MODEL,
            reasoning={"effort": "low"},
            input=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": prompt,
                        },
                        {
                            "type": "input_image",
                            "image_url": data_url,
                        },
                    ],
                }
            ],
        )

        result = extract_text(response)

        print(f"RESULT: {result}")

        # Announce the detected card.
        speak(result)

        # Two short vibrations indicate a successful scan.
        for _ in range(2):
            haptic_feedback(0.1)
            time.sleep(0.1)

    except Exception as error:
        print(f"Error: {error}")
        speak("Error scanning card")


# ---------------- Main Loop ----------------

def main():
    setup()

    while True:
        if GPIO.input(CAPTURE_BTN_PIN) == GPIO.LOW:
            run_uno_scan()

            # Wait until the button is released.
            while GPIO.input(CAPTURE_BTN_PIN) == GPIO.LOW:
                time.sleep(0.1)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        GPIO.cleanup()
