# Kobra S1 Multi-Nozzle PR Staging

System-style profiles for Anycubic Kobra S1 nozzles: `0.4;0.25;0.6;0.8`.

## Sources
- Orca stock S1 0.4 structure (`inherits: fdm_machine_common`)
- AnycubicSlicerNext live per-nozzle values (layer heights, retraction, wipe, nozzle_type)
- ASN 0.4 machine limits unified across nozzles (2-value arrays)
- Optimized adaptations: thumbnails `32x32/PNG, 400x300/PNG`, `retract_lift_above=0`, stock `T[next_extruder]` filament change

## Install locally
See `install_to_system.sh` in this folder.

## Upstream
Copy `Anycubic/` into SoftFever/OrcaSlicer `resources/profiles/Anycubic/` and update `Anycubic.json`.
