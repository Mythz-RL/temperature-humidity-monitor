# Enclosure assembly study

![Blender view into the actual body mesh](../figures/body-interior.png)

The body STL shows the compartment divider, mounting features, and wall cutouts. Its bounding box is 98.2 × 97.3 × 28.0 mm with STL coordinates interpreted as millimeters. The lid has the same footprint and a 7.4 mm overall depth including its inward features. Adding those heights would count the overlapping features twice.

![Exploded body and lid in Blender](../figures/lid-exploded.png)

The lid is flipped from print orientation, with its inner features facing into the body. In the [Blender scene](../cad/monitor-assembly.blend), frame 1 places the outer top face at 30.0 mm, with the 2 mm lid plate above the 28 mm body rim. Frame 60 lifts the lid and screws by 39 mm for inspection. The builder describes the physical enclosure as approximately 98 × 97 × 32 mm. Calipers on the closed print would establish its actual height.

The motion study uses a prescribed vertical translation. It illustrates assembly direction and screen-window placement. Wire flex, print tolerances, screw engagement, contact forces, and sensor response are outside the model. Electronic parts in the finished concept are illustrative. The case meshes are the supplied part geometry.

To reproduce the PNGs, run Blender in a fresh background process from the repository root:

```sh
blender --background --factory-startup --python cad/render.py
```
