from de2_core import *

c.module(7, "Microcontroller architecture and peripherals", "Microcontrollers", "ATmega328P Datasheet", r"""
Describe the inside of a microcontroller such as the ATmega328P
Set up pins as inputs and outputs, and change single bits
Compute port values, masks and pull-up currents
Compare common microcontrollers
""", r"""
Set bit n :: \mathrm{PORT}\ |\!=\ (1\ll n)
Clear bit n :: \mathrm{PORT}\ \&\!=\ \sim(1\ll n)
Toggle bit n :: \mathrm{PORT}\ \wedge\!=\ (1\ll n)
Test bit n :: \mathrm{PIN}\ \&\ (1\ll n)
Instruction time of an AVR :: t=\frac{\text{clocks}}{f_{CPU}}
Total pin current :: I_{total}=\sum I_{pin}\le I_{max}
Pull-up current :: I=\frac{V_{CC}}{R_{pu}}
Low voltage at a pin with a pull-up :: V_{IL}=V_{CC}\,\frac{R_{sw}}{R_{sw}+R_{pu}}
""", r"""
A **microcontroller (MCU)** is a small computer on one chip: CPU, flash, RAM, ports, timers, ADC and serial ports. It costs little, uses little power, and does one job inside a product.

# 7.1 The ATmega328P (Arduino Uno)
!mcu | Main blocks of the ATmega328P. | 560
| Part | Size
| CPU | 8-bit AVR, RISC, Harvard, 32 registers
| Flash (program) | 32 KB
| SRAM (data) | 2 KB
| EEPROM (settings) | 1 KB
| Clock | up to 20 MHz (16 MHz on the Uno)
| I/O pins | 23, in ports B, C and D
| Timers | two of 8 bits, one of 16 bits
| ADC | 10 bits, 6 to 8 channels
| Serial | USART, SPI, I²C (called TWI)
Most AVR instructions take **one clock**.
@Instruction time of an AVR

# 7.2 Digital pins
Each port has three registers:
| Register | Writing | Reading
| DDRx | 1 = output, 0 = input | the direction
| PORTx | output level; for an input, 1 turns on the **pull-up** | the last value written
| PINx | 1 toggles the output | the level at the pin
A pin can give or take about **20 mA** (40 mA is the absolute limit), and the whole chip about 200 mA.
@Total pin current
Inputs must never float. The internal pull-up is 20 to 50 kΩ.
@Pull-up current
@Low voltage at a pin with a pull-up
where: R_{sw} = resistance of the closed switch and its wires

# 7.3 Changing one bit
Never write a whole port when only one pin must change. Use a **mask**.
@Set bit n
@Clear bit n
@Toggle bit n
@Test bit n
ex: masks
PORTB = 0010 1100. Set bit 0 and clear bit 3.
$ 0010\,1100\ |\ 0000\,0001&=0010\,1101
$ 0010\,1101\ \&\ 1111\,0111&=0010\,0101
ans: PORTB = 25H

# 7.4 A first program in C
1. DDRB |= (1 << 5); (pin 13 of the Uno is PB5, an output)
2. while (1) { PINB = (1 << 5); _delay_ms(500); } (toggles the LED each half second)
In the Arduino language this is pinMode, digitalWrite and delay. The register form is faster and shows what the hardware really does.
**Reading a key.** A key from PD2 to ground, with the internal pull-up:
1. DDRD &= ~(1 << 2); (input)
2. PORTD |= (1 << 2); (pull-up on)
3. if (!(PIND & (1 << 2))) { … } (true while the key is pressed, because pressed = 0)
Read it again after 10 to 20 ms, to be sure that it is not a bounce.
Variables that an ISR changes must be declared **volatile**.

# 7.5 Clock, reset and watchdog
- **Clock**: crystal (exact) or internal RC (about 10% before calibration, no parts).
- **Reset**: at power-on, from the pin, on low voltage (**brown-out**), or from the watchdog.
- **Watchdog timer**: resets the chip if the program does not clear it in time. It rescues a system that hangs.
- **Interrupts** of the AVR have fixed vectors at the start of the flash. The lower address has the higher priority. sei() turns interrupts on, and cli() turns them off.
- **Fuses** choose the clock and other settings. A **bootloader** lets the chip be programmed through the serial port.

# 7.6 Which MCU?
| MCU | CPU | Notes
| ATmega328P | 8-bit, 20 MHz | easy to learn, 5 V
| 8051 family | 8-bit | old and still common; 12 clocks per machine cycle in the original
| PIC16 | 8-bit | cheap, few instructions
| STM32 | 32-bit ARM Cortex-M | industry, motor control
| ESP32 | 32-bit, two cores, 240 MHz | Wi-Fi and Bluetooth, 3.3 V
| RP2040 | 32-bit, two cores, 133 MHz | programmable I/O
A **3.3 V** chip may be damaged by 5 V signals. Use a level shifter.

tip: Key ideas
- DDR: direction. PORT: output or pull-up. PIN: read.
- OR sets, AND NOT clears, XOR toggles.
- 20 mA for each pin is a safe limit.
- The watchdog rescues a program that hangs.

trap:
- Writing PORTB = 1 when the other pins must not change.
- Driving a motor directly from a pin.
- Leaving inputs open.
- Connecting 5 V signals to a 3.3 V chip.
""", r"""
Where does an ATmega328P keep the program? :: Flash :: SRAM :: EEPROM :: Registers :: 32 KB.
Which memory of an AVR loses its data at power-off? :: SRAM :: Flash :: EEPROM :: Fuses :: It holds the variables and the stack.
Settings that must survive power-off are best kept in :: EEPROM :: SRAM :: the stack :: general registers :: 1 KB in the ATmega328P.
Which register sets the direction of the pins of port B? :: DDRB :: PORTB :: PINB :: TCCR0B :: 1 is output.
Which register is read to find the level at the pins of port D? :: PIND :: PORTD :: DDRD :: UDR0 :: PORTD gives the last value written.
A pin is an input and its PORT bit is 1. This :: turns on the pull-up resistor :: makes the output high :: damages the pin :: resets the timer :: About 20 to 50 kΩ.
Which operation clears bit 3 without changing the other bits? :: PORTB &= ~(1 << 3) :: PORTB |= (1 << 3) :: PORTB = 0 :: PORTB ^= 3 :: AND with 0 only in that place.
Which operation toggles bit 5? :: PORTB ^= (1 << 5) :: PORTB |= (1 << 5) :: PORTB &= (1 << 5) :: PORTB = 5 :: XOR with 1.
Which timer resets a system whose program hangs? :: Watchdog timer :: Timer 1 :: Baud-rate timer :: Real-time clock :: The program must clear it regularly.
A reset caused by low supply voltage is a :: brown-out reset :: watchdog reset :: power-on reset :: software reset :: It prevents wrong operation at low voltage.
The CPU of the ATmega328P is :: 8-bit RISC with Harvard architecture :: 16-bit CISC :: 32-bit ARM :: 4-bit Von Neumann :: AVR.
A variable that is changed in an ISR must be declared :: volatile :: static only :: const :: register :: So that the compiler always reads it from memory.
Which chip has Wi-Fi on board? :: ESP32 :: ATmega328P :: 8051 :: PIC16F84 :: And Bluetooth.
Why should an unused input not be left open? :: It can pick up noise and draw extra current :: It gives 5 V :: It stops the clock :: It erases the flash :: Use a pull-up or make it an output.
A small program that loads new code through the serial port is the :: bootloader :: linker :: watchdog :: fuse :: The Arduino Uno has one.
How long does a one-clock instruction take at 16 MHz? :: 62.5 ns :: 16 ns :: 1 μs :: 6.25 ns :: 1/16 MHz.
""")
@c.t(7)
def maskq(r):
    p, n, o = r.randrange(256), r.randrange(8), r.choice(["|=", "&= ~", "^="]); f = {"|=": p | 1 << n, "&= ~": p & ~(1 << n), "^=": p ^ 1 << n}; return B("PORTB holds ‹bn(p)›. What does it hold after PORTB ‹o›(1 << ‹n›)?", f[o], [p | 1 << n, p & ~(1 << n), p ^ 1 << n, p ^ 1 << (n + 1) % 8, p | n], 8, "The mask is ‹bn(1<<n)›. This operation ‹{'|=':'sets','&= ~':'clears','^=':'toggles'}[o]› bit ‹n›: ‹ANS›.")
@c.t(7)
def ddr(r):
    O = sorted(r.sample(range(8), r.choice([2, 3, 4]))); v = sum(1 << i for i in O); return H("Pins ‹', '.join(f'PD{i}' for i in O)› must be outputs and the others inputs. Which value goes to DDRD?", v, [~v & 255, int(bn(v)[::-1], 2), v >> 1], 2, "1 means output: ‹bn(v)› = ‹ANS›.")
@c.t(7)
def avrt(r):
    k, f = r.choice([1, 2, 3, 4, 10, 50, 200]), r.choice([1, 8, 12, 16, 20]); return N(r"How long do ‹k› clocks take in an AVR at ‹f› MHz?", k / f * 1e3, [f / k * 1e3 if k != f else 2e3, k * f, k / f * 100, k / f * 12e3], "ns", r"\(\frac{‹k›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(7)
def m51(r):
    f, k = r.choice([11.0592, 12, 16, 24]), r.choice([1, 2, 4]); return N(r"A classic 8051 uses 12 clocks for a machine cycle. How long does an instruction of ‹k› machine cycle‹'' if k==1 else 's'› take at \(‹f›\) MHz?", 12 * k / f, [k / f, 12 / f if k > 1 else 24 / f, f / 12 / k, 6 * k / f], r"\mu s", r"\(\frac{12(‹k›)}{‹f›\times10^6}=\)‹ANS›.")
@c.t(7)
def pinc(r):
    n, i, m = r.choice([4, 6, 8, 10, 12]), r.choice([5, 10, 15, 20]), 200; return N(r"‹n› LEDs take ‹i› mA each from the pins of a microcontroller whose total limit is ‹m› mA. What part of the limit is used?", n * i / m * 100, [i / m * 100, n * i / m * 50, n * i, m / (n * i) * 100 if n * i != m else 25], r"\%", r"\(\frac{‹n›(‹i›)}{‹m›}\times100=\)‹ANS›." + "‹' This is above the limit, so use transistors.' if n*i>m else ''›")
@c.t(7)
def pullc(r):
    V, R = r.choice([3.3, 5]), r.choice([4.7, 10, 20, 35, 47, 50]); return N(r"A key connects an input to ground. The pull-up is \(‹R›\ \mathrm{k\Omega}\) and \(V_{CC}=‹V›\) V. Find the current while the key is pressed.", V / R * 1e3, [V * R, R / V * 100, V / R * 100, V / R * 2e3], r"\mu A", r"\(\frac{‹V›}{‹R›\times10^3}=\)‹ANS›.")
@c.t(7)
def ledon(r):
    P_ = sorted(r.sample(range(8), 3)); v = sum(1 << i for i in P_); k = r.random() < .5; return H("Eight LEDs on port D are connected ‹'from the pins to ground' if k else 'from 5 V to the pins'›, each with a resistor. Which value lights only the LEDs of bits ‹', '.join(map(str,P_))›?", v if k else ~v & 255, [~v & 255 if k else v, int(bn(v)[::-1], 2), v ^ 0xF0], 2, "An LED ‹'to ground lights with 1' if k else 'to 5 V lights with 0'›: ‹bn(v if k else ~v&255)› = ‹ANS›.")
@c.t(7)
def tstb(r):
    p, n = r.randrange(256), r.randrange(8); b = p >> n & 1; a = f"{hx(1 << n, 2)}, so the bit is 1" if b else "00H, so the bit is 0"; return Mc("PIND reads ‹bn(p)›. What is PIND & (1 << ‹n›)?", [a, "00H, so the bit is 0" if b else f"{hx(1 << n, 2)}, so the bit is 1", "FFH", f"{hx(p | 1 << n if p | 1 << n not in (1 << n, 255) else 0x5A, 2)}"], "The mask ‹bn(1<<n)› keeps only bit ‹n›, which is ‹b›.")
c.cases(7, "Which part of a microcontroller is meant: {}?", {"Watchdog timer": "it resets the chip when the program hangs", "EEPROM": "it keeps calibration data without power", "SRAM": "it holds the variables and the stack", "Flash": "it holds the program", "Brown-out detector": "it resets the chip when the supply is too low", "ADC": "it changes a sensor voltage to a number"}, "It is the {k}.")

# ---------------------------------------------------------------- M8
c.module(8, "Timers, ADC and serial buses: UART, SPI, I²C", "Timers, ADC, serial", "ATmega328P Datasheet", r"""
Set a timer for a wanted time, frequency or PWM duty cycle
Turn ADC readings into volts and back
Compute baud rates, frame times and errors
Choose between UART, SPI and I²C
""", r"""
Timer tick :: t_{tick}=\frac{P}{f_{CPU}}
Overflow time :: t_{ov}=\frac{2^{n}\,P}{f_{CPU}}
Compare value (CTC) for an interrupt rate :: OCR=\frac{f_{CPU}}{P\,f_{int}}-1
Fast PWM frequency :: f_{PWM}=\frac{f_{CPU}}{256\,P}
PWM duty cycle and average :: D=\frac{OCR+1}{256},\qquad V_{avg}=D\,V_{CC}
ADC result :: \mathrm{ADC}=\left\lfloor\frac{V_{in}\,2^{n}}{V_{ref}}\right\rfloor
ADC step :: \Delta V=\frac{V_{ref}}{2^{n}}
Voltage from a reading :: V_{in}\approx\mathrm{ADC}\times\frac{V_{ref}}{2^{n}}
Conversion time of the AVR ADC :: t_{conv}=\frac{13\,P_{ADC}}{f_{CPU}}
Baud register :: UBRR=\frac{f_{CPU}}{16\,\mathrm{baud}}-1
Frame time :: t=\frac{\text{bits per frame}}{\text{baud}}
SPI clock :: f_{SCK}=\frac{f_{CPU}}{\text{divider}}
I²C clock (AVR) :: f_{SCL}=\frac{f_{CPU}}{16+2\,TWBR\,P}
""", r"""
Peripherals work beside the CPU. Set them up once, and they count, measure and send by themselves.

# 8.1 Timers and counters
A timer is a counter that is driven by the CPU clock, divided by a **prescaler**.
@Timer tick
where: P = prescaler (1, 8, 64, 256 or 1024)
@Overflow time
where: n = bits of the timer, 8 or 16
In **CTC** mode (clear timer on compare), the timer starts again at a value that you choose.
@Compare value (CTC) for an interrupt rate
ex: one millisecond
16 MHz, prescaler 64, 1000 interrupts per second.
$ OCR&=\frac{16\times10^6}{64(1000)}-1=249
ans: 249, which fits in 8 bits
Round OCR to a whole number. If it is larger than the timer can hold, use a larger prescaler.
**Input capture** stores the time of an outside edge. It measures frequency and pulse width.

# 8.2 PWM
**Pulse-width modulation** switches a pin fast. The average follows the duty cycle. It dims LEDs and sets the speed of motors.
!pwm | PWM: the timer counts up, and the output is high until it reaches OCR. | 560
@Fast PWM frequency
@PWM duty cycle and average
Hobby **servos** need a pulse of 1 to 2 ms, 50 times a second.

# 8.3 ADC
@ADC step
@ADC result
@Voltage from a reading
ex: reading a sensor
A 10-bit ADC with a reference of 5 V gives 410.
$ V&=410\left(\frac{5}{1024}\right)=2.002\ \mathrm V
ans: 2.0 V
The AVR has a **successive-approximation** ADC. It takes 13 ADC clocks, and that clock should be 50 to 200 kHz for full accuracy.
@Conversion time of the AVR ADC
Sample at more than **twice** the highest frequency of the signal (Nyquist), with a low-pass filter in front.

# 8.4 UART
**Asynchronous**: no clock line. Both sides agree on the **baud rate**. A frame (8N1) has 1 start bit (0), 8 data bits with the lowest first, no parity, and 1 stop bit (1): **10 bits** in all.
!uart | One UART frame, 8N1. | 580
@Frame time
@Baud register
Round it, and check the error. It should be less than about 2%.
ex: 9600 baud at 16 MHz
$ UBRR&=\frac{16\times10^6}{16(9600)}-1=103.2\approx103
$ \text{real baud}&=\frac{16\times10^6}{16(104)}=9615
ans: 103, with an error of 0.16%
**RS-232** uses ± voltages (−3 to −15 V for 1), so it needs a converter (MAX232). **RS-485** is differential, for long lines and many devices.

# 8.5 SPI and I²C
| | UART | SPI | I²C
| Wires | TX, RX | MOSI, MISO, SCK and one SS for each slave | SDA, SCL
| Clock | none | from the master | from the master
| Duplex | full | full | half
| Speed | to about 1 Mbps | tens of Mbps | 100 k, 400 k, 1 M, 3.4 Mbps
| Devices | 2 | one select line for each | up to 112 with 7-bit addresses
| Use | PC, GPS, modules | displays, SD cards, fast ADC | sensors, clock, EEPROM
@SPI clock
**SPI** has four modes, from clock polarity (CPOL) and phase (CPHA).
**I²C** lines are open-drain and need **pull-ups** (often 4.7 kΩ). A transfer: START, 7-bit address with R/W, ACK, data bytes each with ACK, STOP. Each byte takes **9 clocks**.
@I²C clock (AVR)
where: TWBR = bit-rate register ; P = its prescaler (1, 4, 16 or 64)
**CAN** is a two-wire differential bus with priorities, used in vehicles.

tip: Key ideas
- OCR has a −1, because counting starts from 0.
- 10-bit ADC: 1024 steps, readings 0 to 1023.
- 8N1 frame: 10 bits.
- SPI is fast, I²C saves wires, UART joins two devices.

trap:
- Forgetting the prescaler.
- Using a compare value above 255 in an 8-bit timer.
- Leaving out the I²C pull-ups.
- Counting only 8 bits in a UART frame.
""".replace("| | UART", "| &nbsp; | UART"), r"""
What divides the CPU clock before a timer? :: Prescaler :: Comparator :: Multiplexer :: Watchdog :: 1, 8, 64, 256 or 1024.
Which timer mode restarts at a chosen value? :: CTC :: Normal mode :: Input capture :: Free running ADC :: Clear timer on compare match.
PWM changes the average voltage by changing the :: duty cycle :: supply :: frequency only :: resistor :: The on-time divided by the period.
Which feature measures the width of an outside pulse? :: Input capture :: PWM :: Watchdog :: Fuse :: It stores the counter value at an edge.
The ADC of the ATmega328P works by :: successive approximation :: dual slope :: flash conversion :: delta modulation :: It takes 13 ADC clocks.
A 10-bit ADC gives readings from :: 0 to 1023 :: 1 to 1024 :: 0 to 255 :: 0 to 4095 :: 1024 steps.
The start bit of a UART frame is :: 0 :: 1 :: the parity bit :: high impedance :: The idle line is 1.
Which bit is sent first by a UART? :: The start bit, then the lowest data bit :: The highest data bit :: The stop bit :: The parity bit :: LSB first.
How many lines does an I²C bus need, besides ground? :: 2 :: 1 :: 3 :: 4 :: SDA and SCL.
Why does I²C need pull-up resistors? :: Its outputs are open-drain :: To raise the speed of the CPU :: To make the supply :: To choose the address :: The devices can only pull the lines low.
Which serial bus uses a separate select line for each slave? :: SPI :: I²C :: UART :: CAN :: SS or CS.
Which serial bus is common in cars? :: CAN :: SPI :: RS-232 :: I²S :: Differential, with priorities.
Which bus is the fastest of these? :: SPI :: I²C standard mode :: UART at 115,200 baud :: 1-Wire :: Tens of Mbps.
In I²C, the receiver answers each byte with :: ACK :: a parity bit :: a stop bit :: a start bit :: The ninth clock.
UART has no clock line, so both sides must use the same :: baud rate :: address :: voltage reference :: prescaler :: Within about 2%.
A hobby servo is set by a pulse of about :: 1 to 2 ms :: 10 to 20 ms :: 1 to 2 μs :: 0.5 s :: Repeated each 20 ms.
A signal is sampled below twice its highest frequency. The result is :: aliasing :: quantization only :: debouncing :: overflow of the timer :: Nyquist.
RS-485 is better than RS-232 for long lines because it is :: differential :: slower :: single-ended :: wireless :: Noise that hits both wires is canceled.
""")
PS = [1, 8, 64, 256, 1024]
@c.t(8)
def ovf(r):
    f, P, n = r.choice([8, 16, 20]), r.choice(PS), r.choice([8, 16]); v = 2 ** n * P / f / 1e3; return N(r"A ‹n›-bit timer runs from a ‹f› MHz clock with a prescaler of ‹P›. How long until it overflows from 0?", v, [2 ** (24 - n) * P / f / 1e3, 2 ** n / f / 1e3 if P > 1 else v * 8, P / f / 1e3 * 100, v / 2], "ms", r"\(\frac{2^{‹n›}(‹P›)}{‹f›\times10^6}=\)‹ANS›.")
@c.t(8)
def ctc(r):
    f, P, fi = r.choice([(16, 64, 1000), (16, 256, 100), (16, 1024, 50), (8, 64, 500), (16, 8, 10000), (8, 8, 5000), (20, 64, 1250), (16, 256, 500), (16, 64, 2000), (8, 256, 125), (16, 1024, 125)]); x = f * 1e6 / P / fi; v = round(x) - 1; return I("A timer in CTC mode runs from ‹f› MHz with a prescaler of ‹P›. Find the compare value for ‹fi› interrupts per second.", v, [v + 1, round(v / 2), (v + 1) * 2 - 1], "", r"\(\frac{‹f›\times10^6}{‹P›(‹fi›)}-1=‹x-1›\), so ‹ANS›.")
@c.t(8)
def fpwm(r):
    f, P = r.choice([8, 16, 20]), r.choice([1, 8, 64, 256]); return N(r"Find the frequency of fast PWM from an 8-bit timer at ‹f› MHz with a prescaler of ‹P›.", f * 1e3 / 256 / P, [f * 1e3 / 510 / P, f * 1e3 / P, f * 1e3 / 256 if P > 1 else f * 1e3 / 1024, f * 1e3 / 1024 / P], "kHz", r"\(\frac{‹f›\times10^6}{256(‹P›)}=\)‹ANS›.")
@c.t(8)
def duty(r):
    o, V = r.choice([31, 63, 95, 127, 159, 191, 223]), r.choice([3.3, 5]); D = (o + 1) / 256; k = r.random() < .5; return N(r"An 8-bit fast PWM output has OCR = ‹o› and \(V_{CC}=‹V›\) V. Find its ‹'duty cycle' if k else 'average voltage'›.", D * 100 if k else D * V, [100 - D * 100 if D != .5 else 25, o / 10, D * 50] if k else [V - D * V if D != .5 else V, D, D * V / 2], r"\%" if k else "V", r"\(D=\frac{‹o›+1}{256}=‹D›\). " + ("The answer is ‹ANS›." if k else r"\(‹D›(‹V›)=\)‹ANS›."))
@c.t(8)
def adcq(r):
    n, V = r.choice([8, 10, 10, 12]), r.choice([3.3, 5, 2.56, 1.1]); x = round(V * r.choice([.12, .25, .38, .5, .64, .81]), 2); v = int(x * 2 ** n / V); return I(r"A ‹n›-bit ADC has a reference of \(‹V›\) V. What does it read for \(‹x›\) V?", v, [int(x * 2 ** n / 5) if V != 5 else v + 64, 2 ** n - v, v // 2], "", r"\(\frac{‹x›(‹2**n›)}{‹V›}=‹x*2**n/V›\). The ADC drops the fraction: ‹ANS›.")
@c.t(8)
def adcv(r):
    n, V = r.choice([(10, 5), (10, 3.3), (12, 3.3), (8, 5), (12, 5)]); d = r.randrange(2 ** n // 8, 2 ** n - 1); return N(r"A ‹n›-bit ADC with a reference of \(‹V›\) V reads ‹d›. Find the input voltage.", d * V / 2 ** n, [V - d * V / 2 ** n, d * V / 2 ** (n + 1), d / 2 ** n, d * V / 2 ** (n - 1)], "V", r"\(‹d›\left(\frac{‹V›}{‹2**n›}\right)=\)‹ANS›.")
@c.t(8)
def adct(r):
    f, P = r.choice([(16, 128), (16, 64), (8, 64), (8, 32), (20, 128)]); return N(r"The ADC of an AVR takes 13 ADC clocks. The CPU runs at ‹f› MHz and the ADC prescaler is ‹P›. Find the conversion time.", 13 * P / f, [P / f, 13 / f, 10 * P / f, f * 1e3 / P], r"\mu s", r"\(\frac{13(‹P›)}{‹f›\times10^6}=\)‹ANS›.")
@c.t(8)
def ubrr(r):
    f, b = r.choice([8, 12, 16, 20]), r.choice([2400, 4800, 9600, 19200, 38400]); x = f * 1e6 / 16 / b; v = round(x) - 1; k = r.random() < .6; e = (f * 1e6 / 16 / (v + 1) / b - 1) * 100
    if not k and abs(e) < .02: k = True
    return I("Find UBRR for ‹b› baud at ‹f› MHz (normal speed).", v, [v + 1, round(f * 1e6 / 8 / b) - 1, round(x / 2)], "", r"\(\frac{‹f›\times10^6}{16(‹b›)}-1=‹x-1›\), so ‹ANS›.") if k else N(r"UBRR = ‹v› is used for ‹b› baud at ‹f› MHz. Find the size of the error in the baud rate.", abs(e), [abs(e) * 2, abs(e) / 2, abs(e) + 1, abs(e) * 10], r"\%", r"The real rate is \(\frac{‹f›\times10^6}{16(‹v›+1)}=‹f*1e6/16/(v+1)›\) baud. Compared with ‹b›, the error is ‹ANS›.", 3)
@c.t(8)
def frm(r):
    b, n, p = r.choice([1200, 2400, 9600, 19200, 57600, 115200]), r.choice([1, 10, 50, 100, 256]), r.random() < .3; k = 11 if p else 10; return N(r"How long does a UART need for ‹n› byte‹'' if n==1 else 's'› at ‹b› baud, with 8 data bits, ‹'one parity bit' if p else 'no parity'› and 1 stop bit?", n * k / b * 1e3, [n * 8 / b * 1e3, n * 9 / b * 1e3, n * k / b * 2e3, n / b * 1e3], "ms", r"A frame has ‹k› bits. \(\frac{‹n›(‹k›)}{‹b›}=\)‹ANS›.")
@c.t(8)
def twi(r):
    f, s, p = r.choice([(16, 100, 1), (16, 400, 1), (8, 100, 1), (16, 50, 1), (20, 100, 1), (12, 100, 1)]); v = round((f * 1e3 / s - 16) / 2); return I("An AVR runs at ‹f› MHz. Find TWBR for an I²C clock of ‹s› kHz with a prescaler of 1.", v, [round(f * 1e3 / s / 2), 2 * v, v + 16], "", r"\(TWBR=\frac{1}{2}\left(\frac{‹f›\times10^6}{‹s›\times10^3}-16\right)=\)‹ANS›.")
@c.t(8)
def i2ct(r):
    n, s = r.choice([1, 2, 4, 6, 14]), r.choice([100, 400]); b = 9 * (n + 1); return N(r"A master writes ‹n› data byte‹'' if n==1 else 's'› to an I²C device at ‹s› kHz. The address byte comes first and each byte has an ACK. Find the time, without START and STOP.", b / s * 1e3, [8 * (n + 1) / s * 1e3, 9 * n / s * 1e3, 10 * (n + 2) / s * 1e3, b / s * 100], r"\mu s", r"\((‹n›+1)\times9=‹b›\) clocks. \(\frac{‹b›}{‹s›\times10^3}=\)‹ANS›.")
c.cases(8, "Which interface fits best: {}?", {"SPI": "a fast color display close to the microcontroller|an SD card", "I²C": "five slow sensors that must share two wires", "UART": "a GPS module that sends text to one microcontroller", "CAN": "control units in a car, with noise and priorities", "RS-485": "a 500 m line with 20 devices in a factory"}, "The best fit is {k}.")

# ---------------------------------------------------------------- M9
c.module(9, "Embedded system design", "Embedded design", "Open course notes on embedded systems; ATmega328P Datasheet", r"""
Turn a need into requirements, a block diagram and a test plan
Estimate battery life with sleep modes
Check if a set of real-time tasks can meet its deadlines
Design the supply, and protect inputs and outputs
""", r"""
Average current with sleep :: I_{avg}=\frac{I_{on}t_{on}+I_{sleep}t_{sleep}}{t_{on}+t_{sleep}}
Battery life :: t=\frac{\text{capacity}\times\text{usable part}}{I_{avg}}
CPU utilization :: U=\sum\frac{C_i}{T_i}
Rate-monotonic limit :: U\le n\left(2^{1/n}-1\right)\to0.693
Dynamic power of CMOS :: P=C\,V^{2}f
Heat of a linear regulator :: P=(V_{in}-V_{out})\,I
Junction temperature :: T_J=T_A+P\,\theta_{JA}
Resistor divider for a 3.3 V input :: V_{out}=V_{in}\frac{R_2}{R_1+R_2}
Base resistor of a switch :: R_B=\frac{(V_{pin}-V_{BE})\,\beta}{k\,I_C}
""", r"""
An **embedded system** is a computer that is built into a product to do one job: a washing machine, a car alarm, a drone. It must be cheap, reliable, and often **real-time**.

# 9.1 From need to product
!vmodel | Design steps on the left, tests on the right. | 560
1. **Requirements**: what must it do? Give numbers: range, accuracy, time, cost, power, size.
2. **Architecture**: block diagram; what is done in hardware, and what in software.
3. **Choice of parts**: the MCU by its pins, memory, peripherals, supply, price and tools.
4. **Schematic and PCB**: decoupling capacitors (100 nF at each supply pin), short clock lines, ground plane.
5. **Firmware**: drivers, then modules, then the application.
6. **Test**: unit, integration, system, acceptance.
7. **Production and maintenance.**
Mistakes found late cost the most, so test early.

# 9.2 Software structures
| Structure | Good for
| Super loop | small systems
| Super loop with interrupts | most small products
| **State machine** | behavior in clear steps (traffic light, menu)
| **RTOS** | many tasks with deadlines (FreeRTOS on the ESP32)
**Hard real-time**: a missed deadline is a failure (airbag). **Soft real-time**: a late result is less useful (video).
In an RTOS, **tasks** have priorities, and a **scheduler** chooses which one runs. **Semaphores** and **queues** let tasks work together. A **mutex** protects something that is shared. Watch for **deadlock** and **priority inversion**.

# 9.3 Will the deadlines be met?
@CPU utilization
where: C_i = worst execution time of task i ; T_i = its period
Above 100% it is impossible. With **rate-monotonic** priorities (shortest period, highest priority), all deadlines are surely met below this limit:
@Rate-monotonic limit
where: n = number of tasks
ex: three tasks
C and T in ms: 1 in 10, 5 in 50, 20 in 100.
$ U&=\frac1{10}+\frac5{50}+\frac{20}{100}=0.4
$ 3(2^{1/3}-1)&=0.78
ans: 0.4 is below 0.78, so the tasks meet their deadlines

# 9.4 Power
@Dynamic power of CMOS
where: C = capacitance that switches ; f = clock frequency
So a lower voltage helps the most. Battery devices **sleep** nearly all the time.
@Average current with sleep
@Battery life
ex: a sensor node
It is awake 1 s with 20 mA and sleeps 59 s with 10 μA. The battery has 2000 mAh, of which 80% is usable.
$ I_{avg}&=\frac{20(1)+0.01(59)}{60}=0.3432\ \mathrm{mA}
$ t&=\frac{2000(0.8)}{0.3432}=4662\ \mathrm h
ans: about 194 days
**Linear regulators** are simple but turn the difference into heat. **Switching regulators** keep 80 to 95%.
@Heat of a linear regulator
@Junction temperature
where: T_A = air temperature ; \theta_{JA} = thermal resistance to the air (°C/W)

# 9.5 Interfaces
A 5 V signal into a 3.3 V pin:
@Resistor divider for a 3.3 V input
A load that needs more than 20 mA goes through a transistor.
@Base resistor of a switch
where: k = overdrive factor, 2 to 10, so that the transistor is surely saturated
Protect inputs from outside with a series resistor and clamp diodes, long lines with a **TVS diode**, and dangerous circuits with an **optocoupler**.

# 9.6 Tools for testing
| Tool | Shows
| Multimeter | supply, continuity
| Oscilloscope | shape and time of a signal
| Logic analyzer | many digital lines, decoded UART, SPI and I²C
| Debugger (JTAG, SWD, debugWIRE) | registers and variables, step by step
| Simulator | program without hardware

tip: Key ideas
- Put numbers in the requirements.
- Sleep time decides the battery life.
- U above 1 cannot work.
- 100 nF at every supply pin.

trap:
- Mixing μA and mA in the average.
- Using a linear regulator from 24 V to 5 V with a large current.
- Long delays in the main loop.
- Testing only the normal case.
""", r"""
An embedded system is best described as :: a computer built into a product for a certain job :: a very fast desktop computer :: any program :: a chip without software :: A washing machine controller, for example.
The first step of a design is to :: write requirements with numbers :: draw the PCB :: buy the parts :: write the code :: Later steps are checked against them.
A missed deadline is a failure in a :: hard real-time system :: soft real-time system :: batch system :: super loop only :: Such as an airbag.
Which structure suits a traffic light controller? :: State machine :: Sorting algorithm :: Cache :: Linker script :: It moves through clear steps.
What does the scheduler of an RTOS do? :: Chooses which task runs :: Makes the clock signal :: Erases the flash :: Measures the current :: By priority and time.
What protects a resource that two tasks share? :: Mutex :: Prescaler :: Pull-up :: Watchdog :: Mutual exclusion.
Two tasks wait for each other forever. This is :: deadlock :: overflow :: debouncing :: aliasing :: Take resources always in the same order.
In rate-monotonic scheduling, the highest priority goes to the task with the :: shortest period :: longest period :: longest execution time :: largest memory :: It must run most often.
Which part goes close to each supply pin of a chip? :: A 100 nF decoupling capacitor :: A 1 MΩ resistor :: An LED :: A crystal :: It gives the fast current pulses.
Which change lowers CMOS power the most? :: Lower supply voltage :: Lower temperature :: More flash :: Longer program :: The power goes with V².
Which tool decodes SPI and I²C lines? :: Logic analyzer :: Multimeter :: Function generator :: Megger :: It records many digital lines.
Which part isolates a microcontroller from mains circuits? :: Optocoupler :: Pull-up resistor :: Crystal :: Zener only :: Light carries the signal.
A linear regulator turns the voltage difference into :: heat :: a higher current :: a clock :: stored energy :: P = (Vin − Vout) I.
Which test checks one function alone? :: Unit test :: Acceptance test :: System test :: Field test :: Integration tests come next.
Why does a battery sensor sleep most of the time? :: To lower the average current :: To cool the sensor :: To raise the clock :: To clear the flash :: The average decides the battery life.
JTAG and SWD are used for :: programming and debugging :: wireless links :: motor drive :: power supply :: On ARM and other chips.
A task with low priority holds a resource that a task with high priority needs. This is :: priority inversion :: starvation of the clock :: pipelining :: foldback :: Priority inheritance is a cure.
""")
@c.t(9)
def iavg(r):
    a, s, on, T = r.choice([8, 15, 20, 50, 80, 120]), r.choice([1, 5, 10, 20, 50, 100]), r.choice([.1, .5, 1, 2, 5]), r.choice([10, 30, 60, 300]); v = (a * 1e3 * on + s * (T - on)) / T; return N(r"In every ‹T› s, a sensor node is awake for \(‹on›\) s with ‹a› mA and sleeps the rest with \(‹s›\ \mathrm{\mu A}\). Find the average current.", v, [(a * 1e3 + s) / 2, a * 1e3 * on / T * 2, (a * on + s * (T - on)) / T, s], r"\mu A", r"\(\frac{‹a*1000›(‹on›)+‹s›(‹T-on›)}{‹T›}=\)‹ANS›.")
@c.t(9)
def blife(r):
    C_, u, i = r.choice([220, 1000, 2000, 2500, 3400]), r.choice([.7, .8, .85, .9]), r.choice([.05, .1, .2, .5, 1, 2, 5]); return N(r"A ‹C_› mAh battery is usable to \(‹u*100›\%\). The average current is \(‹i›\) mA. Find the battery life.", C_ * u / i / 24, [C_ / i / 24, C_ * u / i, C_ * u * i / 24, C_ * u / i / 48], "days", r"\(\frac{‹C_›(‹u›)}{‹i›}=‹C_*u/i›\) hours. Divided by 24, this is ‹ANS›.")
@c.t(9)
def util(r):
    n = r.choice([2, 3]); T_ = sorted(r.sample([5, 10, 20, 40, 50, 100], n)); C_ = [round(t * r.choice([.1, .15, .2, .3]), 2) for t in T_]; U = sum(a / b for a, b in zip(C_, T_)); s = ", ".join(f"{a:g} ms every {b} ms" for a, b in zip(C_, T_)); e = "+".join(rf"\frac{{{a:g}}}{{{b}}}" for a, b in zip(C_, T_))
    return N(r"‹n› tasks need ‹s›. Find the CPU utilization.", U * 100, [sum(C_) / sum(T_) * 100, U / n * 100, 100 - U * 100, max(a / b for a, b in zip(C_, T_)) * 100], r"\%", r"\(U=‹e›=‹U›\). In percent, this is ‹ANS›.")
@c.t(9)
def rms(r):
    n = r.choice([2, 3, 4]); L_ = n * (2 ** (1 / n) - 1); U = r.choice([.4, .55, .65, .72, .8, .88, .95, 1.1]); a = "Yes, U is below the rate-monotonic limit" if U <= L_ else "No, the CPU is overloaded" if U > 1 else "It is not sure; a closer check is needed"
    return Mc("‹n› periodic tasks have a total utilization of \\(‹U›\\). With rate-monotonic priorities, are all deadlines surely met?", [a, *[x for x in ("Yes, U is below the rate-monotonic limit", "No, the CPU is overloaded", "It is not sure; a closer check is needed", "Yes, for any value of U") if x != a]], r"The limit is \(‹n›(2^{1/‹n›}-1)=‹L_›\). The value of U is " + "‹'below it' if U<=L_ else 'above 1' if U>1 else 'between the limit and 1'›.")
@c.t(9)
def cmosp(r):
    v1, v2 = r.choice([(5, 3.3), (3.3, 1.8), (5, 2.7), (3.3, 2.5)]); k = r.choice([1, 2, 4]); return N(r"The supply of a CMOS chip goes from ‹v1› V to \(‹v2›\) V" + "‹'' if k==1 else f' and its clock is divided by {k}'›" + r". The dynamic power becomes what part of the old one?", (v2 / v1) ** 2 / k * 100, [v2 / v1 / k * 100, (v2 / v1) ** 2 * 100 if k > 1 else v2 / v1 * 50, (v1 / v2) ** 2 * 10, 100 - (v2 / v1) ** 2 / k * 100], r"\%", r"\(\left(\frac{‹v2›}{‹v1›}\right)^2\times\frac{1}{‹k›}\times100=\)‹ANS›.")
@c.t(9)
def regh(r):
    a, b, i = r.choice([(9, 5), (12, 5), (7.5, 5), (5, 3.3), (12, 3.3), (24, 12)]) + (r.choice([50, 100, 200, 300, 500]),); th = r.choice([50, 65, 100]); P_ = (a - b) * i / 1e3; k = r.random() < .5
    return N(r"A linear regulator makes \(‹b›\) V from \(‹a›\) V at ‹i› mA. Find its heat.", P_, [a * i / 1e3, b * i / 1e3, P_ * 10, P_ / 2], "W", r"\((‹a›-‹b›)(‹i/1000›)=\)‹ANS›.") if k else N(r"A linear regulator makes \(‹b›\) V from \(‹a›\) V at ‹i› mA in air of 30 °C. With \(\theta_{JA}=‹th›\) °C/W, find its junction temperature.", 30 + P_ * th, [P_ * th, 30 + b * i / 1e3 * th, 30 + a * i / 1e3 * th, 60 + P_ * th], r"^\circ C", r"\(P=‹P_›\) W. \(30+‹P_›(‹th›)=\)‹ANS›." + "‹' This is too hot; use a heat sink or a switching regulator.' if 30+P_*th>125 else ''›")
@c.t(9)
def divd(r):
    V, R1, R2 = r.choice([(5, 1.8, 3.3), (5, 10, 20), (5, 2.2, 3.9), (12, 27, 10), (9, 18, 10), (12, 33, 10)]); return N(r"A \(‹V›\) V signal goes through \(R_1=‹R1›\ \mathrm{k\Omega}\), with \(R_2=‹R2›\ \mathrm{k\Omega}\) to ground. Find the voltage at the microcontroller pin across \(R_2\).", V * R2 / (R1 + R2), [V * R1 / (R1 + R2), V * R2 / R1, V / 2, V * R1 / R2], "V", r"\(‹V›\left(\frac{‹R2›}{‹R1›+‹R2›}\right)=\)‹ANS›.")
@c.t(9)
def rbq(r):
    V, I_, b, k = r.choice([3.3, 5]), r.choice([50, 100, 200, 300]), r.choice([100, 150, 200]), r.choice([2, 3, 5]); ib = k * I_ / b; return N(r"A \(‹V›\) V pin switches a ‹I_› mA relay with a transistor of \(\beta=‹b›\) and \(V_{BE}=0.7\) V. Find the base resistor for an overdrive factor of ‹k›.", (V - .7) / ib * 1e3, [(V - .7) / (I_ / b) * 1e3, V / ib * 1e3, (V - .7) / I_ * 1e3, (V - .7) / ib * 500], r"\Omega", r"\(I_B=‹k›\left(\frac{‹I_›}{‹b›}\right)=‹ib›\) mA. \(R_B=\frac{‹V›-0.7}{‹ib›\times10^{-3}}=\)‹ANS›.")
c.cases(9, "Which tool is best to {}?", {"Logic analyzer": "read the bytes on an I²C bus|see 8 digital lines at the same time", "Oscilloscope": "see the ripple of the supply|measure the rise time of an edge", "Multimeter": "check the continuity of a cable|check that the supply is 3.3 V", "Debugger": "stop the program at a line and look at the variables"}, "Use the {k}.")
c.cases(9, "In which step of the design does this belong: {}?", {"Requirements": "\"the battery must last one year\"", "Architecture": "drawing the block diagram and dividing the work between hardware and software", "PCB design": "placing the decoupling capacitors and the ground plane", "Firmware": "writing the driver of the temperature sensor", "Test": "checking the product at −10 °C and at 50 °C"}, "The step is {k}.")
