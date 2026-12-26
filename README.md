# BUNO — Accessible UNO Card Reader

<p align="center">
  <img src="images/buno-prototype.jpg" alt="BUNO accessible UNO card reader prototype" width="600">
</p>

BUNO is an assistive UNO card reader that my team and I built to make UNO more accessible for blind and visually impaired players.

The idea was simple: a player should be able to use a normal UNO deck without needing someone else to tell them what card they are holding. With BUNO, the user places a card in the reader and presses a button. A camera takes a picture of the card, the system identifies it, and the result is spoken through an earphone. The device also vibrates to let the user know that the scan was completed.

## Why We Built It

UNO is a very visual game. If someone cannot see the color or number on a card, playing independently becomes difficult.

We wanted to build something that would let blind and sighted players play together using regular UNO cards. Instead of modifying every card or requiring another person to help, we designed a device that identifies the card for the player.

## How It Works

1. Place an UNO card inside the card holder.
2. Press the button.
3. The camera takes a picture of the card.
4. The Raspberry Pi sends the image for AI-based recognition.
5. The system identifies the card's color and number.
6. The result is spoken through the connected earphone.
7. The vibration motor gives physical feedback that the scan was successful.
8. The system waits for the next card.

## Hardware

- Raspberry Pi
- USB camera
- Push button
- Vibration motor
- Earphones
- GPIO connections
- Custom 3D-printed card holder and enclosure

### Prototype & Hardware

<p align="center">
  <img src="images/buno-internals.jpg" alt="BUNO internal electronics and Raspberry Pi hardware" width="500">
</p>

The prototype combines the Raspberry Pi, camera, button, vibration motor, and audio output inside a custom enclosure.

### Circuit Design

<p align="center">
  <img src="images/circuit-design.png" alt="BUNO circuit design" width="600">
</p>

## Software

- Python
- OpenAI API
- RPi.GPIO
- fswebcam
- espeak
- Base64 image encoding

## System Flow

`Button Press → Capture Card → Identify Card → Audio Output → Vibration Feedback`

The Raspberry Pi handles the whole process, from detecting the button press and taking the picture to announcing the card and controlling the vibration motor.

### State Diagram

<p align="center">
  <img src="images/state-diagram.jpg" alt="BUNO system state diagram" width="500">
</p>

### 3D-Printed Enclosure

<p align="center">
  <img src="images/enclosure-design.png" alt="BUNO 3D-printed enclosure design" width="600">
</p>

We designed a custom enclosure to hold the hardware and help keep the UNO card in the correct position for the camera.

## Testing

We tested BUNO with different UNO colors, numbers, action cards, and lighting conditions.

Our testing showed:

- **92% overall card recognition accuracy**
- **~1.2 second average response time**
- **95% accuracy for number cards in good lighting**
- **98% color detection accuracy**
- **89% accuracy for action cards**

One of the biggest challenges we noticed was lighting. Recognition became less reliable in darker conditions, which is something we would improve in a future version.

## Accessibility

We wanted BUNO to be simple to use. The user only needs to position a card and press one button.

Audio tells the player which card was detected, while vibration gives physical confirmation that the scan was completed.

Our goal was to give blind and visually impaired players more independence while playing UNO with friends and family.

## Demo

🎥 **BUNO Functionality Demo:**  
https://youtu.be/gJ1cViXSRvw

## Future Improvements

If we continued developing BUNO, we would like to:

- Improve recognition in low-light environments
- Make card detection faster
- Improve action-card recognition
- Make the device smaller and more portable
- Add a rechargeable battery
- Add multiplayer turn tracking and score announcements

## Team

BUNO was developed as an **FSE 100 engineering project at Arizona State University**.

**Team Members:**

- Ashwath Bharathiraja
- Abdullah Burak Karatepe
- Tran Cong Minh Nguyen
- Aaron Varghese James

## Running the Project

Install the Python dependencies:

    pip install -r requirements.txt

BUNO also uses `fswebcam` for the camera and `espeak` for audio output.

Set your OpenAI API key as an environment variable:

    export OPENAI_API_KEY="your-api-key"

Then run:

    python3 buno.py

The program will wait for the physical button to be pressed before scanning a card.

## Security

API keys are not included in this repository. The OpenAI API key should be stored as an environment variable:

`OPENAI_API_KEY`

## License

This project is available under the MIT License.
