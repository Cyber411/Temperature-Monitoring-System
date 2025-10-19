// Temperature monitoring system for greenhouse

const int LED_PIN = 13;
const int TEMP_SENSOR_PIN = A0;
const int NUM_READINGS = 20;

// (i) Array declaration to store temperature readings
float temperatureReadings[NUM_READINGS];

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(9600);
  
  // (ii) Acquisition loop - populate array with temperature data
  for (int i = 0; i < NUM_READINGS; i++) {
    int adcValue = analogRead(TEMP_SENSOR_PIN);
    
    // Conversion from ADC to °C
    // Assuming TMP36 sensor: output is 10mV/°C with 500mV offset
    // ADC range: 0-1023 for 0-5V
    float voltage = (adcValue * 5.0) / 1024.0;
    temperatureReadings[i] = (voltage - 0.5) * 100.0;
    
    delay(100); // Small delay between readings
  }
  
  // Calculate average temperature from readings
  float avgTemp = 0;
  for (int i = 0; i < NUM_READINGS; i++) {
    avgTemp += temperatureReadings[i];
  }
  avgTemp = avgTemp / NUM_READINGS;
  
  Serial.print("Average Temperature: ");
  Serial.print(avgTemp);
  Serial.println(" °C");
  
  // (iii) Conditional logic based on temperature ranges
  if (avgTemp < 18.0) {
    // (iv) LED control - Below 18°C: blink 15 times, 500ms interval
    blinkLED(15, 500);
  }
  else if (avgTemp >= 18.0 && avgTemp < 25.0) {
    // Between 18-25°C: blink 15 times, 300ms interval
    blinkLED(15, 300);
  }
  else if (avgTemp >= 25.0 && avgTemp <= 30.0) {
    // Between 25-30°C: blink 20 times, 100ms interval
    blinkLED(20, 100);
  }
  else {
    // Above 30°C: turn LED on continuously
    digitalWrite(LED_PIN, HIGH);
    Serial.println("WARNING: Temperature exceeds 30°C - LED ON continuously");
  }
}

void loop() {
  // Main loop can remain empty or monitor continuously
  // LED stays in its last state from setup
}

// Function to blink LED specified number of times with given interval
void blinkLED(int times, int interval) {
  for (int i = 0; i < times; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(interval);
    digitalWrite(LED_PIN, LOW);
    delay(interval);
  }
}