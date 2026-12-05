# Temperature and humidity monitor

A battery-powered desk thermometer and hygrometer built around an Arduino Nano, a DHT11 sensor, and a 0.96-inch OLED. The design puts the sensor outside the printed enclosure, the display in the lid, and the battery beside the controller.

![Physical prototype with its lid off](photos/01-enclosure.jpg)

*Physical prototype.* The front rocker is installed, and the display rises above the case rim. This angle captures the main packaging question: can the lid seat while the display aligns with its window and the wires clear the edge?

## Inside the build

| Feature | Design |
|---|---|
| Measurement | The sketch requests temperature and relative humidity every two seconds and displays whole °C and % RH. |
| Read failure | The OLED shows `Sensor error` and `Check DHT wiring`. The sketch also writes a diagnostic to the serial port. |
| Power | A switched 9 V battery supplies VIN. USB is used to program the Nano. |
| Packaging | A roughly 50 × 70 mm perfboard occupies the electronics bay. The battery and switch occupy the second bay. Four M2.5 screws secure the intended assembly. |

[Annotated build log](docs/build-log.md) · [Parts, wiring, and firmware setup](docs/hardware.md) · [CAD assembly study](docs/cad-study.md) · [Portfolio documentation notes](docs/portfolio.md)

## Proposed finished assembly

![Blender rendering of the assembled case with sensor, rocker and recessed OLED](figures/finished-concept.png)

*Blender rendering.* The body and lid use the supplied STL meshes. The sensor, rocker, OLED, and screw heads are simplified models for the presentation. The startup text illustrates a message in the sketch. The build photos document the open assembly. Closed-case operation, sensor accuracy, and battery runtime still need a recorded test.

## Project files

- [Arduino sketch](firmware/temp_hum_monitor/temp_hum_monitor.ino)
- [Case body STL](cad/case_body.stl), [lid STL](cad/case_lid.stl), and [lid print project](cad/case_lid.3mf)
- [Editable Blender scene with lid travel](cad/monitor-assembly.blend) and [render script](cad/render.py)
- [Original photographs](photos) and [captioned figures](figures)

The builder supplied the photographs, mechanical files, firmware, and project description. The retrospective text, annotations, and Blender presentation were prepared with AI assistance. Individual design and fabrication credits can be added from the builder’s own records.
