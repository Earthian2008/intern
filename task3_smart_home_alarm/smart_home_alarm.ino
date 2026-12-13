/*
 * ============================================================================
 * Project      : Smart Home "Hometown / Away Mode" Intrusion Alarm System
 * Target Board : Arduino Uno (ATmega328P) — Wokwi & Tinkercad Compatible
 * ----------------------------------------------------------------------------
 * Author       : Abishek.JS
 * Roll No      : 250801009
 * Department   : Electronics and Communication Engineering
 * College      : Rajalakshmi Engineering College
 * Email        : abishek.js.2025.ece@rajalakshmi.edu.in
 * ============================================================================
 *
 * Functional Summary:
 *   - Mode Switch (D2): Selects between "Home Mode" (Disarmed, HIGH) and
 *     "Hometown / Away Mode" (Armed, LOW).
 *   - PIR Motion Sensor (D3): Detects human movement near the entrance (HIGH).
 *   - Door Reed Switch (D4): Simulates magnetic door contact (LOW = Door Open).
 *   - Reset / Ack Button (D5): Manually silences/resets a latched alarm (LOW).
 *   - Status LED (D6, Green): Solid ON when Armed (Away Mode), OFF when Home.
 *   - Alert LED (D7, Red): Flashes non-blocking at 200 ms intervals on breach.
 *   - Piezo Buzzer (D8): Two-tone siren (880 Hz / 1320 Hz) via millis().
 *   - Serial Monitor (9600 bps): Logs mode changes, breach source, and uptime.
 * ============================================================================
 */

#include <Arduino.h>

/* ---------------------------- Pin Definitions ----------------------------- */
const uint8_t PIN_MODE_SWITCH  = 2;  // Slide switch: LOW = Away (Armed), HIGH = Home
const uint8_t PIN_PIR_SENSOR   = 3;  // PIR motion sensor output: HIGH = Motion
const uint8_t PIN_DOOR_REED    = 4;  // Magnetic door reed switch: LOW = Door Open
const uint8_t PIN_RESET_BTN    = 5;  // Manual alarm reset/acknowledge button (LOW)
const uint8_t PIN_STATUS_LED   = 6;  // Green LED: ON when system is Armed
const uint8_t PIN_ALERT_LED    = 7;  // Red LED: Flashes when alarm is latched
const uint8_t PIN_BUZZER       = 8;  // Piezo buzzer for modulated alarm siren

/* --------------------------- Timing Constants ----------------------------- */
const unsigned long ALERT_BLINK_MS   = 200UL;  // Alert LED flash half-period
const unsigned long SIREN_TOGGLE_MS  = 250UL;  // Buzzer two-tone alternation rate
const unsigned long DEBOUNCE_MS      = 50UL;   // Switch/button debounce window
const unsigned int  SIREN_FREQ_LOW   = 880;    // Low alarm tone (Hz)
const unsigned int  SIREN_FREQ_HIGH  = 1320;   // High alarm tone (Hz)

/* ---------------------------- System State -------------------------------- */
enum SystemMode {
  MODE_HOME = 0,
  MODE_AWAY = 1
};

SystemMode currentMode      = MODE_HOME;
bool alarmLatched           = false;
bool alertLedState          = false;
bool sirenHighTone          = false;

unsigned long lastBlinkMs   = 0;
unsigned long lastSirenMs   = 0;
unsigned long lastModeMs    = 0;
unsigned long lastResetMs   = 0;
bool prevPirState           = false;
bool prevDoorOpen           = false;

/* ------------------------- Function Prototypes ---------------------------- */
void logTimestamp(void);
void logEvent(const char *tag, const char *message);
void readModeSwitch(unsigned long now);
void monitorEntrySensors(unsigned long now);
void handleResetButton(unsigned long now);
void updateOutputs(unsigned long now);
void clearAlarmOutputs(void);

/*
 * Prints elapsed uptime in [HH:MM:SS.mmm] format to the Serial Monitor.
 */
void logTimestamp(void) {
  unsigned long totalMs = millis();
  unsigned long ms      = totalMs % 1000UL;
  unsigned long totalS  = totalMs / 1000UL;
  unsigned long sec     = totalS % 60UL;
  unsigned long totalM  = totalS / 60UL;
  unsigned long min     = totalM % 60UL;
  unsigned long hr      = totalM / 60UL;

  char buf[20];
  snprintf(buf, sizeof(buf), "[%02lu:%02lu:%02lu.%03lu] ", hr, min, sec, ms);
  Serial.print(buf);
}

/*
 * Logs a structured event line with timestamp and category tag.
 */
void logEvent(const char *tag, const char *message) {
  logTimestamp();
  Serial.print('[');
  Serial.print(tag);
  Serial.print(F("] "));
  Serial.println(message);
}

/*
 * Immediately silences buzzer and turns off flashing alert LED.
 */
void clearAlarmOutputs(void) {
  noTone(PIN_BUZZER);
  digitalWrite(PIN_ALERT_LED, LOW);
  alertLedState = false;
  sirenHighTone = false;
}

/*
 * Reads and debounces the Home / Hometown Away Mode switch on D2.
 * Disarming (switching to Home Mode) automatically clears any latched alarm.
 */
void readModeSwitch(unsigned long now) {
  bool rawAway = (digitalRead(PIN_MODE_SWITCH) == LOW);
  SystemMode sampledMode = rawAway ? MODE_AWAY : MODE_HOME;

  if (sampledMode != currentMode && (now - lastModeMs) >= DEBOUNCE_MS) {
    lastModeMs  = now;
    currentMode = sampledMode;

    if (currentMode == MODE_AWAY) {
      logEvent("MODE", "Armed -> HOMETOWN / AWAY MODE active. Monitoring entry points.");
      prevPirState = false;
      prevDoorOpen = false;
    } else {
      logEvent("MODE", "Disarmed -> HOME MODE active. Sensors bypassed.");
      if (alarmLatched) {
        alarmLatched = false;
        clearAlarmOutputs();
        logEvent("ALARM", "Latched alarm cleared by Home Mode disarm.");
      }
    }
  }
}

/*
 * Monitors PIR motion (D3) and Magnetic Door Reed switch (D4) while Armed.
 * Latches the alarm on any intrusion event and logs rising breach edges.
 */
void monitorEntrySensors(unsigned long now) {
  if (currentMode != MODE_AWAY) {
    return;
  }

  bool pirTriggered  = (digitalRead(PIN_PIR_SENSOR) == HIGH);
  bool doorTriggered = (digitalRead(PIN_DOOR_REED) == LOW);

  if (pirTriggered && !prevPirState) {
    logEvent("INTRUSION", "ALERT! Motion detected by Entrance PIR Sensor (D3).");
    if (!alarmLatched) {
      alarmLatched = true;
      lastBlinkMs  = now;
      lastSirenMs  = now;
      logEvent("ALARM", "SIREN LATCHED — Press Reset (D5) or Disarm (D2) to silence.");
    }
  }

  if (doorTriggered && !prevDoorOpen) {
    logEvent("INTRUSION", "ALERT! Front Door Reed Switch opened (D4).");
    if (!alarmLatched) {
      alarmLatched = true;
      lastBlinkMs  = now;
      lastSirenMs  = now;
      logEvent("ALARM", "SIREN LATCHED — Press Reset (D5) or Disarm (D2) to silence.");
    }
  }

  prevPirState = pirTriggered;
  prevDoorOpen = doorTriggered;
}

/*
 * Handles the manual Alarm Reset / Acknowledge button (D5).
 * Clears the latched alarm while keeping the system Armed if still in Away Mode.
 */
void handleResetButton(unsigned long now) {
  if (alarmLatched && digitalRead(PIN_RESET_BTN) == LOW) {
    if ((now - lastResetMs) >= DEBOUNCE_MS) {
      lastResetMs  = now;
      alarmLatched = false;
      clearAlarmOutputs();
      logEvent("RESET", "Alarm acknowledged & silenced. System remains ARMED.");
    }
  }
}

/*
 * Drives Status LED, Alert LED, and Piezo Buzzer without blocking loop().
 */
void updateOutputs(unsigned long now) {
  digitalWrite(PIN_STATUS_LED, (currentMode == MODE_AWAY) ? HIGH : LOW);

  if (!alarmLatched) {
    return;
  }

  if ((now - lastBlinkMs) >= ALERT_BLINK_MS) {
    lastBlinkMs   = now;
    alertLedState = !alertLedState;
    digitalWrite(PIN_ALERT_LED, alertLedState ? HIGH : LOW);
  }

  if ((now - lastSirenMs) >= SIREN_TOGGLE_MS) {
    lastSirenMs   = now;
    sirenHighTone = !sirenHighTone;
    tone(PIN_BUZZER, sirenHighTone ? SIREN_FREQ_HIGH : SIREN_FREQ_LOW);
  }
}

void setup(void) {
  pinMode(PIN_MODE_SWITCH, INPUT_PULLUP);
  pinMode(PIN_PIR_SENSOR,  INPUT);
  pinMode(PIN_DOOR_REED,   INPUT_PULLUP);
  pinMode(PIN_RESET_BTN,   INPUT_PULLUP);

  pinMode(PIN_STATUS_LED,  OUTPUT);
  pinMode(PIN_ALERT_LED,   OUTPUT);
  pinMode(PIN_BUZZER,      OUTPUT);

  clearAlarmOutputs();

  Serial.begin(9600);
  Serial.println(F("============================================================"));
  Serial.println(F("  Smart Home 'Hometown / Away Mode' Intrusion Alarm System"));
  Serial.println(F("  Author: Abishek.JS (250801009) | Dept. of ECE, REC"));
  Serial.println(F("============================================================"));

  currentMode = (digitalRead(PIN_MODE_SWITCH) == LOW) ? MODE_AWAY : MODE_HOME;
  logEvent("BOOT", (currentMode == MODE_AWAY)
                     ? "Initial state: HOMETOWN / AWAY MODE (Armed)."
                     : "Initial state: HOME MODE (Disarmed).");
}

void loop(void) {
  unsigned long now = millis();

  readModeSwitch(now);
  monitorEntrySensors(now);
  handleResetButton(now);
  updateOutputs(now);
}
