/*
 * ============================================================================
 * Project      : 8051 Timer 1 1-Second Delay & Port 1 Blinking
 * Target MCU   : AT89C51 / AT89S52 (8051 Architecture)
 * Compiler     : Keil C51 / SDCC compatible
 * Crystal Freq : 11.0592 MHz
 * ----------------------------------------------------------------------------
 * Author       : Abishek.JS
 * Roll No      : 250801009
 * Department   : Electronics and Communication Engineering
 * College      : Rajalakshmi Engineering College
 * Email        : abishek.js.2025.ece@rajalakshmi.edu.in
 * ============================================================================
 *
 * Timer 1 Reload Calculation (XTAL = 11.0592 MHz, 12-clock mode):
 *   1. Machine cycle frequency = XTAL / 12 = 11,059,200 / 12 = 921,600 Hz
 *   2. Machine cycle period    = 1 / 921,600 s = 1.085069 us
 *   3. Counts for 50 ms delay  = 50 ms / 1.085069 us = 0.05 * 921,600 = 46,080
 *   4. Timer 1 Mode 1 (16-bit) rolls over at 65,536 (0x10000):
 *        Reload Value = 65,536 - 46,080 = 19,456 = 0x4C00
 *        TH1 = 0x4C (high byte)
 *        TL1 = 0x00 (low byte)
 *   5. Total 1-second delay:
 *        20 iterations * 50 ms = 1,000 ms = 1.0 s
 * ============================================================================
 */

#ifdef __SDCC
    #include <8051.h>
#else
    #include <reg51.h>
#endif

/* Function Prototypes */
void timer1_delay_50ms(void);
void delay_1s(void);

/*
 * Configures Timer 1 in Mode 1 (16-bit timer) and generates an exact 50 ms
 * hardware delay at 11.0592 MHz by polling the TF1 overflow flag.
 */
void timer1_delay_50ms(void)
{
    TMOD &= 0x0F;   /* Clear upper nibble (Timer 1 bits) while preserving Timer 0 */
    TMOD |= 0x10;   /* Set M1=0, M0=1 for Timer 1 in Mode 1 (16-bit timer mode)  */

    TH1 = 0x4C;     /* Load high byte of 19,456 (0x4C00) for 50 ms overflow      */
    TL1 = 0x00;     /* Load low byte of 19,456 (0x4C00)                          */

    TF1 = 0;        /* Ensure Timer 1 overflow flag is cleared before starting   */
    TR1 = 1;        /* Start Timer 1                                             */

    while (TF1 == 0); /* Wait until Timer 1 overflows (0xFFFF -> 0x0000)         */

    TR1 = 0;        /* Stop Timer 1                                              */
    TF1 = 0;        /* Clear Timer 1 overflow flag for next cycle                */
}

/*
 * Generates a 1-second (1000 ms) delay by repeating the 50 ms Timer 1 delay
 * 20 times.
 */
void delay_1s(void)
{
    unsigned char i;
    for (i = 0; i < 20; i++)
    {
        timer1_delay_50ms();
    }
}

void main(void)
{
    P1 = 0x00;      /* Initialize all Port 1 pins LOW (known starting state)     */

    while (1)
    {
        delay_1s(); /* Wait 1 second using Timer 1                               */
        P1 = ~P1;   /* Complement (toggle) all 8 pins of Port 1                  */
    }
}
