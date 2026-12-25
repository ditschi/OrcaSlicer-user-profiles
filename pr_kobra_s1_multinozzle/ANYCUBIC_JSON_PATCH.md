# Anycubic.json index entries for Kobra S1 multi-nozzle
Ensure `machine_model_list` already has Anycubic Kobra S1.
Add/ensure these entries:

## machine_list
- name: Anycubic Kobra S1 0.25 nozzle
  sub_path: machine/Anycubic Kobra S1 0.25 nozzle.json
- name: Anycubic Kobra S1 0.4 nozzle
  sub_path: machine/Anycubic Kobra S1 0.4 nozzle.json
- name: Anycubic Kobra S1 0.6 nozzle
  sub_path: machine/Anycubic Kobra S1 0.6 nozzle.json
- name: Anycubic Kobra S1 0.8 nozzle
  sub_path: machine/Anycubic Kobra S1 0.8 nozzle.json

## process_list
- name: 0.08mm Standard @Anycubic Kobra S1 0.25 nozzle
  sub_path: process/0.08mm Standard @Anycubic Kobra S1 0.25 nozzle.json
- name: 0.20mm Standard @Anycubic Kobra S1 0.4 nozzle
  sub_path: process/0.20mm Standard @Anycubic Kobra S1 0.4 nozzle.json
- name: 0.30mm Standard @Anycubic Kobra S1 0.6 nozzle
  sub_path: process/0.30mm Standard @Anycubic Kobra S1 0.6 nozzle.json
- name: 0.40mm Standard @Anycubic Kobra S1 0.8 nozzle
  sub_path: process/0.40mm Standard @Anycubic Kobra S1 0.8 nozzle.json

## filament_list
- name: Anycubic PLA @Anycubic Kobra S1 0.25 nozzle
  sub_path: filament/Anycubic PLA @Anycubic Kobra S1 0.25 nozzle.json
- name: Anycubic PLA @Anycubic Kobra S1 0.4 nozzle
  sub_path: filament/Anycubic PLA @Anycubic Kobra S1 0.4 nozzle.json
- name: Anycubic PLA @Anycubic Kobra S1 0.6 nozzle
  sub_path: filament/Anycubic PLA @Anycubic Kobra S1 0.6 nozzle.json
- name: Anycubic PLA @Anycubic Kobra S1 0.8 nozzle
  sub_path: filament/Anycubic PLA @Anycubic Kobra S1 0.8 nozzle.json

## machine_model
Set `nozzle_diameter` to `"0.4;0.25;0.6;0.8"` in `machine/Anycubic Kobra S1.json`.
