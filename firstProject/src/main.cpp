#include <Arduino.h>
#include <LiquidCrystal.h>

// LiquidCrystal(RS, Enable, D4, D5, D6, D7)
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

void setup() {
  Serial.begin(9600);

  lcd.begin(16, 2);
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("AI Assistant");
  lcd.setCursor(0, 1);
  lcd.print("Ready...");
}

void loop() {
  if (Serial.available() > 0) {
    String msg = Serial.readStringUntil('\n');
    msg.trim();

    if (msg.length() > 0) {
      lcd.clear();

      // Line 1
      lcd.setCursor(0, 0);
      int len = msg.length();
      String line1 = msg.substring(0, len < 16 ? len : 16);
      lcd.print(line1);

      // Line 2
      if (len > 16) {
        lcd.setCursor(0, 1);
        String line2 = msg.substring(16, len < 32 ? len : 32);
        lcd.print(line2);
      }

      Serial.println("OK");
    }
  }
}