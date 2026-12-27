from de2_core import *

c.module(7, "Timing: timers, PWM, capture and SysTick", "Timers & PWM", "Weeks 10 and 11. ST RM0090; syllabus reading: Brown, Discovering the STM32 Microcontroller", r"""
Choose PSC and ARR for a wanted time or frequency
Make a PWM signal for LEDs, motors and servos
Measure a frequency or a pulse with input capture
Use SysTick, the RTC and the watchdogs
""", r"""
Counter clock :: f_{CNT}=\frac{f_{TIM}}{PSC+1}
Update period :: T=\frac{(PSC+1)(ARR+1)}{f_{TIM}}
Auto-reload value :: ARR=\frac{f_{TIM}}{(PSC+1)\,f}-1
PWM duty cycle and average :: D=\frac{CCR}{ARR+1},\qquad V_{avg}=D\,V_{DD}
PWM resolution :: n=\log_2(ARR+1)\ \text{bits}
Frequency from input capture :: f=\frac{f_{CNT}}{CCR_2-CCR_1}
Difference with overflow :: \Delta=(CCR_2-CCR_1)\bmod2^{16}
SysTick reload :: \mathrm{LOAD}=f\,t-1\ \le2^{24}-1
Watchdog time (IWDG) :: t=\frac{P\,(RL+1)}{f_{LSI}}
""", r"""
A timer is a counter that is driven by a known clock. It gives exact times without keeping the CPU busy.

# 7.1 The timers of the STM32F4
| Kind | Timers | Notes
| Advanced | TIM1, TIM8 | motor control: complementary outputs, dead time
| General, 32 bits | TIM2, TIM5 | long times
| General, 16 bits | TIM3, TIM4, TIM9 to TIM14 | PWM, capture
| Basic | TIM6, TIM7 | time base, starts the DAC
| Core | SysTick | 24 bits, counts down; the tick of HAL and of an RTOS
!timer | Inside a general-purpose timer. | 580

# 7.2 Time base
The **prescaler PSC** divides the timer clock. The counter CNT goes from 0 to **ARR** (auto-reload register) and starts again: this is an **update event**, and it can cause an interrupt.
@Counter clock
@Update period
where: f_{TIM} = clock of the timer (often 84 MHz) ; PSC,\ ARR = register values, both start from 0
@Auto-reload value
ex: a 1 ms interrupt
f_TIM = 84 MHz. Choose PSC = 83, so that the counter runs at 1 MHz.
$ ARR&=\frac{84\times10^6}{84(1000)}-1=999
ans: PSC = 83 and ARR = 999
Both registers have 16 bits, so their values go to 65,535 at most (ARR of TIM2 and TIM5 has 32 bits).
With HAL: HAL_TIM_Base_Start_IT(&htim2); and the callback HAL_TIM_PeriodElapsedCallback.

# 7.3 PWM
The output is high while CNT is below **CCR** (capture/compare register), in PWM mode 1.
!pwm32 | PWM mode 1: the output is high while CNT is less than CCR. | 560
@PWM duty cycle and average
@PWM resolution
A larger ARR gives finer steps, but a lower frequency.
ex: a servo
50 Hz, pulse 1.5 ms, counter at 1 MHz.
$ ARR&=\frac{10^6}{50}-1=19\,999
$ CCR&=1.5\ \mathrm{ms}\times1\ \mathrm{MHz}=1500
ans: ARR = 19,999 and CCR = 1500
Uses: LED brightness (above 100 Hz), dc motors (10 to 20 kHz, above hearing), servos (1 to 2 ms each 20 ms), switching supplies.

# 7.4 Input capture
At an edge of the input, the timer copies CNT into CCR. The difference between two captures gives the period.
@Frequency from input capture
If the counter passed its end between the captures, take the difference modulo 2¹⁶.
@Difference with overflow
**Encoder mode** counts the two signals of a rotary encoder, with direction. **One-pulse mode** gives one exact pulse after a trigger.

# 7.5 SysTick, RTC and watchdogs
**SysTick** counts down to 0 and starts again from LOAD.
@SysTick reload
where: f = core clock ; t = wanted time
The **RTC** (real-time clock) keeps the date and time with a 32.768 kHz crystal and a small battery; 32,768 = 2¹⁵, so 15 divisions by two give one second.
The **independent watchdog (IWDG)** resets the chip if the program does not refresh it in time. It has its own clock, about 32 kHz.
@Watchdog time (IWDG)
where: P = prescaler, 4 to 256 ; RL = reload value, up to 4095
The **window watchdog (WWDG)** also resets when the refresh comes **too early**.

# 7.6 Delays
| Method | Notes
| for-loop | not exact; changes with the compiler
| HAL_Delay(ms) | uses SysTick; blocks the CPU; 1 ms steps
| Timer with interrupt | exact, and the CPU is free
| DWT cycle counter | for μs, counts core clocks
| vTaskDelay in an RTOS | other tasks run in the meantime

tip: Key ideas
- Both PSC and ARR have a hidden +1.
- Duty = CCR ÷ (ARR + 1).
- First choose an easy counter clock (1 MHz), then ARR.
- The timer clock is often twice the APB clock.

trap:
- Forgetting the +1.
- Values above 65,535 in a 16-bit timer.
- HAL_Delay inside an interrupt with higher priority than SysTick: it never ends.
- Changing CCR without preload: glitches in the PWM.
""", r"""
Which register divides the clock of an STM32 timer? :: PSC :: ARR :: CCR :: CNT :: The prescaler.
Which register sets the end of the count? :: ARR :: PSC :: CCR :: SR :: Auto-reload register.
Which register sets the PWM duty cycle? :: CCR :: PSC :: MODER :: CNT :: Capture/compare register.
What happens at an update event? :: The counter starts again from 0 :: The CPU stops :: The pin changes to input :: The flash is erased :: It can give an interrupt.
How many bits does SysTick have? :: 24 :: 16 :: 32 :: 8 :: It counts down.
Which timers of the STM32F4 have 32 bits? :: TIM2 and TIM5 :: TIM1 and TIM8 :: TIM6 and TIM7 :: all of them :: The others have 16.
Which feature stores the counter value at an edge of the input? :: Input capture :: Output compare :: One-pulse mode :: Prescaling :: It measures frequency and pulse width.
Which watchdog also resets when it is refreshed too early? :: Window watchdog :: Independent watchdog :: SysTick :: RTC :: WWDG.
Why does an RTC use a 32.768 kHz crystal? :: It is 2 to the power 15, so dividing gives 1 Hz :: It is the fastest crystal :: It needs no power :: The CPU needs it :: 15 divisions by two.
Which timers are best for motor control with dead time? :: TIM1 and TIM8 :: TIM6 and TIM7 :: TIM2 and TIM5 :: SysTick :: Advanced-control timers.
What is a disadvantage of HAL_Delay? :: It blocks the CPU :: It is random :: It needs a DMA :: It erases the flash :: The program only waits.
A larger ARR at the same counter clock gives :: finer PWM steps and a lower frequency :: a higher frequency :: fewer steps :: no change :: Resolution against frequency.
A hobby servo needs a pulse of 1 to 2 ms repeated each :: 20 ms :: 2 ms :: 1 s :: 0.2 ms :: 50 Hz.
What does encoder mode count? :: The two shifted signals of a rotary encoder :: The bytes of a UART :: Errors of the CAN bus :: ADC samples :: Also the direction.
Which timers are basic timers of the STM32F4, often used to start the DAC? :: TIM6 and TIM7 :: TIM1 and TIM8 :: TIM2 and TIM5 :: WWDG and IWDG :: They have no output pins.
In PWM mode 1, the output is high while :: CNT is less than CCR :: CNT is greater than CCR :: CNT equals 0 only :: ARR is 0 :: Then it is low until the update.
""")
@c.t(7)
def updt(r):
    f, p, a = r.choice([(84, 83, 999), (84, 8399, 9999), (84, 839, 99), (16, 15, 999), (16, 1599, 4999), (100, 99, 499), (168, 167, 99), (84, 41999, 1999), (72, 71, 19999), (48, 47, 249)]); T = (p + 1) * (a + 1) / f; k = r.random() < .5
    return N(r"A timer has \(f_{TIM}=‹f›\) MHz, PSC = ‹p› and ARR = ‹a›. How long is one update period?", T / 1e3, [T / 1e4, (a + 1) / f / 1e3, 2 * T / 1e3, T / 2e3], "ms", r"\(\frac{(‹p›+1)(‹a›+1)}{‹f›\times10^6}=\)‹ANS›.") if k else N(r"A timer has \(f_{TIM}=‹f›\) MHz, PSC = ‹p› and ARR = ‹a›. How many update events come each second?", 1e6 / T, [f * 1e6 / (a + 1), f * 1e6 / (p + 1), 5e5 / T, 2e6 / T], "Hz", r"\(\frac{‹f›\times10^6}{(‹p›+1)(‹a›+1)}=\)‹ANS›.")
@c.t(7)
def arrq(r):
    f, p = r.choice([(84, 83), (84, 839), (84, 8399), (16, 15), (100, 99), (168, 167), (48, 47)]); q = r.choice([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000]); v = round(f * 1e6 / (p + 1) / q) - 1
    if not 9 < v < 65536: return arrq(r)
    return I(r"A timer runs from ‹f› MHz with PSC = ‹p›. Which ARR gives ‹q› update‹'' if q==1 else 's'› per second?", v, [v + 1, (v + 1) * 2 - 1, (v + 1) // 2 - 1], "", r"The counter runs at \(\frac{‹f›\times10^6}{‹p+1›}=‹f*1e6/(p+1)›\) Hz. \(\frac{‹f*1e6/(p+1)›}{‹q›}-1=\)‹ANS›.")
@c.t(7)
def dut(r):
    a, d = r.choice([99, 199, 255, 499, 999, 1999]), r.choice([.1, .2, .25, .4, .5, .6, .75, .8]); cc = round((a + 1) * d); D = cc / (a + 1); k = r.randrange(3)
    if k == 0: return N(r"A PWM channel has ARR = ‹a› and CCR = ‹cc›. Find its duty cycle.", D * 100, [100 - D * 100 if D != .5 else 25, D * 50, (a + 1) / cc * 10, D * 10], r"\%", r"\(\frac{‹cc›}{‹a›+1}\times100=\)‹ANS›.")
    if k == 1: return I("A PWM timer has ARR = ‹a›. Which CCR gives a duty cycle of ‹round(d*100)›%?", cc, [a + 1 - cc if D != .5 else cc * 2, cc // 2, cc - 1], "", r"\(‹d›(‹a›+1)=\)‹ANS›.")
    return N(r"A 3.3 V PWM output has ARR = ‹a› and CCR = ‹cc›. Find its average voltage.", 3.3 * D, [3.3 * (1 - D) if D != .5 else 3.3, D, 3.3 * D / 2, 5 * D], "V", r"\(3.3\left(\frac{‹cc›}{‹a+1›}\right)=\)‹ANS›.")
@c.t(7)
def servo(r):
    f, t = r.choice([1, 2, .5]), r.choice([1, 1.1, 1.25, 1.4, 1.5, 1.75, 2]); v = round(t * f * 1e3); return I(r"The counter of a servo timer runs at \(‹f›\) MHz. Which CCR gives a pulse of \(‹t›\) ms?", v, [v * 10, v // 10, round(20 * f * 1e3) - v], "", r"\((‹t›\times10^{-3})(‹f›\times10^6)=\)‹ANS›.")
@c.t(7)
def capt(r):
    a, d, fc = r.randrange(1000, 60000), r.choice([400, 500, 800, 1000, 1250, 2000, 5000, 8000]), r.choice([1, 10]); b = (a + d) % 65536; return N(r"The counter runs at ‹fc› MHz (16 bits, ARR = 65535). Two rising edges are captured at ‹a› and ‹b›. Find the frequency of the signal.", fc * 1e6 / d, [d, fc * 1e6 / d / 2, fc * 1e6 / d * 2, fc * 1e5 / d * 3], "Hz", r"The difference is " + ("‹b› − ‹a› = ‹d›" if b > a else "‹b› − ‹a› + 65536 = ‹d›, because the counter passed its end") + r". \(\frac{‹fc›\times10^6}{‹d›}=\)‹ANS›.")
@c.t(7)
def stick(r):
    f, t = r.choice([16, 48, 72, 84, 100, 168]), r.choice([.01, .1, .5, 1, 2, 5, 10]); v = round(f * 1e3 * t) - 1; return I(r"The core runs at ‹f› MHz. Which SysTick LOAD value gives an interrupt each \(‹t›\) ms?", v, [v + 1, (v + 1) * 2 - 1, (v + 1) // 2 - 1], "", r"\((‹f›\times10^6)(‹t›\times10^{-3})-1=\)‹ANS›.")
@c.t(7)
def iwdg(r):
    p, rl = r.choice([4, 8, 16, 32, 64, 128, 256]), r.choice([499, 999, 1999, 2499, 4095]); return N(r"The IWDG has a prescaler of ‹p› and a reload value of ‹rl›. Its clock is 32 kHz. After what time does it reset the chip?", p * (rl + 1) / 32, [(rl + 1) / 32, p * (rl + 1) / 64, p * (rl + 1) / 16, p / 32 * 100], "ms", r"\(\frac{‹p›(‹rl›+1)}{32\,000}=\)‹ANS›.")
@c.t(7)
def pwmr(r):
    a, f = r.choice([(1023, 84), (4095, 84), (255, 84), (4199, 84), (839, 84), (1679, 168), (8399, 168)]); k = r.random() < .5; return N(r"A PWM timer at ‹f› MHz (PSC = 0) has ARR = ‹a›. Find its ‹'PWM frequency' if k else 'resolution in bits'›.", f * 1e3 / (a + 1) if k else math.log2(a + 1), [f * 1e3 / (a + 1) / 2, f * 1e3 / (a + 1) * 10, (a + 1) / f, f] if k else [math.log10(a + 1), math.log(a + 1), math.log2(a + 1) / 2, 16], "kHz" if k else "bits", r"\(\frac{‹f›\times10^6}{‹a+1›}=\)‹ANS›." if k else r"\(\log_2‹a+1›=\)‹ANS›.")
c.cases(7, "Which timer feature fits: {}?", {"PWM output": "setting the speed of a dc motor", "Input capture": "measuring the width of an echo pulse", "Encoder mode": "following the position of a motor shaft", "Update interrupt": "reading a sensor every 10 ms", "Watchdog": "recovering from a program that hangs"}, "The best fit: {k}.")

# ---------------------------------------------------------------- M8
c.module(8, "Analog and digital conversion: ADC and DAC", "ADC & DAC", "Weeks 12 and 13. ST RM0090; syllabus reading: Brown, Discovering the STM32 Microcontroller", r"""
Turn ADC codes into volts and physical values
Compute conversion time and the highest sampling rate
Use the DAC, alone and with a timer and DMA
Reduce noise and avoid aliasing
""", r"""
ADC result :: D=\left\lfloor\frac{V_{in}\,2^{n}}{V_{ref}}\right\rfloor
Step size (LSB) :: \Delta V=\frac{V_{ref}}{2^{n}}
Voltage from a code :: V_{in}\approx D\times\frac{V_{ref}}{2^{n}}
Largest quantization error :: e=\pm\frac{\Delta V}{2}
Signal-to-noise ratio of an ideal ADC :: SNR=6.02\,n+1.76\ \mathrm{dB}
Conversion time (STM32F4, 12 bits) :: t_{conv}=\frac{\text{sampling cycles}+12}{f_{ADC}}
Highest sampling rate :: f_s=\frac{1}{t_{conv}\times\text{channels}}
Nyquist rule :: f_s\gt2f_{max},\qquad f_{alias}=|f-k\,f_s|
DAC output :: V_{out}=\frac{D}{2^{n}}\,V_{ref}
Sine from a table :: f_{out}=\frac{f_{update}}{\text{samples per period}}
Extra bits by oversampling :: \text{samples}=4^{w}
""", r"""
The world is analog; the processor is digital. An **ADC** turns a voltage into a number, and a **DAC** turns a number into a voltage.

# 8.1 Sampling and quantizing
!adcchain | The way of a signal from the sensor to the processor and back. | 620
**Sampling** takes the value at regular times. **Quantizing** rounds it to the nearest step.
@Step size (LSB)
where: n = bits ; V_{ref} = reference voltage, 3.3 V on most STM32 boards
@ADC result
@Voltage from a code
@Largest quantization error
ex: reading a sensor
A 12-bit ADC with 3.3 V gives 1862.
$ V&=1862\left(\frac{3.3}{4096}\right)=1.5\ \mathrm V
ans: 1.5 V
@Signal-to-noise ratio of an ideal ADC
A 12-bit ADC: 74 dB. Real ADCs reach less; the **ENOB** (effective number of bits) tells how good they are.

# 8.2 Aliasing
@Nyquist rule
where: f_{max} = highest frequency in the signal ; k = the whole number that gives the smallest result
A frequency above f_s/2 appears as a **false** low frequency. No program can remove it afterwards, so put an **analog low-pass filter** before the ADC.

# 8.3 Kinds of ADC
| Type | Speed | Bits | Use
| Flash | fastest, one step | 6 to 8 | video, radar
| **Successive approximation (SAR)** | fast, n steps | 8 to 16 | microcontrollers (STM32F4)
| Pipeline | very fast | 10 to 14 | radio
| Dual slope | slow | 12 to 20 | multimeters; removes hum
| Sigma-delta | slow to medium | 16 to 24 | audio, weighing
A SAR ADC works like a balance: it tries the highest bit, keeps it or not, then the next one.

# 8.4 The ADC of the STM32F4
Three ADCs with 12 bits (or 10, 8, 6), up to 19 channels, clock up to 36 MHz. The input charges a small capacitor during the **sampling time**, which you choose: 3, 15, 28, 56, 84, 112, 144 or 480 cycles. A source with high resistance needs a longer time.
@Conversion time (STM32F4, 12 bits)
ex: conversion time
ADC clock 21 MHz, sampling 28 cycles.
$ t_{conv}&=\frac{28+12}{21\times10^6}=1.905\ \mathrm{\mu s}
ans: 1.9 μs, or 525,000 samples each second
@Highest sampling rate
where: \text{channels} = number of inputs read one after another (**scan mode**)
| Way to read | Good for
| Polling: HAL_ADC_PollForConversion | one slow reading
| Interrupt: end of conversion | now and then
| **DMA** with circular buffer | many samples, no CPU load
| Timer trigger | exact sampling rate
Inside channels: temperature sensor, V_REFINT (1.21 V), and V_BAT.

# 8.5 The DAC
Two channels of 12 bits, on PA4 and PA5.
@DAC output
A **timer** can start each new value, and **DMA** can bring the values from a table. This gives a sine or a sound with no work for the CPU.
@Sine from a table
where: f_{update} = values per second
A filter after the DAC removes the steps. **PWM with an RC filter** is a cheap DAC. Inside, many DACs are **R-2R ladders**.

# 8.6 From volts to units
**LM35:** 10 mV per °C. **Thermistor or LDR:** voltage divider, then a formula or a table. **Potentiometer:** the part of V_ref equals the part of the turn.
**Less noise:** average several readings, use a 100 nF capacitor at the input, keep analog and digital ground currents apart, and use a clean V_REF.
@Extra bits by oversampling
where: w = extra bits ; \text{samples} = number of readings that are added
**Higher voltages** need a divider, and small ones an amplifier. The pin must stay between 0 and V_ref.

tip: Key ideas
- 12 bits: 4096 steps, codes 0 to 4095.
- Sample at more than twice the highest frequency, and filter **before** the ADC.
- Total cycles = sampling + 12.
- Timer + DMA: exact and free.

trap:
- Using 1024 for a 12-bit ADC.
- Leaving the pin in digital mode (MODER must be 11).
- A sampling time that is too short for a high-resistance source.
- More than 3.3 V at an analog input.
""", r"""
How many different codes does a 12-bit ADC have? :: 4096 :: 1024 :: 4095 :: 256 :: 0 to 4095.
What kind of ADC is in the STM32F4? :: Successive approximation :: Flash :: Dual slope :: Sigma-delta :: One bit at a time.
Which ADC is the fastest? :: Flash :: Dual slope :: Sigma-delta :: Successive approximation :: All comparators work at once.
Which ADC is common in digital multimeters? :: Dual slope :: Flash :: Pipeline :: R-2R :: It is slow and exact, and it removes hum.
A signal above half of the sampling rate gives :: aliasing :: quantization :: overflow :: a longer sampling time :: A false low frequency.
Where must the anti-aliasing filter be? :: Before the ADC :: After the ADC, in software :: After the DAC only :: In the power supply :: Aliases cannot be removed afterwards.
Quantization error is at most :: half a step :: one volt :: two steps :: V_ref :: ± LSB/2.
Which method reads many ADC samples without loading the CPU? :: DMA :: Polling :: HAL_Delay :: Bit-banding :: With a circular buffer.
What starts ADC conversions at exact times? :: A timer trigger :: The main loop :: The debugger :: The linker :: So the sampling rate is constant.
A source with high resistance needs :: a longer sampling time :: a higher ADC clock :: fewer bits :: a digital pin :: The sampling capacitor must be charged.
Which MODER setting is used for an ADC pin? :: Analog (11) :: Input (00) :: Output (01) :: Alternate function (10) :: The digital part is turned off.
What is a cheap way to make a DAC from a timer? :: PWM with a low-pass filter :: Input capture :: SysTick :: A pull-up resistor :: The average follows the duty cycle.
Which network is often used inside a DAC? :: R-2R ladder :: Wheatstone bridge :: RC snubber :: LC tank :: Only two resistor values.
Averaging many readings :: lowers the noise :: raises the reference :: removes aliasing :: makes the ADC faster :: Random noise cancels in part.
The output of a DAC looks like :: steps :: a perfect sine always :: pulses of different width :: noise :: A filter makes it smooth.
Reading several inputs one after another is called :: scan mode :: tail-chaining :: single-shot PWM :: debouncing :: The channels share one ADC.
""")
@c.t(8)
def adcq(r):
    n, V = r.choice([8, 10, 12, 12]), r.choice([3.3, 3.3, 5, 2.5]); x = round(V * r.choice([.12, .25, .38, .5, .64, .81]), 2); v = int(x * 2 ** n / V); return I(r"A ‹n›-bit ADC has a reference of \(‹V›\) V. What does it read for \(‹x›\) V?", v, [int(x * 2 ** n / 5) if V != 5 else v + 64, 2 ** n - v, v // 2], "", r"\(\frac{‹x›(‹2**n›)}{‹V›}=‹x*2**n/V›\). The ADC drops the fraction: ‹ANS›.")
@c.t(8)
def adcv(r):
    n, V = r.choice([(12, 3.3), (12, 3.3), (10, 3.3), (8, 5), (12, 2.5)]); d = r.randrange(2 ** n // 8, 2 ** n - 1); return N(r"A ‹n›-bit ADC with a reference of \(‹V›\) V reads ‹d›. Find the input voltage.", d * V / 2 ** n, [V - d * V / 2 ** n, d * V / 2 ** (n + 1), d / 2 ** n, d * V / 2 ** (n - 1)], "V", r"\(‹d›\left(\frac{‹V›}{‹2**n›}\right)=\)‹ANS›.")
@c.t(8)
def snrq(r):
    n, k = r.choice([8, 10, 12, 14, 16]), r.random() < .6; v = 6.02 * n + 1.76; return N(r"Find the signal-to-noise ratio of an ideal ‹n›-bit ADC.", v, [6.02 * n - 1.76 if n < 9 else 3.01 * n, 20 * n / 2.5, n * 10, v * 2], "dB", r"\(6.02(‹n›)+1.76=\)‹ANS›.") if k else N(r"A ‹n›-bit ADC has a measured SNR of ‹round(v-9,1)› dB. Find its effective number of bits (ENOB).", (round(v - 9, 1) - 1.76) / 6.02, [n, round(v - 9, 1) / 10, n - 3, n / 2], "bits", r"\(\frac{‹round(v-9,1)›-1.76}{6.02}=\)‹ANS›.")
@c.t(8)
def cvt(r):
    f, s = r.choice([21, 30, 36, 18, 42 / 2]), r.choice([3, 15, 28, 56, 84, 112, 144, 480]); k = r.choice([1, 1, 2, 4, 8]); t = (s + 12) / f; return N(r"The ADC clock of an STM32F4 is ‹f› MHz, with a sampling time of ‹s› cycles and 12-bit results (12 more cycles). Find the conversion time.", t, [s / f, 12 / f, (s + 12) / f * 2, (s + 12) * f / 1e2], r"\mu s", r"\(\frac{‹s›+12}{‹f›\times10^6}=\)‹ANS›.") if k == 1 else N(r"An ADC at ‹f› MHz needs ‹s› + 12 cycles for each conversion. It scans ‹k› channels. How many times per second can each channel be read?", 1e3 / t / k, [1e3 / t, 1e3 / t * k, f * 1e3 / s / k if s > 60 else f * 1e3 / k, 1e3 / t / k / 2], "kHz", r"One conversion: \(\frac{‹s+12›}{‹f›\times10^6}=‹t›\ \mathrm{\mu s}\). For ‹k› channels: \(\frac{1}{‹k›(‹t›\ \mathrm{\mu s})}=\)‹ANS›.")
@c.t(8)
def alias(r):
    fs = r.choice([8, 10, 20, 44.1, 48]); f = round(fs * r.choice([.6, .7, .8, .9, 1.1, 1.2, 1.3]), 2); k = round(f / fs); v = abs(f - k * fs); return N(r"A signal of \(‹f›\) kHz is sampled at \(‹fs›\) kHz without a filter. Which false frequency appears?", v, [f, fs / 2, f - fs / 2 if abs(f - fs / 2 - v) > .2 else fs, 2 * fs - f], "kHz", r"\(|‹f›-‹k›(‹fs›)|=\)‹ANS›.")
@c.t(8)
def dacq(r):
    k = r.random() < .5; V = r.choice([.5, .8, 1, 1.2, 1.65, 2, 2.5, 3]); d = r.randrange(300, 4000); return I(r"A 12-bit DAC with \(V_{ref}=3.3\) V must give \(‹V›\) V. Which value is written (nearest)?", round(V * 4096 / 3.3), [round(V * 1024 / 3.3), round(V * 4096 / 5), 4096 - round(V * 4096 / 3.3) if V != 1.65 else 1024], "", r"\(\frac{‹V›(4096)}{3.3}\approx\)‹ANS›.") if k else N(r"The value ‹d› is written to a 12-bit DAC with \(V_{ref}=3.3\) V. Find the output voltage.", d * 3.3 / 4096, [d * 5 / 4096, 3.3 - d * 3.3 / 4096, d / 4096, d * 3.3 / 8192], "V", r"\(\frac{‹d›}{4096}(3.3)=\)‹ANS›.")
@c.t(8)
def lut(r):
    n, f = r.choice([32, 50, 64, 100, 128, 200, 256]), r.choice([50, 100, 440, 1000, 2000]); k = r.random() < .5; u = n * f; return N(r"A sine table has ‹n› values. How fast must the timer start the DAC for a ‹f› Hz sine?", u / 1e3, [f / n, u / 2e3, u / 1e2, 2 * u / 1e3], "kHz", r"\(‹n›(‹f›)=\)‹ANS›.") if k else N(r"A timer sends a new DAC value ‹u› times a second, from a table with ‹n› values per period. Find the output frequency.", f, [u / 2 / n, 2 * f, u / 1e3, f / 10], "Hz", r"\(\frac{‹u›}{‹n›}=\)‹ANS›.")
@c.t(8)
def lm35(r):
    d = r.randrange(200, 900); T = d * 3.3 / 4096 * 100; return N(r"An LM35 (10 mV/°C) is connected to a 12-bit ADC with \(V_{ref}=3.3\) V. The code is ‹d›. Find the temperature.", T, [T / 10, d * 3.3 / 1024 * 100, d * 5 / 4096 * 100, T / 2], r"^\circ C", r"\(V=‹d›\left(\frac{3.3}{4096}\right)=‹T/100›\) V. \(\frac{‹T/100›}{0.01}=\)‹ANS›.")
@c.t(8)
def ovs(r):
    w = r.choice([1, 2, 3, 4]); return I("How many samples must be added to get ‹w› more bit‹'' if w==1 else 's'› by oversampling?", 4 ** w, [2 ** w, 4 * w if w > 1 else 8, 4 ** w * 2], "samples", r"\(4^{‹w›}=\)‹ANS›.")
c.cases(8, "Which converter fits best: {}?", {"Flash ADC": "digitizing video at 1 billion samples per second", "SAR ADC": "general sensors inside a microcontroller", "Dual-slope ADC": "a handheld multimeter that must ignore 60 Hz hum", "Sigma-delta ADC": "24-bit weighing scale", "R-2R DAC": "making an analog voltage from a parallel number"}, "The best fit is the {k}.")

# ---------------------------------------------------------------- M9
c.module(9, "Digital communication: UART, SPI, I²C and CAN", "UART, SPI, I²C, CAN", "Weeks 14 and 15. ST RM0090; syllabus reading: Brown, Discovering the STM32 Microcontroller; CAN 2.0 specification", r"""
Compute baud-rate settings, errors and frame times
Follow SPI and I²C transfers
Explain CAN frames, arbitration and bit timing
Choose the right bus for a job
""", r"""
USART divider (oversampling by 16) :: USARTDIV=\frac{f_{PCLK}}{16\times\text{baud}}
Value of BRR :: BRR\approx\frac{f_{PCLK}}{\text{baud}}
UART frame time :: t=\frac{\text{bits per frame}}{\text{baud}}
SPI clock :: f_{SCK}=\frac{f_{PCLK}}{\text{prescaler}}
SPI transfer time :: t=\frac{8\times\text{bytes}}{f_{SCK}}
I²C transfer time :: t=\frac{9\,(\text{bytes}+1)}{f_{SCL}}
Smallest I²C pull-up :: R_{min}=\frac{V_{DD}-0.4}{3\ \mathrm{mA}}
CAN bit rate :: \text{bit rate}=\frac{f_{PCLK}}{BRP\,(1+TS_1+TS_2)}
CAN sample point :: SP=\frac{1+TS_1}{1+TS_1+TS_2}
Length of a CAN frame :: \text{bits}=47+8n\ \text{(without stuff bits)}
""", r"""
Chips talk to each other over a few wires, one bit after another. This is **serial communication**.

# 9.1 Words to know
- **Synchronous**: a clock line goes with the data (SPI, I²C). **Asynchronous**: no clock line (UART, CAN).
- **Full duplex**: both directions at once. **Half duplex**: one at a time.
- **Master** (controller): makes the clock and starts the transfer. **Slave** (target): answers.
| | UART | SPI | I²C | CAN
| Wires | TX, RX | SCK, MOSI, MISO, CS each | SCL, SDA | CANH, CANL
| Duplex | full | full | half | half
| Speed | to some Mbps | to 42 Mbps | 100 k, 400 k | 1 Mbps
| Devices | 2 | one CS for each | 112 addresses | about 110
| Errors found by | parity | nothing | ACK | CRC, ACK, stuffing

# 9.2 UART
The idle line is **1**. A frame: **start bit (0)**, 8 data bits with the lowest first, an optional parity bit, and a **stop bit (1)**.
!uart | One UART frame, 8N1. | 580
@UART frame time
@USART divider (oversampling by 16)
@Value of BRR
where: BRR = register: upper 12 bits for the whole part of the divider, lower 4 bits for the sixteenths
ex: 115,200 baud
f_PCLK = 42 MHz.
$ USARTDIV&=\frac{42\times10^6}{16(115\,200)}=22.79
$ BRR&\approx\frac{42\times10^6}{115\,200}=364.6\approx365=16D_{16}
$ \text{real baud}&=\frac{42\times10^6}{365}=115\,068
ans: BRR = 16DH, with an error of only 0.11%
The error should stay below about 2%. **RS-232** uses ± voltages and needs a converter. **RS-485** is differential: long lines, many devices.
Receive with **interrupts** or **DMA**; polling loses bytes.

# 9.3 SPI
A ring of two shift registers: while the master sends a byte, it also receives one. **CS** low chooses the slave.
!spi | SPI transfer in mode 0. | 560
@SPI clock
@SPI transfer time
where: \text{prescaler} = 2, 4, 8 … 256
| Mode | CPOL (idle level) | CPHA (edge) | Sampled at
| 0 | 0 | 0 | rising edge
| 1 | 0 | 1 | falling edge
| 2 | 1 | 0 | falling edge
| 3 | 1 | 1 | rising edge
SPI is the fastest of the simple buses: displays, SD cards, flash.

# 9.4 I²C
Two **open-drain** lines with pull-ups, shared by all. A transfer: **START** (SDA falls while SCL is high), 7-bit **address** and R/W bit, **ACK**, data bytes each with ACK, **STOP** (SDA rises while SCL is high).
!i2c | An I²C write transfer. | 600
@I²C transfer time
where: \text{bytes} = data bytes; the +1 is for the address
The first byte is the address moved one place left, plus R/W: address 48H gives 90H for writing and 91H for reading.
@Smallest I²C pull-up
4.7 kΩ is usual at 100 kHz, and 2.2 kΩ at 400 kHz. A slow slave may hold SCL low (**clock stretching**).

# 9.5 CAN
The **controller area network** (Bosch, 1986) connects the units of a car or a machine. It is made for noise and safety.
- **Differential pair**, twisted, with **120 Ω at both ends**.
- **Dominant** bit = 0 (lines about 2 V apart); **recessive** bit = 1 (lines equal). A dominant bit wins.
- There are **no addresses**. Each message has an **identifier**: 11 bits (standard) or 29 bits (extended). Every node hears all, and filters what it needs.
!can | A standard CAN data frame. | 620
**Arbitration.** If two nodes start together, each compares what it sends with the bus. The node that sends 1 but reads 0 stops. So the **lowest identifier wins**, and no time is lost.
**Bit stuffing:** after five equal bits, one opposite bit is put in.
**Errors:** CRC, ACK, form, bit and stuff checks. A node with many errors turns itself off (**bus-off**).
@Length of a CAN frame
where: n = data bytes, 0 to 8 ; 47 = all other bits, with the 3-bit pause
@CAN bit rate
@CAN sample point
where: BRP = prescaler ; TS_1,\ TS_2 = lengths of the two bit segments, in time quanta
ex: 500 kbps
f_PCLK = 42 MHz, BRP = 6, TS1 = 11, TS2 = 2.
$ \text{bit rate}&=\frac{42\times10^6}{6(1+11+2)}=500\ \mathrm{kbps}
$ SP&=\frac{12}{14}=85.7\%
ans: 500 kbps, sampled at 85.7% of the bit
The STM32F4 has two CAN controllers (**bxCAN**), but it needs an outside **transceiver** (such as the SN65HVD230). At 1 Mbps the bus may be about 40 m long; at 125 kbps, 500 m. **CAN FD** carries up to 64 bytes and runs faster in the data part.

tip: Key ideas
- 8N1 = 10 bits. I²C byte = 9 clocks.
- SPI: fast, one CS for each slave.
- I²C: two wires, addresses, pull-ups.
- CAN: lowest ID wins, 120 Ω at both ends.

trap:
- TX to TX. It must be TX to RX.
- Forgetting the common ground.
- Giving HAL the 7-bit I²C address without the shift.
- Only one CAN terminator, or none.
""".replace("| | UART | SPI", "| &nbsp; | UART | SPI"), r"""
What is the level of an idle UART line? :: 1 :: 0 :: high impedance :: it changes all the time :: The start bit is the first 0.
In a UART frame, which data bit goes first? :: The lowest :: The highest :: The parity bit :: The stop bit :: LSB first.
Which bus sends and receives at the same time with a clock line? :: SPI :: I²C :: UART :: CAN :: Full duplex and synchronous.
How is an SPI slave chosen? :: Its CS line goes low :: By a 7-bit address :: By an identifier :: By a start bit :: One line for each slave.
Why does I²C need pull-up resistors? :: Its outputs are open-drain :: To raise the speed of the CPU :: To make the clock :: To choose the address :: Devices only pull the lines low.
What is the START condition of I²C? :: SDA falls while SCL is high :: SCL falls while SDA is low :: SDA rises while SCL is high :: both lines go high :: STOP is SDA rising while SCL is high.
How many clocks does one I²C byte need? :: 9 :: 8 :: 10 :: 11 :: Eight bits and ACK.
Which CAN message wins the arbitration? :: The one with the lowest identifier :: The one with the highest identifier :: The longest :: The first in the alphabet :: 0 is dominant.
Which resistor closes each end of a CAN bus? :: 120 Ω :: 50 Ω :: 4.7 kΩ :: 10 kΩ :: Two of them, 60 Ω in total.
Which CAN bit is dominant? :: 0 :: 1 :: both :: none :: It wins over the recessive 1.
How many bits does the standard CAN identifier have? :: 11 :: 7 :: 29 :: 8 :: Extended: 29.
How many data bytes can a classic CAN frame carry? :: up to 8 :: up to 64 :: exactly 1 :: up to 256 :: CAN FD: 64.
In CAN, a bit of opposite value is put in after five equal bits. This is :: bit stuffing :: arbitration :: parity :: clock stretching :: It keeps the nodes in step.
What does an STM32 need between its CAN pins and the bus? :: A transceiver :: A MAX232 :: A crystal :: A pull-up only :: It makes CANH and CANL.
A CAN node with too many errors goes to the state :: bus-off :: standby :: master :: idle :: So it does not disturb the others.
An I²C slave that needs more time holds SCL low. This is :: clock stretching :: bit stuffing :: arbitration :: oversampling :: The master must wait.
Which SPI mode has CPOL = 0 and CPHA = 0? :: Mode 0 :: Mode 1 :: Mode 2 :: Mode 3 :: Idle low, sampled at the rising edge.
RS-485 is better than RS-232 for long lines because it is :: differential :: slower :: single-ended :: synchronous :: Noise on both wires cancels.
""")
@c.t(9)
def brr(r):
    f, b = r.choice([16, 42, 84, 45, 50]), r.choice([9600, 19200, 38400, 57600, 115200, 230400]); x = f * 1e6 / b; v = round(x); k = r.random() < .5; e = abs(f * 1e6 / v / b - 1) * 100
    return H("Find the value of BRR for ‹b› baud with a ‹f› MHz peripheral clock (oversampling by 16).", v, [v // 16, v * 2, v + 16], 4, r"\(\frac{‹f›\times10^6}{‹b›}=‹x›\approx‹v›\). In hexadecimal, this is ‹ANS›.") if k or e < .01 else N(r"BRR = ‹v› is used for ‹b› baud at ‹f› MHz. Find the error of the baud rate.", e, [e * 2, e / 2, e * 10, e + 1], r"\%", r"The real rate, in baud, is \(\frac{‹f›\times10^6}{‹v›}=‹f*1e6/v›\). Compared with ‹b›, the error is ‹ANS›.", 3)
@c.t(9)
def spit(r):
    f, p, n = r.choice([42, 84, 16]), r.choice([2, 4, 8, 16, 32, 64]), r.choice([1, 4, 64, 256, 512, 1024]); s = f / p; k = r.random() < .4; return N(r"An SPI port has a ‹f› MHz clock and a prescaler of ‹p›. Find the SCK frequency.", s, [f, s * 2, s / 2, s / 8], "MHz", r"\(\frac{‹f›}{‹p›}=\)‹ANS›.") if k else N(r"SPI runs at \(‹s›\) MHz. How long does it take to send ‹n› byte‹'' if n==1 else 's'› without pauses?", 8 * n / s, [n / s, 9 * n / s * 2, 10 * n / s * 2, 4 * n / s], r"\mu s", r"\(\frac{8(‹n›)}{‹s›\times10^6}=\)‹ANS›.")
@c.t(9)
def i2ca(r):
    a, w = r.randrange(8, 0x78), r.randrange(2); return H("An I²C device has the 7-bit address ‹hx(a,2)›. Which byte is sent after START for ‹'reading' if w else 'writing'›?", a << 1 | w, [a, a << 1 | (1 - w), a | 0x80], 2, "Shift the address left by one and add R/W = ‹w›: ‹ANS›.")
@c.t(9)
def cann(r):
    n, b = r.randrange(0, 9), r.choice([125, 250, 500, 1000]); L_ = 47 + 8 * n; return N(r"A standard CAN frame carries ‹n› data byte‹'' if n==1 else 's'› at ‹b› kbps. How long does it take, without stuff bits and with the 3-bit pause?", L_ / b * 1e3, [(44 + 8 * n) / b * 1e3 * .8, max(8, 8 * n) / b * 1e3, (11 + 8 * n) / b * 1e3, 2 * L_ / b * 1e3], r"\mu s", r"\(47+8(‹n›)=‹L_›\) bits. \(\frac{‹L_›}{‹b›\times10^3}=\)‹ANS›.")
@c.t(9)
def canb(r):
    f, p, a, b = r.choice([(42, 6, 11, 2), (42, 3, 11, 2), (42, 12, 11, 2), (42, 24, 11, 2), (36, 4, 15, 2), (36, 9, 13, 2), (45, 5, 15, 2), (45, 9, 7, 2), (42, 21, 13, 2)]); q = 1 + a + b; k = r.random() < .5; return N(r"A CAN controller has a ‹f› MHz clock with BRP = ‹p›, TS1 = ‹a› and TS2 = ‹b› time quanta. Find the bit rate.", f * 1e3 / p / q, [f * 1e3 / p / (a + b), f * 1e3 / p, f * 1e3 / q / 10, f * 5e2 / p / q], "kbps", r"\(\frac{‹f›\times10^6}{‹p›(1+‹a›+‹b›)}=\)‹ANS›.") if k else N(r"A CAN bit has 1 + ‹a› + ‹b› time quanta (sync, TS1, TS2). Where is the sample point?", (1 + a) / q * 100, [a / q * 100 * .8, b / q * 100, a / (a + b) * 50, 50], r"\%", r"\(\frac{1+‹a›}{‹q›}\times100=\)‹ANS›.")
@c.t(9)
def arb(r):
    L = r.sample(range(0x050, 0x700), 3); a = min(L); return Mc("Three CAN nodes start at the same time with the identifiers ‹hx(L[0],3)›, ‹hx(L[1],3)› and ‹hx(L[2],3)›. Which one sends first?", [hx(a, 3), *[hx(x, 3) for x in L if x != a], "None, there is a collision"], "The lowest identifier has a dominant 0 first, where the others send 1: ‹hx(a,3)›.")
@c.t(9)
def rpu(r):
    V, k = r.choice([3.3, 5, 2.5]), r.random() < .5; tr, C_ = r.choice([(1000, 100), (1000, 200), (1000, 400), (300, 100), (300, 200)]); return N(r"Find the smallest I²C pull-up for \(V_{DD}=‹V›\) V, if a device may sink 3 mA at 0.4 V.", (V - .4) / 3 * 1e3, [V / 3 * 1e3 * 1.3, .4 / 3 * 1e3, (V - .4) * 1e3, (V - .4) / 3 * 500], r"\Omega", r"\(\frac{‹V›-0.4}{3\times10^{-3}}=\)‹ANS›.") if k else N(r"The rise time of an I²C line is \(0.847RC\) and may be ‹tr› ns. The bus has ‹C_› pF. Find the largest pull-up.", tr / .847 / C_, [tr / C_ * 2, .847 * tr / C_ / 1.5, tr / 2.2 / C_, C_ / tr], r"k\Omega", r"\(R=\frac{‹tr›\times10^{-9}}{0.847(‹C_›\times10^{-12})}=\)‹ANS›.")
@c.t(9)
def frm(r):
    b, n, p = r.choice([1200, 2400, 9600, 19200, 57600, 115200]), r.choice([1, 10, 50, 100, 256]), r.random() < .3; k = 11 if p else 10; return N(r"How long does a UART need for ‹n› byte‹'' if n==1 else 's'› at ‹b› baud, with 8 data bits, ‹'one parity bit' if p else 'no parity'› and 1 stop bit?", n * k / b * 1e3, [n * 8 / b * 1e3, n * 9 / b * 1e3, n * k / b * 2e3, n / b * 1e3], "ms", r"A frame has ‹k› bits. \(\frac{‹n›(‹k›)}{‹b›}=\)‹ANS›.")
@c.t(9)
def i2ct(r):
    n, s = r.choice([1, 2, 4, 6, 14]), r.choice([100, 400]); b = 9 * (n + 1); return N(r"A master writes ‹n› data byte‹'' if n==1 else 's'› to an I²C device at ‹s› kHz. The address byte comes first and each byte has an ACK. Find the time, without START and STOP.", b / s * 1e3, [8 * (n + 1) / s * 1e3, 9 * n / s * 1e3, 10 * (n + 2) / s * 1e3, b / s * 100], r"\mu s", r"\((‹n›+1)\times9=‹b›\) clocks. \(\frac{‹b›}{‹s›\times10^3}=\)‹ANS›.")
c.cases(9, "Which bus fits best: {}?", {"SPI": "a color display that needs 20 Mbps|an SD card", "I²C": "four slow sensors on two wires", "UART": "a GPS module that sends text to one microcontroller", "CAN": "the brake, engine and dashboard units of a car", "RS-485": "a 600 m line with 20 devices in a factory"}, "The best fit is {k}.")
c.cases(9, "Which part of a CAN frame is this: {}?", {"Identifier": "it gives the priority of the message", "DLC": "it tells how many data bytes follow", "CRC field": "it finds errors in the frame", "ACK slot": "any node that received the frame well sends a dominant bit here", "Data field": "it has 0 to 8 bytes"}, "It is the {k}.")

# ---------------------------------------------------------------- M10
c.module(10, "Introduction to real-time operating systems", "RTOS", "Weeks 16 and 17. FreeRTOS documents; syllabus reading: Brown, Discovering the STM32 Microcontroller", r"""
Tell when an RTOS is worth using
Explain tasks, states, priorities and the scheduler
Use queues, semaphores and mutexes safely
Check deadlines with utilization and response time
""", r"""
CPU utilization :: U=\sum\frac{C_i}{T_i}
Rate-monotonic limit :: U\le n\left(2^{1/n}-1\right)\to0.693
Earliest-deadline-first limit :: U\le1
Response time of a task :: R_i=C_i+\sum_{j\in hp(i)}\left\lceil\frac{R_i}{T_j}\right\rceil C_j
Ticks for a delay :: \text{ticks}=t\times f_{tick}
Cost of context switching :: \text{load}=\frac{t_{switch}}{\text{time between switches}}
RAM for tasks :: \text{RAM}=n\times(\text{stack words}\times4+TCB)
""", r"""
A small program is one loop. When a product must read sensors, drive a display, talk on CAN and react to an alarm, one loop becomes hard to write and slow to answer. An RTOS divides the work into tasks.

# 10.1 What does "real-time" mean?
**Real-time does not mean fast. It means predictable:** the result must be right **and** come before its **deadline**. This is called **determinism**.
| Kind | A missed deadline | Example
| **Hard** | is a failure | airbag, pacemaker
| **Firm** | makes the result useless | a lost video frame in inspection
| **Soft** | lowers the quality | music, user interface
When is an RTOS worth it?
| Bare-metal super loop | RTOS
| simple, small, no extra RAM | needs some KB of flash and RAM
| the slowest job delays all | an urgent job goes first
| good for one or two jobs | good for many jobs with different deadlines

# 10.2 Tasks and their states
A **task** is a function with an endless loop, its own **stack** and a **priority**.
!states | States of a task in FreeRTOS. | 560
- **Running**: has the CPU. Only one task at a time.
- **Ready**: could run, but a task of the same or higher priority is running.
- **Blocked**: waits for time or for an event. It uses **no CPU time**.
- **Suspended**: taken out by vTaskSuspend.
**FreeRTOS example:**
1. void vBlink(void *p) {
2. for (;;) { HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
3. vTaskDelay(pdMS_TO_TICKS(500)); } }
4. xTaskCreate(vBlink, "blink", 128, NULL, 1, NULL);
5. vTaskStartScheduler();
A task must **never return**. In FreeRTOS a **higher number** means a higher priority. This is the opposite of the NVIC.
@RAM for tasks
where: TCB = task control block, about 100 bytes ; 4 = bytes in a word

# 10.3 The scheduler
The **tick** interrupt (SysTick, usually 1000 Hz) wakes the scheduler.
@Ticks for a delay
- **Preemptive**: a task with higher priority that becomes ready takes the CPU at once.
- **Round robin**: tasks with the same priority share the CPU, one tick each.
- **Cooperative**: a task runs until it gives up the CPU.
Saving one task and restoring another is a **context switch**. On a Cortex-M it is done in the **PendSV** handler and takes a few μs.
@Cost of context switching

# 10.4 Will all deadlines be met?
@CPU utilization
where: C_i = worst execution time of task i ; T_i = its period
Above 1 it is impossible. **Rate-monotonic scheduling (RMS):** the shorter the period, the higher the priority. It is surely safe below:
@Rate-monotonic limit
where: n = number of tasks
Between this limit and 1, look at the **response time** of each task, and repeat until it does not change.
@Response time of a task
where: hp(i) = tasks with a higher priority than task i
ex: response time
Task 1: C = 1, T = 4. Task 2: C = 2, T = 6. Task 3: C = 3, T = 13 (ms).
$ U&=\frac14+\frac26+\frac3{13}=0.814
This is above the limit of 0.78, so check task 3. Start with R = 3 + 1 + 2 = 6.
$ R&=3+\left\lceil\frac64\right\rceil(1)+\left\lceil\frac66\right\rceil(2)=7
$ R&=3+\left\lceil\frac74\right\rceil(1)+\left\lceil\frac76\right\rceil(2)=9
$ R&=3+\left\lceil\frac94\right\rceil(1)+\left\lceil\frac96\right\rceil(2)=10
$ R&=3+\left\lceil\frac{10}4\right\rceil(1)+\left\lceil\frac{10}6\right\rceil(2)=10
ans: 10 ms, which is before 13 ms, so the deadline is met
@Earliest-deadline-first limit
**EDF** gives the CPU to the task whose deadline is nearest. It can use the CPU fully, but it is harder to build.

# 10.5 Tasks that work together
| Object | Use
| **Queue** | sends data from one task (or ISR) to another
| **Binary semaphore** | a signal: "it happened", often from an ISR
| **Counting semaphore** | counts events, or free places
| **Mutex** | protects something shared, such as a UART or a display
| **Event group** | waits for several flags
| **Software timer** | calls a function later
Inside an ISR use only functions that end in **FromISR**. Good design: the ISR gives a semaphore, and a task does the work (**deferred interrupt processing**).
A **race condition** happens when two tasks change the same variable. The part that must not be disturbed is the **critical section**.

# 10.6 What can go wrong
- **Deadlock**: two tasks wait for each other forever. Take the mutexes always in the same order.
- **Priority inversion**: a low task holds a mutex that a high task needs, and a middle task keeps the low one from running. This stopped the Mars Pathfinder in 1997. The cure is **priority inheritance**, which FreeRTOS mutexes have.
- **Starvation**: a low task never runs, because a higher one never blocks.
- **Stack overflow**: turn on configCHECK_FOR_STACK_OVERFLOW.
**Other RTOSes:** Zephyr, ThreadX (Azure RTOS), Mbed OS, VxWorks, QNX. ST offers FreeRTOS in CubeMX through the **CMSIS-RTOS** functions.

tip: Key ideas
- Real-time means predictable, not fast.
- A blocked task uses no CPU time.
- FreeRTOS: higher number, higher priority.
- Queue for data, semaphore for a signal, mutex for sharing.

trap:
- HAL_Delay in a task: it keeps the CPU busy. Use vTaskDelay.
- Using a normal queue function in an ISR.
- Letting a task function return.
- Protecting data with a semaphore that has no priority inheritance.
""", r"""
Real-time means that a system is :: predictable, and meets its deadlines :: very fast :: always connected :: without interrupts :: Determinism.
A missed deadline is a failure in a :: hard real-time system :: soft real-time system :: batch system :: super loop only :: Such as an airbag.
Which task state uses no CPU time and waits for an event? :: Blocked :: Running :: Ready :: Preempted :: vTaskDelay blocks a task.
How many tasks can be in the Running state on a chip with one core? :: 1 :: 2 :: as many as are ready :: none :: The others wait.
In FreeRTOS, a higher priority number means :: a more urgent task :: a less urgent task :: a longer stack :: a longer period :: The NVIC does the opposite.
What does the scheduler do? :: Chooses which task runs :: Makes the clock signal :: Erases the flash :: Writes the task code :: By priority and time.
What is a context switch? :: Saving one task and restoring another :: Changing the supply voltage :: Moving code to RAM :: A change of clock source :: Registers and stack pointer.
Which object sends data from one task to another? :: Queue :: Mutex :: Binary semaphore :: Critical section :: Data are copied in order.
Which object protects a shared UART? :: Mutex :: Queue set :: Software timer :: Event group :: Mutual exclusion, with priority inheritance.
Two tasks wait for each other forever. This is :: deadlock :: starvation :: preemption :: tail-chaining :: Take resources always in the same order.
A high task waits for a low task that cannot run because of a middle task. This is :: priority inversion :: round robin :: deadlock :: bus-off :: Priority inheritance is the cure.
In rate-monotonic scheduling, the highest priority goes to the task with the :: shortest period :: longest period :: longest execution time :: largest stack :: It runs most often.
Which functions of FreeRTOS may be called from an interrupt? :: Those that end in FromISR :: All of them :: vTaskDelay only :: xTaskCreate only :: Normal functions might block.
What replaces HAL_Delay inside a task? :: vTaskDelay :: a for-loop :: SysTick_Config :: WFI :: Other tasks run in the meantime.
Tasks of the same priority that share the CPU in turns are scheduled by :: round robin :: EDF :: polling :: rate-monotonic rules :: One tick each.
What is usually the tick source of FreeRTOS on a Cortex-M? :: SysTick :: RTC :: IWDG :: PLL :: Mostly 1000 Hz.
Each task of an RTOS has its own :: stack :: flash :: CPU :: vector table :: And a task control block.
""")
@c.t(10)
def util(r):
    n = r.choice([2, 3]); T_ = sorted(r.sample([5, 10, 20, 40, 50, 100], n)); C_ = [round(t * r.choice([.1, .15, .2, .3]), 2) for t in T_]; U = sum(a / b for a, b in zip(C_, T_)); s = ", ".join(f"{a:g} ms every {b} ms" for a, b in zip(C_, T_)); e = "+".join(rf"\frac{{{a:g}}}{{{b}}}" for a, b in zip(C_, T_))
    return N(r"‹n› tasks need ‹s›. Find the CPU utilization.", U * 100, [sum(C_) / sum(T_) * 100, U / n * 100, 100 - U * 100, max(a / b for a, b in zip(C_, T_)) * 100], r"\%", r"\(U=‹e›=‹U›\). In percent, this is ‹ANS›.")
@c.t(10)
def rms(r):
    n = r.choice([2, 3, 4]); L_ = n * (2 ** (1 / n) - 1); U = r.choice([.4, .55, .65, .72, .8, .88, .95, 1.1]); a = "Yes, U is below the rate-monotonic limit" if U <= L_ else "No, the CPU is overloaded" if U > 1 else "It is not sure; a closer check is needed"
    return Mc("‹n› periodic tasks have a total utilization of \\(‹U›\\). With rate-monotonic priorities, are all deadlines surely met?", [a, *[x for x in ("Yes, U is below the rate-monotonic limit", "No, the CPU is overloaded", "It is not sure; a closer check is needed", "Yes, for any value of U") if x != a]], r"The limit is \(‹n›(2^{1/‹n›}-1)=‹L_›\). The value of U is " + "‹'below it' if U<=L_ else 'above 1' if U>1 else 'between the limit and 1'›.")
@c.t(10)
def tick(r):
    f, t = r.choice([100, 200, 500, 1000]), r.choice([10, 20, 50, 100, 250, 500, 2000]); return I("The tick rate of an RTOS is ‹f› Hz. How many ticks are ‹t› ms?", f * t // 1000, [t if f != 1000 else t // 10, f * t // 100, f * t // 500], "ticks", r"\(\frac{‹t›}{1000}(‹f›)=\)‹ANS›.")
@c.t(10)
def resp(r):
    T_ = sorted(r.sample([4, 5, 6, 8, 10, 12], 2)); C_ = [r.choice([1, 2]), r.choice([1, 2, 3])]; c3 = r.choice([2, 3, 4, 5]); T3 = r.choice([15, 20, 25, 30])
    if C_[0] / T_[0] + C_[1] / T_[1] + c3 / T3 > .95: return resp(r)
    R = c3 + sum(C_); s = [R]
    while True:
        q = c3 + sum(-(-R // t) * k for t, k in zip(T_, C_))
        if q == R: break
        R = q; s.append(R)
    return I("Three tasks (C, T in ms): (‹C_[0]›, ‹T_[0]›), (‹C_[1]›, ‹T_[1]›) and (‹c3›, ‹T3›), with rate-monotonic priorities. Find the worst response time of the third task.", R, [c3 + sum(C_) if c3 + sum(C_) != R else R + 2, c3, R + C_[0], T3], "ms", "Repeat R = ‹c3› + ⌈R/‹T_[0]›⌉·‹C_[0]› + ⌈R/‹T_[1]›⌉·‹C_[1]›: ‹' → '.join(map(str,s))›, and it stays there. The answer is ‹ANS›.")
@c.t(10)
def swch(r):
    s, f = r.choice([2, 3, 5, 10]), r.choice([1000, 2000, 5000, 10000]); return N(r"A context switch takes ‹s› μs, and there are ‹f› switches per second. What part of the CPU time is lost?", s * f / 1e4, [s * f / 1e3, s / f * 1e3, 100 - s * f / 1e4, s * f / 2e4], r"\%", r"\((‹s›\times10^{-6})(‹f›)\times100=\)‹ANS›.")
@c.t(10)
def rtram(r):
    n, w, t = r.choice([3, 4, 5, 6, 8]), r.choice([128, 256, 512]), r.choice([92, 100, 104]); v = n * (4 * w + t); return I("A system has ‹n› tasks. Each has a stack of ‹w› words (4 bytes each) and a control block of ‹t› bytes. How much RAM do the tasks need?", v, [n * (w + t), n * 4 * w, 4 * w + t], "bytes", "‹n› × (‹w› × 4 + ‹t›) = ‹ANS›.")
@c.t(10)
def who(r):
    P_ = r.sample(range(1, 6), 3); st = ["ready", "ready", r.choice(["ready", "blocked", "blocked"])]; r.shuffle(st); L = ["A", "B", "C"]; a = max((p, x) for p, x, s in zip(P_, L, st) if s == "ready")[1]; return Mc("In FreeRTOS, task A has priority ‹P_[0]› (‹st[0]›), task B has ‹P_[1]› (‹st[1]›) and task C has ‹P_[2]› (‹st[2]›). Which task runs?", ["Task " + a, *["Task " + x for x in L if x != a], "The idle task"], "Only ready tasks count, and the highest number wins: task ‹a›.")
c.cases(10, "Which RTOS object fits: {}?", {"Queue": "a sensor task sends its readings to a display task", "Binary semaphore": "an interrupt tells a task that a key was pressed", "Mutex": "two tasks print on the same UART", "Counting semaphore": "keeping track of how many of 5 buffers are free", "Software timer": "turning off the backlight 10 s after the last key"}, "The best fit is a {k}.")
c.cases(10, "Name the problem: {}.", {"Deadlock": "task 1 holds the SPI and waits for the display, while task 2 holds the display and waits for the SPI", "Priority inversion": "an urgent task waits for a mutex of a low task, which is kept off the CPU by a middle task", "Starvation": "a low task never runs, because a high task never blocks", "Race condition": "two tasks add 1 to the same variable, and one of the additions is lost", "Stack overflow": "a task with a large local array damages the memory of another task"}, "This is {k}.")
c.cases(10, "What kind of real-time system is this: {}?", {"Hard real-time": "an airbag controller|a pacemaker", "Soft real-time": "a music player|a video call", "Firm real-time": "camera inspection, where a late picture is thrown away", "Not real-time": "a program that prints the payroll at night"}, "It is {k}.")
