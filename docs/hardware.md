# Hardware and firmware

## Parts used in the design

Arduino Nano, DHT11 three-pin module with onboard pull-up, 0.96-inch SSD1306 I²C OLED, two-terminal rocker switch, 9 V battery and snap, approximately 50 × 70 mm perfboard, female headers for the Nano and OLED, one three-pin male sensor header, jumper wires, printed body and lid, and four M2.5 screws.

## Intended connections

| From | To |
|---|---|
| DHT11 VCC / data / GND | Nano 5V / D2 / GND |
| OLED VCC / GND | Nano 5V / GND |
| OLED SDA / SCL | Nano A4 / A5 |
| Battery positive (red) | Rocker terminal 1 |
| Rocker terminal 2 | Nano VIN |
| Battery negative (black) | Nano GND |

The builder specifies a 9 V input at VIN. The 5V pin supplies the modules. The sensor module includes its own pull-up. Pin labels on the actual module determine connector orientation.

## Run the sketch

1. Open [temp_hum_monitor.ino](../firmware/temp_hum_monitor/temp_hum_monitor.ino) in Arduino IDE.
2. Install Adafruit **DHT sensor library**, **Adafruit Unified Sensor**, **Adafruit SSD1306**, and **Adafruit GFX Library** using Library Manager.
3. Connect the final Nano by USB, choose the board and port for the installed hardware, and upload.
4. Open Serial Monitor at **9600 baud**. The sketch uses OLED address **0x3C** and a **2000 ms** read interval. It prints successful readings and sensor-read errors. On display initialization failure, the sketch prints its display diagnostic and halts.
5. Record the first powered test beside the [photo log](build-log.md).

The original sketch is preserved as supplied. Board upload and physical operation await a documented test.
