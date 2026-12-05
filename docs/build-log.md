# Reconstructing the build

These five photos show different views of an assembled prototype. The sequence below follows how the parts depend on one another. The actual order of fabrication, earlier revisions, and dates are undocumented.

## 1. Divide the enclosure

![Rocker switch, display height and internal divider](../figures/01-enclosure-annotated.jpg)

The printed divider gives the battery and electronics separate spaces. The rocker is accessible through the outer wall. The open-top view also shows why the display height matters: the final screen position depends on both the electronics stack and the lid window.

## 2. Fit the controller to the perfboard

![USB connector, reset button and perfboard](../figures/02-controller-annotated.jpg)

The close-up shows a narrow controller on two rows of headers. The green perfboard carries the assembly, and the USB connector faces outward. The builder specifies a Nano for the final design. An earlier parts note calls the pictured board Uno-style; its narrow shape and two parallel pin rows appear Nano-style. The board variant remains unconfirmed.

## 3. Connect the screen above the controller

![Screen, four labeled connections and wire ends](../figures/03-display-annotated.jpg)

The OLED breakout labels the four connections directly on the board. SDA and SCL carry the display data and clock. VCC and GND supply power. The close-up records the position of the exposed conductor ends under the display. The lid-fit test should check this space with the wires in their assembled positions.

## 4. Route power through the switch

![Battery snap, soldered joint and switch housing](../figures/05-switch-annotated.jpg)

The red lead can be followed from the snap connector to a rocker terminal. The builder’s wiring description supplies the rest of the route to VIN and ground. This distinction matters because the close-up shows only part of the circuit.

## 5. Mount the sensor in room air

![Exterior DHT11 module and its connector](../figures/04-sensor-annotated.jpg)

The vented sensor sits on the outer wall, and its three-wire connector is accessible from the side. External placement exposes the sensor to the air around the case. A comparison against a nearby reference instrument would establish how the assembled monitor actually reads.

## 6. Program and verify the assembled unit

The supplied sketch selects DHT11 on D2 and initializes a 128 × 64 SSD1306 display at 0x3C. Every two seconds it attempts a read. A successful read produces temperature and humidity values. An invalid read selects a two-line diagnostic. These behaviors are documented in source code. The photos show an unlit screen.

| Proposed check | What to retain as evidence |
|---|---|
| Close the lid with the display seated | Photograph the screen alignment and all four corners. Record any gap, wire interference, or adjustment. |
| Run on battery | Capture one continuous clip showing the switch, startup, and a readable screen with USB disconnected. |
| Compare readings | Place a reference instrument beside the DHT11. Record the time, both readings, and the difference in °C and percentage points of RH. Identify the reference instrument. |
| Check read-failure handling | With power off, disconnect the sensor, then power up and photograph the message. Power down before reconnecting it. |

Record the result even if the first attempt fails. A photo of the problem paired with the next revision documents an engineering decision.
