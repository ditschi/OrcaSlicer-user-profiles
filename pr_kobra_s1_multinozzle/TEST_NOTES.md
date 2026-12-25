# Local test notes

1. Fully quit and restart OrcaSlicer (reload system profiles).
2. Printer: **Anycubic Kobra S1** — nozzle dropdown should list 0.4 / 0.25 / 0.6 / 0.8.
3. Each nozzle should offer its default process + Anycubic PLA for that nozzle.
4. Slice a multi-filament job and confirm G-code contains `T[next_extruder]` at toolchanges.
5. User machine_model `Original Anycubic Kobra S1.json` was moved to `quarantine_user_model/` so it no longer overrides the system model.
