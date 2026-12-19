# ollamaArduino-iteration1

First  version of my project connecting a local Ollama model to an Arduino Uno over USB serial. I wanted to be able to type a normal sentence and have a local LLM translate it into simple hardware commands for a traffic light LED setup and a 16x2 LCD. This sort of works like an Alexa or home assistant, except the interface is through your computer's terminal.

## Why I built this
I had been using AI's such as ChatGpt and Claude on my computer and learned that my info was going to data centers and wasn't even running on my own PC. So I wanted to use local AI that ran on my own GPU. This project is an expansion of this, rather than just a chatbot in the terminal, it uses models like gwen4 and imb granite that are open source to download and use on your own computer. I wrote a python script that allows interface with the local chatbot and called it in my main Arduino C++ file to send it to the Arduino to send to the LCD.

## How it works
- **Host controller (`firstProject/arduino.py`):** Takes a prompt, runs it through a local Ollama model using Python, and sends the parsed command over serial (`pyserial`).
- **Firmware (`firstProject/src/main.cpp`):** Reads incoming serial commands on the Arduino Uno, updates the 16x2 parallel LCD (`LiquidCrystal`), and changes the traffic light LED states.

## Tech Stack
- **Hardware:** Arduino Uno, 3 LEDs (traffic light), 16x2 parallel LCD
- **Firmware:** C++ / Arduino framework via PlatformIO
- **Host side:** Python, Ollama, `pyserial`

## Repository Layout
- `firstProject/src/main.cpp` — Arduino firmware
- `firstProject/platformio.ini` — PlatformIO board & library config
- `firstProject/arduino.py` — Python bridge script talking to Ollama and the Uno

## Running it
1. Flash the firmware to the Uno using PlatformIO (`firstProject/`).
2. Make sure Ollama is running locally with your model pulled.
3. Run `arduino.py` with the right COM port (for example, `COM3` is usually the main port for USB).

## What I ran into / Next steps
- Getting the serial formatting and PlatformIO setup working smoothly took some trial and error (especially making sure `platformio.ini` and `main.cpp` were in the right places without encoding issues).
- **Next iteration ideas:** Clean up the folder layout, add a wiring photo/diagram, and make the command parsing more reliable.
