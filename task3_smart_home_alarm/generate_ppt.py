"""
Generates the widescreen (16:9) PowerPoint System Block Diagram for Task 3:
Smart Home "Hometown / Away Mode" Intrusion Alarm System.

Author  : Abishek.JS
Roll No : 250801009
Dept    : Electronics and Communication Engineering, Rajalakshmi Engineering College
Email   : abishek.js.2025.ece@rajalakshmi.edu.in
"""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


# Color Palette
BG_SLIDE      = RGBColor(0xF8, 0xFA, 0xFC)
NAVY_DARK     = RGBColor(0x0F, 0x29, 0x42)
NAVY_MID      = RGBColor(0x1E, 0x40, 0xAF)
TEAL_DARK     = RGBColor(0x0F, 0x76, 0x6E)
TEAL_LIGHT    = RGBColor(0xE6, 0xF4, 0xF1)
BLUE_LIGHT    = RGBColor(0xEF, 0xF6, 0xFF)
AMBER_DARK    = RGBColor(0xB4, 0x53, 0x09)
AMBER_LIGHT   = RGBColor(0xFF, 0xFB, 0xEB)
RED_DARK      = RGBColor(0xB9, 0x1C, 0x1C)
RED_LIGHT     = RGBColor(0xFE, 0xF2, 0xF2)
GREEN_DARK    = RGBColor(0x15, 0x80, 0x3D)
GREEN_LIGHT   = RGBColor(0xF0, 0xFD, 0xF4)
PURPLE_DARK   = RGBColor(0x6D, 0x28, 0xD9)
PURPLE_LIGHT  = RGBColor(0xF5, 0xF3, 0xFF)
SLATE_TEXT    = RGBColor(0x33, 0x41, 0x55)
BORDER_GRAY   = RGBColor(0xCB, 0xD5, 0xE1)
ARROW_COLOR   = RGBColor(0x47, 0x55, 0x69)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)


def add_box(slide, left, top, width, height, fill_rgb, border_rgb,
            title, body_lines, title_rgb=WHITE, header_rgb=None,
            shape_type=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06):
    """Create a styled card block with an optional colored header band."""
    card = slide.shapes.add_shape(shape_type, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = fill_rgb
    card.line.color.rgb = border_rgb
    card.line.width = Pt(1.75)
    if shape_type == MSO_SHAPE.ROUNDED_RECTANGLE and card.adjustments:
        card.adjustments[0] = radius

    if header_rgb is not None:
        hdr_h = Inches(0.38)
        hdr = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, left, top, width, hdr_h
        )
        hdr.fill.solid()
        hdr.fill.fore_color.rgb = header_rgb
        hdr.line.color.rgb = border_rgb
        hdr.line.width = Pt(1.0)
        tf_h = hdr.text_frame
        tf_h.word_wrap = True
        tf_h.margin_left = Inches(0.1)
        tf_h.margin_right = Inches(0.1)
        tf_h.margin_top = Inches(0.03)
        tf_h.margin_bottom = Inches(0.03)
        tf_h.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_h = tf_h.paragraphs[0]
        p_h.alignment = PP_ALIGN.CENTER
        r_h = p_h.add_run()
        r_h.text = title
        r_h.font.name = "Segoe UI"
        r_h.font.size = Pt(11.5)
        r_h.font.bold = True
        r_h.font.color.rgb = title_rgb

        body_top = top + hdr_h + Inches(0.04)
        body_h = height - hdr_h - Inches(0.08)
        tb = slide.shapes.add_textbox(left + Inches(0.08), body_top,
                                      width - Inches(0.16), body_h)
    else:
        tb = card

    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.06)
    tf.margin_bottom = Inches(0.06)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    first = True
    if header_rgb is None and title:
        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.CENTER
        r0 = p0.add_run()
        r0.text = title
        r0.font.name = "Segoe UI"
        r0.font.size = Pt(12)
        r0.font.bold = True
        r0.font.color.rgb = title_rgb
        first = False

    for line, is_bold, size_pt, color_rgb in body_lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.CENTER if header_rgb is None else PP_ALIGN.LEFT
        p.space_after = Pt(2)
        r = p.add_run()
        r.text = line
        r.font.name = "Segoe UI"
        r.font.size = Pt(size_pt)
        r.font.bold = is_bold
        r.font.color.rgb = color_rgb

    return card


def add_arrow(slide, shape_type, left, top, width, height,
              fill_rgb=ARROW_COLOR, label=None, label_pos=None):
    """Add a vector directional arrow and an optional signal/pin badge."""
    arr = slide.shapes.add_shape(shape_type, left, top, width, height)
    arr.fill.solid()
    arr.fill.fore_color.rgb = fill_rgb
    arr.line.fill.background()

    if label and label_pos:
        lx, ly, lw, lh = label_pos
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, lx, ly, lw, lh)
        badge.fill.solid()
        badge.fill.fore_color.rgb = WHITE
        badge.line.color.rgb = fill_rgb
        badge.line.width = Pt(1.0)
        if badge.adjustments:
            badge.adjustments[0] = 0.25
        tf = badge.text_frame
        tf.word_wrap = False
        tf.margin_left = Inches(0.04)
        tf.margin_right = Inches(0.04)
        tf.margin_top = Inches(0.01)
        tf.margin_bottom = Inches(0.01)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        r.font.name = "Consolas"
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = fill_rgb
    return arr


def build_presentation(output_path: Path) -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)

    # Slide Background
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = BG_SLIDE

    # Top Title Banner
    banner = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95)
    )
    banner.fill.solid()
    banner.fill.fore_color.rgb = NAVY_DARK
    banner.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.45), Inches(0.1), Inches(9.5), Inches(0.75))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    p1 = tf_t.paragraphs[0]
    r1 = p1.add_run()
    r1.text = 'Smart Home "Hometown / Away Mode" Intrusion Alarm'
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(22)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf_t.add_paragraph()
    r2 = p2.add_run()
    r2.text = "System Architecture & Hardware Block Diagram (Arduino Uno / ATmega328P)"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0x93, 0xC5, 0xFD)

    # Top-right Badge
    badge = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.35), Inches(0.22), Inches(2.55), Inches(0.5)
    )
    badge.fill.solid()
    badge.fill.fore_color.rgb = TEAL_DARK
    badge.line.color.rgb = WHITE
    badge.line.width = Pt(1.0)
    tf_b = badge.text_frame
    tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
    pb = tf_b.paragraphs[0]
    pb.alignment = PP_ALIGN.CENTER
    rb = pb.add_run()
    rb.text = "Wokwi / Tinkercad Ready"
    rb.font.name = "Segoe UI"
    rb.font.size = Pt(11)
    rb.font.bold = True
    rb.font.color.rgb = WHITE

    # ------------------------------------------------------------------
    # TOP ROW: Power Supply (centered above Controller)
    # ------------------------------------------------------------------
    add_box(
        slide,
        left=Inches(4.75), top=Inches(1.18), width=Inches(3.83), height=Inches(1.05),
        fill_rgb=AMBER_LIGHT, border_rgb=AMBER_DARK,
        header_rgb=AMBER_DARK,
        title="POWER SUPPLY SUBSYSTEM",
        body_lines=[
            ("• 5V DC USB / 7–12V VIN Barrel Jack + Onboard 5V LDO", False, 10, SLATE_TEXT),
            ("• Regulated 5V & Common GND Rails to MCU & Sensors", False, 10, SLATE_TEXT),
        ],
    )

    # Power -> Controller downward arrow
    add_arrow(
        slide, MSO_SHAPE.DOWN_ARROW,
        left=Inches(6.51), top=Inches(2.30), width=Inches(0.32), height=Inches(0.62),
        fill_rgb=AMBER_DARK,
        label="5V DC / GND", label_pos=(Inches(6.92), Inches(2.46), Inches(1.15), Inches(0.28)),
    )

    # ------------------------------------------------------------------
    # LEFT COLUMN: Inputs (Mode Control + Entry Detection Sensors)
    # ------------------------------------------------------------------
    # Block 1: Mode Control & Reset Inputs
    add_box(
        slide,
        left=Inches(0.45), top=Inches(1.65), width=Inches(3.45), height=Inches(1.95),
        fill_rgb=TEAL_LIGHT, border_rgb=TEAL_DARK,
        header_rgb=TEAL_DARK,
        title="MODE CONTROL & ACK INPUTS",
        body_lines=[
            ("Home / Hometown Away Switch", True, 11, TEAL_DARK),
            ("• Slide switch (D2, INPUT_PULLUP)", False, 9.8, SLATE_TEXT),
            ("• LOW = Armed (Away) | HIGH = Home", False, 9.8, SLATE_TEXT),
            ("Manual Reset / Ack Pushbutton", True, 11, TEAL_DARK),
            ("• Tactile button (D5, INPUT_PULLUP)", False, 9.8, SLATE_TEXT),
            ("• Silences latched siren while armed", False, 9.8, SLATE_TEXT),
        ],
    )

    # Block 2: Entry Detection Inputs
    add_box(
        slide,
        left=Inches(0.45), top=Inches(4.15), width=Inches(3.45), height=Inches(2.15),
        fill_rgb=BLUE_LIGHT, border_rgb=NAVY_MID,
        header_rgb=NAVY_MID,
        title="ENTRY DETECTION INPUTS",
        body_lines=[
            ("PIR Motion Sensor (Entrance)", True, 11, NAVY_MID),
            ("• Passive Infrared detector -> Pin D3", False, 9.8, SLATE_TEXT),
            ("• Outputs HIGH on human movement", False, 9.8, SLATE_TEXT),
            ("Magnetic Door Reed Switch", True, 11, NAVY_MID),
            ("• Door contact switch -> Pin D4", False, 9.8, SLATE_TEXT),
            ("• Active LOW when door opens (breach)", False, 9.8, SLATE_TEXT),
        ],
    )

    # Arrows: Left Inputs -> Center Controller
    add_arrow(
        slide, MSO_SHAPE.RIGHT_ARROW,
        left=Inches(3.98), top=Inches(2.95), width=Inches(0.72), height=Inches(0.32),
        fill_rgb=TEAL_DARK,
        label="D2, D5", label_pos=(Inches(3.96), Inches(2.60), Inches(0.76), Inches(0.28)),
    )
    add_arrow(
        slide, MSO_SHAPE.RIGHT_ARROW,
        left=Inches(3.98), top=Inches(4.78), width=Inches(0.72), height=Inches(0.32),
        fill_rgb=NAVY_MID,
        label="D3, D4", label_pos=(Inches(3.96), Inches(5.16), Inches(0.76), Inches(0.28)),
    )

    # ------------------------------------------------------------------
    # CENTER COLUMN: Central Controller (Arduino Uno / ATmega328P)
    # ------------------------------------------------------------------
    add_box(
        slide,
        left=Inches(4.75), top=Inches(2.98), width=Inches(3.83), height=Inches(3.12),
        fill_rgb=WHITE, border_rgb=NAVY_DARK,
        header_rgb=NAVY_DARK,
        title="CENTRAL CONTROLLER (ARDUINO UNO)",
        body_lines=[
            ("ATmega328P (8-bit AVR @ 16 MHz)", True, 11.5, NAVY_DARK),
            ("• 32 KB Flash | 2 KB SRAM | 1 KB EEPROM", False, 10, SLATE_TEXT),
            ("• Debounced Mode State Machine:", True, 10.2, TEAL_DARK),
            ("   HOME (Bypass) vs. HOMETOWN/AWAY (Armed)", False, 9.6, SLATE_TEXT),
            ("• Non-Blocking millis() Scheduler:", True, 10.2, NAVY_MID),
            ("   Drives 200 ms LED blink & 250 ms siren", False, 9.6, SLATE_TEXT),
            ("• Intrusion Alarm Latching:", True, 10.2, RED_DARK),
            ("   Holds alert until Reset (D5) or Disarm (D2)", False, 9.6, SLATE_TEXT),
        ],
    )

    # ------------------------------------------------------------------
    # RIGHT COLUMN: Alert & Output Actuators + Serial Monitor Log
    # ------------------------------------------------------------------
    # Block 1: Visual & Audio Alarm Actuators
    add_box(
        slide,
        left=Inches(9.43), top=Inches(1.65), width=Inches(3.45), height=Inches(2.65),
        fill_rgb=RED_LIGHT, border_rgb=RED_DARK,
        header_rgb=RED_DARK,
        title="ALERT & OUTPUT ACTUATORS",
        body_lines=[
            ("Piezo Buzzer (Pin D8)", True, 11, RED_DARK),
            ("• Modulated 880 / 1320 Hz two-tone siren", False, 9.8, SLATE_TEXT),
            ("Flashing Alert LED (Red, Pin D7)", True, 11, RED_DARK),
            ("• 220 Ω current-limiting resistor; 200 ms flash", False, 9.8, SLATE_TEXT),
            ("Armed Status LED (Green, Pin D6)", True, 11, GREEN_DARK),
            ("• 220 Ω resistor; Solid ON in Away Mode", False, 9.8, SLATE_TEXT),
        ],
    )

    # Block 2: Serial Monitor Telemetry Log
    add_box(
        slide,
        left=Inches(9.43), top=Inches(4.60), width=Inches(3.45), height=Inches(1.70),
        fill_rgb=PURPLE_LIGHT, border_rgb=PURPLE_DARK,
        header_rgb=PURPLE_DARK,
        title="SERIAL MONITOR TELEMETRY LOG",
        body_lines=[
            ("USB-UART Bridge (D0 RX / D1 TX)", True, 11, PURPLE_DARK),
            ("• 9600 bps real-time timestamped logs", False, 9.8, SLATE_TEXT),
            ("• Logs [MODE], [INTRUSION], [ALARM], [RESET]", False, 9.8, SLATE_TEXT),
            ("• Identifies exact sensor breach (PIR / Door)", False, 9.8, SLATE_TEXT),
        ],
    )

    # Arrows: Center Controller -> Right Outputs
    add_arrow(
        slide, MSO_SHAPE.RIGHT_ARROW,
        left=Inches(8.64), top=Inches(3.42), width=Inches(0.72), height=Inches(0.32),
        fill_rgb=RED_DARK,
        label="D6, D7, D8", label_pos=(Inches(8.56), Inches(3.07), Inches(0.88), Inches(0.28)),
    )
    add_arrow(
        slide, MSO_SHAPE.RIGHT_ARROW,
        left=Inches(8.64), top=Inches(5.12), width=Inches(0.72), height=Inches(0.32),
        fill_rgb=PURPLE_DARK,
        label="UART 9600", label_pos=(Inches(8.56), Inches(5.50), Inches(0.88), Inches(0.28)),
    )

    # ------------------------------------------------------------------
    # Legend / Signal Flow Summary Strip
    # ------------------------------------------------------------------
    legend = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.45), Inches(6.48), Inches(12.43), Inches(0.36)
    )
    legend.fill.solid()
    legend.fill.fore_color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    legend.line.color.rgb = BORDER_GRAY
    legend.line.width = Pt(1.0)
    if legend.adjustments:
        legend.adjustments[0] = 0.2
    tf_l = legend.text_frame
    tf_l.vertical_anchor = MSO_ANCHOR.MIDDLE
    pl = tf_l.paragraphs[0]
    pl.alignment = PP_ALIGN.CENTER
    rl = pl.add_run()
    rl.text = (
        "Signal Flow:  [Mode Switch (D2) = Away]  +  [PIR Motion (D3) OR Door Reed (D4)]  "
        "==>  ATmega328P Latches Alarm  ==>  [Siren (D8) + Alert LED (D7) + Serial Log]  "
        "until Reset (D5) or Home Disarm (D2)"
    )
    rl.font.name = "Segoe UI"
    rl.font.size = Pt(9.8)
    rl.font.bold = True
    rl.font.color.rgb = NAVY_DARK

    # ------------------------------------------------------------------
    # Footer / Student Credit Bar
    # ------------------------------------------------------------------
    footer = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.02), Inches(13.333), Inches(0.48)
    )
    footer.fill.solid()
    footer.fill.fore_color.rgb = NAVY_DARK
    footer.line.fill.background()
    tf_f = footer.text_frame
    tf_f.vertical_anchor = MSO_ANCHOR.MIDDLE
    pf = tf_f.paragraphs[0]
    pf.alignment = PP_ALIGN.CENTER
    rf = pf.add_run()
    rf.text = (
        "Abishek.JS | 250801009 | Dept. of ECE, Rajalakshmi Engineering College | "
        "abishek.js.2025.ece@rajalakshmi.edu.in"
    )
    rf.font.name = "Segoe UI"
    rf.font.size = Pt(10.5)
    rf.font.color.rgb = WHITE

    prs.save(str(output_path))
    print(f"Generated PowerPoint diagram: {output_path}")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "smart_home_block_diagram.pptx"
    build_presentation(out)
