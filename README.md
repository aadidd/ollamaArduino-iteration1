# ollamaArduino-iteration1

First working version of my project connecting a local Ollama model to an Arduino Uno over USB serial. I wanted to be able to type a normal sentence and have a local LLM translate it into simple hardware commands for a traffic light LED setup and a 16x2 LCD.

## Why I built this
I've been messing around with local LLMs and microcontrollers separately, so I wanted to see if I could bridge the two without relying on cloud APIs. This repo is my first iteration (`firstProject` in PlatformIO) where I got the basic serial communication loop working end to end.

## How it works
```text
Prompt -> Python script (Ollama) -> Serial command -> Arduino Uno -> LEDs + 16x2 LCD
```

- **Host controller (`firstProject/arduino.py`):** Takes a prompt, runs it through a local Ollama model using Python, and sends the parsed command over serial (`pyserial`).
- **Firmware (`firstProject/src/main.cpp`):** Reads incoming serial commands on the Arduino Uno, updates the 16x2 parallel LCD (`LiquidCrystal`), and changes the traffic light LED states.

## Tech Stack
- **Hardware:** Arduino Uno, 3 LEDs (traffic light), 16x2 parallel LCD
- **Firmware:** C++ / Arduino framework via PlatformIO
- **Host side:** Python, Ollama, `pyserial`

## Repo Layout
- `firstProject/src/main.cpp` — Arduino firmware
- `firstProject/platformio.ini` — PlatformIO board & library config
- `firstProject/arduino.py` — Python bridge script talking to Ollama and the Uno

## Running it
1. Flash the firmware to the Uno using PlatformIO (`firstProject/`).
2. Make sure Ollama is running locally with your model pulled.
3. Run `arduino.py` with the right COM port (for example, `COM3` on Windows).

## What I ran into / Next steps
- Getting the serial formatting and PlatformIO setup working smoothly took some trial and error (especially making sure `platformio.ini` and `main.cpp` were in the right places without encoding issues).
- **Next iteration ideas:** Clean up the folder layout, add a wiring photo/diagram, and make the command parsing more reliable.
