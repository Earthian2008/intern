# Task 1: 8051 Embedded C — 1-Second Delay Using Timer 1

**Author:** Abishek.JS | **Roll No:** 250801009  
**Department:** Electronics and Communication Engineering, Rajalakshmi Engineering College  
**Email:** abishek.js.2025.ece@rajalakshmi.edu.in  

---

## 1. Objective
Write an Embedded C program for the **AT89C51 / AT89S52** (8051 family) that configures **Timer 1 in Mode 1 (16-bit timer)** to produce an accurate **1-second delay**, toggling all bits of **Port 1 (`P1 = ~P1;`)** continuously every 1 second.

---

## 2. Timer 1 Mathematical Breakdown (11.0592 MHz Crystal)

Standard 8051 microcontrollers divide the external crystal frequency by **12** to derive the internal machine-cycle clock:

| Parameter | Formula / Value | Result |
|---|---|---|
| Crystal Frequency ($f_{\text{XTAL}}$) | Standard 8051 crystal | **11.0592 MHz** |
| Machine Cycle Frequency ($f_{\text{MC}}$) | $11.0592\text{ MHz} / 12$ | **921.6 kHz** |
| Machine Cycle Period ($T_{\text{MC}}$) | $1 / 921,600\text{ Hz}$ | **1.085069 µs** |
| Maximum Mode 1 Delay | $65,536 \times 1.085069\text{ µs}$ | **71.11 ms** |
| Target Sub-Interval | Chosen exact integer count | **50 ms** |
| Required Timer Ticks for 50 ms | $0.050\text{ s} \times 921,600\text{ Hz}$ | **46,080 ticks** |
| Initial Reload Value | $65,536 - 46,080$ | **19,456 (`0x4C00`)** |
| `TH1` / `TL1` Register Values | High byte / Low byte of `0x4C00` | `TH1 = 0x4C`, `TL1 = 0x00` |
| Iterations for 1 Second | $1000\text{ ms} / 50\text{ ms}$ | **20 iterations** |

### `TMOD` Register Configuration
`TMOD` controls both Timer 1 (upper nibble: bits 7–4) and Timer 0 (lower nibble: bits 3–0).

| Bit | 7 (`GATE`) | 6 (`C/T̅`) | 5 (`M1`) | 4 (`M0`) | 3–0 (Timer 0) |
|---|---|---|---|---|---|
| Value | `0` | `0` | `0` | `1` | Preserved (`& 0x0F`) |

- `TMOD &= 0x0F;` clears only Timer 1 control bits without disturbing Timer 0.
- `TMOD |= 0x10;` sets Timer 1 as a software-triggered **16-bit timer (Mode 1)**.

> **Note for 12 MHz Crystal Simulators:** If your simulator defaults to **12.000 MHz**, 50 ms requires $50,000$ ticks ($65,536 - 50,000 = 15,536 = \text{0x3CB0}$), so set `TH1 = 0x3C;` and `TL1 = 0xB0;`.

---

## 3. Verification in Keil µVision (Logic Analyzer & Port 1)

1. **Create Project:** Open Keil µVision → *Project → New µVision Project*, select **AT89C51** or **AT89S52** (Microchip/Atmel), and add `main.c` to *Source Group 1*.
2. **Set Crystal Frequency:** Open *Options for Target* (`Alt+F7`) → *Target* tab → set **Xtal (MHz)** to **`11.0592`**.
3. **Build:** Press `F7` (*Build Target*) and confirm `0 Error(s), 0 Warning(s)`.
4. **Start Debugger:** Press `Ctrl+F5` (*Start/Stop Debug Session*).
5. **Open Peripherals & Logic Analyzer:**
   - Open *Peripherals → I/O-Ports → Port 1* to view the live pin checkboxes (`P1.0`–`P1.7`).
   - Open *View → Analysis Windows → Logic Analyzer* (or the Logic Analyzer toolbar button).
   - Click **Setup...** → **New (Insert)** → type `P1` (or `PORT1`) and set Display Type to **Bit** or **Analog/State**, then close Setup.
6. **Run & Measure Timing:**
   - Press `F5` (*Run*) and let it run for 5–10 seconds, then press `Esc` (*Stop*).
   - Click **Zoom All** in the Logic Analyzer.
   - Measure the pulse width between rising and falling edges on `P1` (using cursor/delta readout): each HIGH and LOW phase should measure **~1.000 s** (with a ~2.000 s full period).
7. **Capture Output Screenshot:**
   - Arrange the **Port 1** peripheral window, **Timer 1** peripheral window (*Peripherals → Timer/Counter 1*), and **Logic Analyzer** waveform together, then capture a screenshot (`Win + Shift + S`) showing the 1.00 s transitions on `P1`.

---

## 4. Alternative Compilation with SDCC (Command Line)
```bash
sdcc main.c -o main.ihx
```
The generated `main.ihx` Intel HEX file can be loaded directly into Proteus, EdSim51, or MCU 8051 IDE for simulation.
