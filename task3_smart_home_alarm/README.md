# Task 3: Smart Home "Hometown / Away Mode" Intrusion Alarm + Block Diagram

**Author:** Abishek.JS | **Roll No:** 250801009  
**Department:** Electronics and Communication Engineering, Rajalakshmi Engineering College  
**Email:** abishek.js.2025.ece@rajalakshmi.edu.in  

---

## 1. System Overview
This project implements an Arduino-based **Smart Home Intrusion Alarm** designed for when the homeowner leaves for their hometown (**Hometown / Away Mode**). When armed, the Arduino Uno continuously monitors two entry-point sensors—a **PIR motion sensor** and a **magnetic door reed switch**—and latches a non-blocking **two-tone piezo siren**, **flashing red alert LED**, and **timestamped Serial Monitor intrusion log** until manually reset or disarmed back to **Home Mode**.

### Included Deliverables
- `smart_home_alarm.ino` — Non-blocking Arduino C/C++ firmware (`millis()`-based).
- `diagram.json` — Ready-to-run Wokwi circuit schematic.
- `generate_ppt.py` — Python script using `python-pptx` to construct the architecture diagram.
- `smart_home_block_diagram.pptx` — Widescreen (16:9) PowerPoint system block diagram.

---

## 2. Pinout & Hardware Mapping (Arduino Uno)

| Component | Arduino Pin | Mode / Direction | Active Logic & Function |
|---|---|---|---|
| **Home / Away Slide Switch** | `D2` | `INPUT_PULLUP` | `LOW` = **Hometown / Away Mode (Armed)**; `HIGH` = **Home Mode (Disarmed)** |
| **PIR Motion Sensor** | `D3` | `INPUT` | `HIGH` = Entrance motion detected |
| **Magnetic Door Reed Switch** | `D4` | `INPUT_PULLUP` | `LOW` = Door opened / intrusion trigger |
| **Manual Reset / Ack Button** | `D5` | `INPUT_PULLUP` | `LOW` = Silences latched alarm while staying armed |
| **Status LED (Green, 220 Ω)** | `D6` | `OUTPUT` | `HIGH` (solid ON) when Armed in Away Mode |
| **Alert LED (Red, 220 Ω)** | `D7` | `OUTPUT` | Flashes every **200 ms** when alarm is latched |
| **Piezo Buzzer** | `D8` | `OUTPUT` | Alternating **880 Hz / 1320 Hz** siren every **250 ms** |
| **USB Serial Monitor** | `D0 / D1` | UART (`9600 bps`) | Timestamped `[MODE]`, `[INTRUSION]`, `[ALARM]`, and `[RESET]` logs |

---

## 3. Step-by-Step Simulation Instructions (Wokwi)

1. **Open Wokwi:** Go to [https://wokwi.com/projects/new/arduino-uno](https://wokwi.com/projects/new/arduino-uno).
2. **Load Code & Circuit:**
   - Replace `sketch.ino` with the contents of `smart_home_alarm.ino`.
   - Click the `diagram.json` tab and replace its contents with `diagram.json` from this folder.
3. **Start Simulation:** Click the green **Start Simulation** button and open the **Serial Monitor** pane at the bottom (`9600` baud).
4. **Verify Home Mode (Disarmed):**
   - Set the slide switch (`mode_switch`) toward `5V` (`HIGH`).
   - Confirm the **Green Status LED** is **OFF** and the Serial Monitor prints `Initial state: HOME MODE (Disarmed).`
   - Trigger the PIR sensor or press the **Door Reed** button — confirm the alarm does **not** activate while in Home Mode.
5. **Arm Hometown / Away Mode:**
   - Flip the slide switch (`mode_switch`) toward `GND` (`LOW`).
   - Confirm the **Green Status LED** turns **ON** and Serial Monitor logs `Armed -> HOMETOWN / AWAY MODE active.`
6. **Simulate Intrusion:**
   - Click the **PIR Motion Sensor** → click **Simulate motion** (or press the blue **Door Reed** pushbutton).
   - Confirm:
     - Serial Monitor logs `[INTRUSION] ALERT! ...` and `[ALARM] SIREN LATCHED`.
     - **Red Alert LED** flashes rapidly (200 ms).
     - **Piezo Buzzer** plays an alternating two-tone siren (880 Hz / 1320 Hz).
     - Alarm remains **latched** even after the PIR motion clears or the Door Reed button is released.
7. **Acknowledge / Disarm:**
   - Press the yellow **Reset Alarm** button (`D5`) to silence the siren while keeping the home armed (**Green LED stays ON**), **OR** flip the Mode Switch back to **Home Mode** (`D2` HIGH) to disarm completely (**Green LED turns OFF**).

---

## 4. Regenerating the PowerPoint Block Diagram
```bash
python generate_ppt.py
```
This outputs `smart_home_block_diagram.pptx` in the same directory.
