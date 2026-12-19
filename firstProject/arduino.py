import ollama
import serial
import time
import sys

SERIAL_PORT = "COM3"  # Update to your port
BAUD_RATE = 9600

print("Connecting to Arduino...")
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
    time.sleep(2)
    arduino.reset_input_buffer()
    print("Arduino LCD Connected!")
except Exception as e:
    print("Connection error:", e)
    sys.exit()

def send_to_lcd(text):
    # Sanitize text (remove newlines and non-ASCII characters for LCD)
    clean_text = text.replace('\n', ' ').strip()
    clean_text = ''.join(c for c in clean_text if ord(c) < 128)
    
    # Trim to max 32 chars for static 16x2 display
    display_text = clean_text[:32]
    
    arduino.write((display_text + "\n").encode())
    
    # Wait for Arduino response
    time.sleep(0.1)
    while arduino.in_waiting > 0:
        arduino.readline()

def ask_ai(user_text):
    system_prompt = """
You are a helpful assistant hooked up to a tiny 16x2 character display.
Keep your responses VERY brief (under 32 characters total if possible, max 10 words).
Do not use special characters, emojis, or markdown.
"""

    response = ollama.chat(
        model="gemma4:12b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text}
        ]
    )

    return response["message"]["content"].strip()

print("\n==============================")
print(" Arduino LCD AI Chat Started  ")
print("==============================")
print("Type 'exit' to quit\n")

while True:
    user = input("You > ")
    if user.lower() == "exit":
        break

    print("AI thinking...")
    ai_response = ask_ai(user)
    
    print(f"AI Terminal Reply: {ai_response}")
    
    # Send formatted text to LCD
    send_to_lcd(ai_response)
    print("Sent to LCD!\n")

arduino.close()