#include <BleCombo.h>
 
BleCombo bleCombo("ESP32 TV Remote", "Prasad", 100);
 
void setup() {
  Serial.begin(115200);
 
  bleCombo.begin();
  Serial.println("Waiting for TV to connect...");
}
 
void loop() {
 
  if (bleCombo.isConnected()) {
 
    // Example: send ENTER key every 5 seconds
    bleCombo.write(KEY_RETURN);
 
    // Small mouse move
    bleCombo.mouseMove(5, 0);
 
    delay(5000);
  }
 
}