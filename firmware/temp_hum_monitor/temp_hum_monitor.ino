// Temperature + Humidity monitor
// Board: Arduino Nano | Sensor: DHT11/DHT22 on D2 | Display: 0.96" SSD1306 OLED (I2C)
//
// Libraries (Library Manager):
//   - "DHT sensor library" by Adafruit (also install "Adafruit Unified Sensor" when asked)
//   - "Adafruit SSD1306"
//   - "Adafruit GFX Library"

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <DHT.h>

#define DHTPIN        2
#define DHTTYPE       DHT11      // set for a DHT11 (use DHT22 if you ever swap sensors)

#define SCREEN_WIDTH  128
#define SCREEN_HEIGHT 64
#define OLED_ADDR     0x3C       // try 0x3D if the display stays blank

#define READ_INTERVAL 2000UL     // ms; DHT11 needs >= 1 s, DHT22 needs >= 2 s between reads

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
DHT dht(DHTPIN, DHTTYPE);

unsigned long lastRead = 0;

void setup() {
  Serial.begin(9600);
  dht.begin();

  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
    Serial.println(F("SSD1306 not found - check wiring/address"));
    while (true) { }             // halt
  }

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println(F("Starting..."));
  display.display();
}

void loop() {
  if (millis() - lastRead < READ_INTERVAL) return;
  lastRead = millis();

  float h = dht.readHumidity();
  float t = dht.readTemperature();   // Celsius; use readTemperature(true) for Fahrenheit

  display.clearDisplay();

  if (isnan(h) || isnan(t)) {
    display.setTextSize(1);
    display.setCursor(0, 0);
    display.println(F("Sensor error"));
    display.println(F("Check DHT wiring"));
    Serial.println(F("DHT read failed"));
  } else {
    display.setTextSize(1);
    display.setCursor(0, 0);
    display.print(F("Temperature"));
    display.setTextSize(2);
    display.setCursor(0, 10);
    display.print(t, 0);             // DHT11 only measures whole degrees
    display.print(F(" C"));

    display.setTextSize(1);
    display.setCursor(0, 36);
    display.print(F("Humidity"));
    display.setTextSize(2);
    display.setCursor(0, 46);
    display.print(h, 0);             // ...and whole percent
    display.print(F(" %"));

    Serial.print(F("T: ")); Serial.print(t, 1);
    Serial.print(F(" C  H: ")); Serial.print(h, 1);
    Serial.println(F(" %"));
  }

  display.display();
}
