# Arduino Architecture & Hardware Features (Arduino Uno / ATmega328P)

**Abishek.JS** | **Roll No:** 250801009 | **Dept. of ECE, Rajalakshmi Engineering College** | **Email:** abishek.js.2025.ece@rajalakshmi.edu.in

---

## 1. Central Processing Unit (CPU)
- **Core & Architecture:** Microchip **ATmega328P**, 8-bit **AVR Enhanced RISC** microcontroller using a **Modified Harvard Architecture** (separate buses for program Flash and data SRAM, enabling simultaneous instruction fetch and data access).
- **Clock Speed & Throughput:** **16 MHz** external ceramic resonator/crystal; executes up to **131 instructions** mostly in a **single clock cycle** via a 2-stage instruction pipeline (Fetch + Execute), achieving ~**16 MIPS** (1 MIPS/MHz).
- **Register File:** **32 × 8-bit general-purpose working registers** directly connected to the ALU (`R0`–`R31`), plus a hardware 2-cycle multiplier and 16-bit pointer registers (`X`, `Y`, `Z`).

## 2. Memory Organization
| Memory Type | Capacity | Volatility | Primary Role & Characteristics |
|---|---|---|---|
| **Flash (Program)** | **32 KB** (0.5 KB used by Optiboot bootloader; 31.5 KB user) | Non-volatile | Stores compiled firmware (`PROGMEM` constants); rated for ~10,000 write/erase cycles. |
| **SRAM (Data)** | **2 KB** | Volatile | Holds runtime stack, heap, global/local variables, and hardware I/O register space. |
| **EEPROM** | **1 KB** | Non-volatile | Persistent storage for calibration data, user settings, or logs across power cycles (~100,000 cycles). |

## 3. Hardware Timers & PWM
The ATmega328P integrates **three independent hardware timers/counters** with programmable prescalers (`1, 8, 64, 256, 1024`) and output compare units (providing **6 PWM channels** total):

| Timer | Resolution | PWM Pins (Uno) | Core Firmware & Hardware Roles |
|---|---|---|---|
| **Timer0** | **8-bit** | `D5`, `D6` (~976 Hz) | Drives Arduino core timekeeping (`millis()`, `micros()`, `delay()`). |
| **Timer1** | **16-bit** | `D9`, `D10` (~490 Hz) | High-precision timing, input capture (ICP1), `Servo` library, and 16-bit PWM. |
| **Timer2** | **8-bit** | `D3`, `D11` (~490 Hz) | Asynchronous clocking support, `tone()` generation, and secondary PWM. |

## 4. Event Counters
- **External Clocking:** **Timer0** and **Timer1** can operate as **hardware event counters** instead of internal clock timers by selecting an external clock source on pins **`T0` (PD4 / Digital Pin 4)** and **`T1` (PD5 / Digital Pin 5)** via `CS02:0` / `CS12:0` bits in `TCCR0B` / `TCCR1B`.
- **Applications:** Counts rising or falling edges from rotary encoders, tachometers, flow meters, or frequency pulses in hardware without CPU polling overhead.

## 5. Interrupt System
- **External Interrupts (`INT0`, `INT1`):** Dedicated hardware interrupts on **Pin D2 (`INT0`)** and **Pin D3 (`INT1`)** supporting `LOW`, `CHANGE`, `RISING`, and `FALLING` edge triggers (`attachInterrupt()`).
- **Pin Change Interrupts (`PCINT0`–`PCINT23`):** Available on **all 23 GPIO pins** (grouped across Ports B, C, and D), triggering on any logic level transition for wake-from-sleep or multi-button sensing.
- **Internal Peripheral Interrupts:** **26 total interrupt vectors**, including Timer overflow/compare-match (`TIMERx_OVF`, `TIMERx_COMP`), ADC conversion complete, UART RX/TX complete, SPI transfer complete, and I2C/TWI state events.

## 6. Additional Core Features & Peripherals
- **Digital GPIO:** **14 Digital I/O pins (`D0`–`D13`)** operating at **5 V logic** (20 mA recommended / 40 mA max per pin, internal ~20–50 kΩ pull-up resistors); the 6 analog pins (`A0`–`A5`) can also function as digital GPIO (`D14`–`D19`).
- **Analog-to-Digital Converter (ADC):** **10-bit successive-approximation ADC** multiplexed across **6 analog channels (`A0`–`A5`)**, returning `0–1023` (≈ 4.88 mV resolution at 5 V `AREF`).
- **Serial Communication Interfaces:**
  - **UART (USART):** Hardware serial on `D0 (RX)` / `D1 (TX)` for asynchronous TTL communication and USB-Serial debugging.
  - **SPI:** High-speed synchronous full-duplex bus on `D10 (SS)`, `D11 (MOSI)`, `D12 (MISO)`, `D13 (SCK)`.
  - **I2C (TWI):** Two-wire addressable bus on `A4 (SDA)` and `A5 (SCL)` for sensors, RTCs, and OLED displays.
- **Power & USB-to-Serial Interface:** Powered via **USB (5 V)** or **DC barrel jack / `VIN` (7–12 V)** through an onboard 5 V LDO (`NCP1117`) and 3.3 V regulator; **ATmega16U2** (or CH340G) bridges USB to UART for one-click sketch flashing via the Optiboot bootloader.
