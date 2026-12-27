from de2_core import *

c.module(4, "ARM Cortex-M and the STM32F4", "Cortex-M & STM32F4", "Weeks 4 and 5. Syllabus reading: Brown, Discovering the STM32 Microcontroller; ST RM0090 and STM32F407 data sheet", r"""
Describe the Cortex-M4 core and its registers
Find memory and peripheral addresses in the memory map
Set the clock with the PLL
List the peripherals of the STM32F4 and the bus of each
""", r"""
PLL output clock :: f_{SYSCLK}=\frac{f_{HSE}}{M}\times\frac{N}{P}
PLL clock for USB :: f_{USB}=\frac{f_{HSE}}{M}\times\frac{N}{Q}=48\ \mathrm{MHz}
Bus clock :: f_{APB}=\frac{f_{SYSCLK}}{\text{AHB prescaler}\times\text{APB prescaler}}
Timer clock :: f_{TIM}=2f_{APB}\ \ (\text{if the APB prescaler}\gt1)
Execution time :: t=\frac{IC\times CPI}{f}
Pipeline speedup :: S=\frac{n\,k}{k+n-1}
Address of a GPIO port :: A=4002\,0000_{16}+400_{16}\times i
Bit-band alias :: A=A_{alias}+32\,b+4\,n
""", r"""
Most microcontrollers sold today have an **ARM Cortex-M** core. ARM designs the core and licenses it; companies such as ST, NXP and Texas Instruments add memory and peripherals. So what you learn on one is useful on many.

# 4.1 The Cortex-M family
| Core | For | Notes
| M0, M0+ | simple, low power | replaces 8-bit chips
| M3 | general use | hardware divide
| **M4, M4F** | signal processing | DSP instructions; F = floating-point unit
| M7 | high speed | caches, two instructions at once
| M23, M33 | security | TrustZone
All are **32-bit RISC** cores that run **Thumb-2** code (16-bit and 32-bit instructions mixed). The M3 and M4 have a **three-stage pipeline** (fetch, decode, execute) and separate buses for code and data (Harvard style).
@Execution time
where: IC = number of instructions ; CPI = average clocks for each
@Pipeline speedup
where: k = stages ; n = instructions

# 4.2 Core registers
| Register | Use
| R0 to R12 | general
| **R13 = SP** | stack pointer (main MSP, process PSP)
| **R14 = LR** | link register: the return address
| **R15 = PC** | program counter
| xPSR | flags N, Z, C, V, and the exception number
| PRIMASK, BASEPRI | turn interrupts off, all or below a priority
**N** is negative, **Z** zero, **C** carry, **V** signed overflow. Unlike the 8085, the 32-bit registers are all equal: any of them can be the result of an operation. It is a **load-store** machine: only LDR and STR touch memory.

# 4.3 The STM32F4
!stm32 | Main blocks of the STM32F407. | 600
| Feature | STM32F407
| Core | Cortex-M4F, up to 168 MHz
| Flash | up to 1 MB
| SRAM | 192 KB (128 KB + 64 KB core-coupled memory)
| Supply | 1.8 to 3.6 V; many pins accept 5 V
| Timers | up to 17
| ADC, DAC | three 12-bit ADC, two 12-bit DAC
| Serial | USART/UART, SPI, I²C, two CAN, USB, Ethernet
| DMA | two controllers, 8 streams each
The Discovery board has the F407; the Nucleo-F401RE has a smaller brother (84 MHz) in Arduino form.

# 4.4 Memory map
The 4 GB address space is fixed in parts, and everything is **memory-mapped**: a peripheral is used by reading and writing its registers.
| Address | What
| 0000 0000H | copy of the boot memory
| 0800 0000H | flash (your program)
| 1000 0000H | core-coupled RAM
| 2000 0000H | SRAM
| 4000 0000H | peripherals
| E000 0000H | core peripherals: SysTick, NVIC
@Address of a GPIO port
where: i = 0 for A, 1 for B, 2 for C, and so on
In C: *(volatile uint32_t *)0x40020014 = 1; writes the output register of port A. With the header files of ST this is GPIOA->ODR = 1;
**Bit-banding** gives each bit of a small area its own word address, so one bit is changed in one step.
@Bit-band alias
where: A_{alias} = 2200 0000H for SRAM, 4200 0000H for peripherals ; b = byte offset ; n = bit number
**Boot pins** choose where to start: flash, system memory (the ST bootloader) or SRAM. At reset the core reads the first word as the stack pointer, and the second as the address of the reset handler.

# 4.5 Clocks
| Source | Frequency | Notes
| HSI | 16 MHz inside | ready at once, about 1%
| HSE | 4 to 26 MHz crystal | exact (8 MHz on the Discovery board)
| LSI | about 32 kHz | watchdog
| LSE | 32.768 kHz crystal | real-time clock
The **PLL** multiplies the frequency.
@PLL output clock
where: M = input divider (the result must be 1 to 2 MHz) ; N = multiplier ; P = 2, 4, 6 or 8
@PLL clock for USB
ex: 168 MHz
HSE = 8 MHz, M = 8, N = 336, P = 2, Q = 7.
$ f_{SYSCLK}&=\frac{8}{8}\times\frac{336}{2}=168\ \mathrm{MHz}
$ f_{USB}&=\frac{336}{7}=48\ \mathrm{MHz}
ans: 168 MHz for the core and 48 MHz for USB
The clock goes on to the buses:
| Bus | Highest | Peripherals
| AHB1 | 168 MHz | GPIO, DMA
| APB2 | 84 MHz | TIM1, TIM8, USART1, ADC, SPI1
| APB1 | 42 MHz | TIM2 to TIM7, USART2, I²C, CAN, DAC
@Bus clock
@Timer clock
**First step for every peripheral: turn on its clock** in the RCC registers (for example RCC->AHB1ENR |= 1; for port A). To save power, all of them are off after a reset.

tip: Key ideas
- Cortex-M4: 32-bit, load-store, three-stage pipeline.
- SP = R13, LR = R14, PC = R15.
- Flash 0800 0000H, SRAM 2000 0000H, peripherals 4000 0000H.
- Turn on the clock of the peripheral first.

trap:
- Using a peripheral whose clock is off. It ignores you.
- Forgetting volatile for registers.
- Forgetting the ×2 of the timer clock.
- A PLL input outside 1 to 2 MHz.
""", r"""
The Cortex-M4 core is designed by :: ARM :: ST :: Intel :: Microchip :: ST adds memory and peripherals.
How many bits does the Cortex-M4 have? :: 32 :: 8 :: 16 :: 64 :: Registers and ALU.
Which instruction set do Cortex-M processors run? :: Thumb-2 :: x86 :: 8085 :: only 64-bit ARM :: A mix of 16-bit and 32-bit instructions.
Which register holds the return address after BL? :: LR (R14) :: SP (R13) :: PC (R15) :: R0 :: Link register.
R15 of the Cortex-M4 is the :: program counter :: stack pointer :: link register :: flag register :: R13 is SP and R14 is LR.
In a load-store architecture, memory is accessed only by :: load and store instructions :: any instruction :: DMA :: the ALU :: LDR and STR.
Where is the flash of the STM32F4? :: 0800 0000H :: 2000 0000H :: 4000 0000H :: E000 0000H :: SRAM starts at 2000 0000H.
Where do the peripheral registers of the STM32F4 start? :: 4000 0000H :: 0800 0000H :: 2000 0000H :: 0000 0000H :: Memory-mapped.
What must be done before using a GPIO port of the STM32F4? :: Turn on its clock in the RCC :: Erase the flash :: Start the RTOS :: Set the watchdog :: Clocks are off after a reset.
The F in Cortex-M4F means :: floating-point unit :: fast flash :: first version :: fixed point :: Single precision.
What multiplies the crystal frequency to 168 MHz? :: PLL :: Prescaler :: SysTick :: DMA :: Phase-locked loop.
The pipeline of the Cortex-M4 has :: 3 stages :: 1 stage :: 5 stages :: 13 stages :: Fetch, decode, execute.
On which bus are the GPIO ports of the STM32F4? :: AHB1 :: APB1 :: APB2 :: SPI :: The fast bus.
Which clock source is inside the chip and ready at reset? :: HSI, 16 MHz :: HSE :: LSE :: PLL :: High-speed internal oscillator.
What are the first two words that the core reads at reset? :: Initial stack pointer and reset handler address :: The device number :: Two instructions :: The flags and R0 :: They are the start of the vector table.
Which feature lets a program change one bit with one write? :: Bit-banding :: Pipelining :: Boot pins :: Burst mode :: Each bit has its own word address.
""")
@c.t(4)
def pllq(r):
    h, M, N_, P_ = r.choice([(8, 8, 336, 2), (8, 4, 168, 2), (25, 25, 336, 2), (8, 8, 336, 4), (16, 16, 336, 4), (8, 8, 200, 2), (16, 8, 100, 2), (8, 8, 320, 2), (12, 12, 240, 2), (8, 4, 180, 6)]); v = h / M * N_ / P_; return N(r"An STM32F4 has a ‹h› MHz clock source with PLL values M = ‹M›, N = ‹N_› and P = ‹P_›. Find SYSCLK.", v, [h * N_ / P_ / 10, v * 2, v / 2, h / M * N_ / (P_ + 2)], "MHz", r"\(\frac{‹h›}{‹M›}\times\frac{‹N_›}{‹P_›}=\)‹ANS›.")
@c.t(4)
def plln(r):
    h, M, P_, f = r.choice([(8, 8, 2, 168), (8, 8, 2, 100), (8, 4, 2, 120), (25, 25, 2, 84), (16, 16, 4, 84), (12, 12, 2, 144), (8, 8, 4, 48)]); v = int(f * P_ * M / h); return I("Which PLL multiplier N gives ‹f› MHz from a ‹h› MHz crystal with M = ‹M› and P = ‹P_›?", v, [f, v // 2, v * 2], "", r"\(N=‹f›\times‹P_›\div\frac{‹h›}{‹M›}=\)‹ANS›.")
@c.t(4)
def apbq(r):
    f, a, p = r.choice([168, 144, 120, 100, 84, 48]), r.choice([1, 1, 2]), r.choice([2, 4, 8, 16]); k = r.random() < .5; b = f / a / p; return N(r"SYSCLK is ‹f› MHz, the AHB prescaler is ‹a› and the APB prescaler is ‹p›. Find the ‹'clock of the timers on this bus' if k else 'APB clock'›.", 2 * b if k else b, [b, 4 * b, f / a, b / 2] if k else [2 * b, f / a, b / 2, f / p * 3], "MHz", r"\(\frac{‹f›}{‹a›\times‹p›}=‹b›\) MHz. " + ("The timers get twice this: ‹ANS›." if k else "The answer is ‹ANS›."))
@c.t(4)
def gpad(r):
    i = r.randrange(9); o, n = r.choice([(0, "MODER (offset 00H)"), (0x10, "IDR (offset 10H)"), (0x14, "ODR (offset 14H)"), (0x18, "BSRR (offset 18H)")]); v = 0x40020000 + 0x400 * i + o; return H("Port A of the STM32F4 starts at 40020000H, and each port takes 400H bytes. Find the address of ‹n› of port ‹'ABCDEFGHI'[i]›.", v, [v + 0x400, v - 0x400 if i else v + 0x800, 0x40020000 + 0x100 * i + o + 4], 8, "Port ‹'ABCDEFGHI'[i]› is number ‹i›: 40020000H + ‹i› × 400H + ‹hx(o,2)› = ‹ANS›.")
@c.t(4)
def bitb(r):
    p = r.random() < .5; b, n = r.randrange(0, 0x800, 4) + r.randrange(4), r.randrange(8); base, al = (0x20000000, 0x22000000) if p else (0x40000000, 0x42000000); v = al + 32 * b + 4 * n; return H("Find the bit-band alias address of bit ‹n› of the byte at ‹hx(base+b,8)›. The alias area starts at ‹hx(al,8)›.", v, [al + 8 * b + n, al + 32 * b + n, base + 32 * b + 4 * n], 8, r"The byte offset is ‹hx(b,3)›. ‹hx(al,8)› + 32 × ‹hx(b,3)› + 4 × ‹n› = ‹ANS›.")
@c.t(4)
def cyct(r):
    k, f = r.choice([1, 2, 3, 12, 14, 100, 1000]), r.choice([16, 48, 84, 100, 168]); return N(r"How long do ‹k› clock‹'' if k==1 else 's'› take in an STM32F4 at ‹f› MHz?", k / f * 1e3, [k / f * 1e2, k * f, f / k * 1e3 if k != f else 5, k / f * 2e3], "ns", r"\(\frac{‹k›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(4)
def pipe(r):
    k, n, T, s = r.choice([4, 5, 6, 8]), r.choice([10, 20, 50, 100, 200]), r.choice([2, 5, 10]), r.random() < .5
    return N(r"A ‹k›-stage pipeline with a ‹T› ns clock runs ‹n› instructions without stalls. Find the total time.", (k + n - 1) * T, [n * k * T, n * T, (k + n) * T * 1.1, k * T], "ns", r"\((‹k›+‹n›-1)(‹T›)=\)‹ANS›.") if s else N(r"How many times faster is a ‹k›-stage pipeline than no pipeline, for ‹n› instructions without stalls?", n * k / (k + n - 1), [k * 1.2, n / k, (k + n - 1) / k, k / 2], "", r"\(\frac{‹n›(‹k›)}{‹k›+‹n›-1}=\)‹ANS›. The limit is ‹k›.")
@c.t(4)
def extime(r):
    n, cp, f = r.choice([2, 5, 10, 20, 50]), r.choice([1.2, 1.5, 2, 2.5, 4, 8]), r.choice([5, 8, 16, 20, 100, 200]); return N(r"A program of ‹n› million instructions runs with an average of \(‹cp›\) clocks per instruction at ‹f› MHz. Find its execution time.", n * cp / f, [n / f, n * f / cp / 1000, n / (cp * f), 2 * n * cp / f], "s", r"\(t=\frac{(‹n›\times10^6)(‹cp›)}{‹f›\times10^6}=\)‹ANS›.")
c.cases(4, "In which area of the STM32F4 memory map is this: {}?", {"Flash, from 0800 0000H": "the program|constant tables", "SRAM, from 2000 0000H": "the variables|the stack", "Peripherals, from 4000 0000H": "the output register of GPIOA|the control register of a USART", "Core peripherals, from E000 0000H": "the SysTick timer|the NVIC registers"}, "It is in: {k}.")
c.cases(4, "Which clock source fits: {}?", {"HSE": "an exact 8 MHz crystal for USB and fast serial links", "HSI": "starting at once with no outside parts", "LSE": "a 32.768 kHz crystal for the calendar", "LSI": "the independent watchdog, with a simple oscillator inside"}, "It is the {k}.")

# ---------------------------------------------------------------- M5
c.module(5, "Assemblers, interpreters and debuggers", "Tools & Thumb-2", "Weeks 6 and 7. Syllabus reading: Brown, Discovering the STM32 Microcontroller; ST STM32CubeIDE, Mbed and MicroPython documents", r"""
Follow source code to the machine code in flash
Read and write simple ARM assembly
Compare STM32CubeIDE, Mbed and MicroPython
Use a debugger: breakpoints, stepping, watch
""", r"""
Shift of an operand :: \mathrm{LSL}\ \#k:\ N\times2^{k},\qquad\mathrm{LSR}\ \#k:\ \left\lfloor\frac{N}{2^{k}}\right\rfloor
Load with offset :: \text{address}=R_n+\text{offset}
Array element :: \text{address}=R_n+R_m\times2^{k}
Post-index :: \text{address}=R_n,\ \text{then}\ R_n=R_n+\text{offset}
Branch target :: \text{target}=PC+4+\text{offset}
Flash used :: \text{flash}=\text{.text}+\text{.data}
RAM used :: \text{RAM}=\text{.data}+\text{.bss}+\text{stack}+\text{heap}
""", r"""
You can program an STM32 in assembly, in C or C++, or in Python. This module shows how each of them reaches the chip.

# 5.1 From source to chip
!tools | From source code to a running program. | 600
| Tool | Work
| Preprocessor | carries out #include and #define
| **Compiler** | C to assembly or object code
| **Assembler** | assembly to object code
| **Linker** | joins the object files and gives addresses (from the linker script)
| **Programmer** | writes the result (.elf, .hex, .bin) to flash, through ST-LINK
| **Debugger** | runs the program under your control
| **Interpreter** | reads the source and does it line by line, on the chip
A compiler that runs on a PC and makes code for another processor is a **cross-compiler** (arm-none-eabi-gcc).
| Section | Contents | Where
| .text | code and constants | flash
| .data | variables with a starting value | the values in flash, copied to RAM at the start
| .bss | variables that start at 0 | RAM
@Flash used
@RAM used

# 5.2 The ARM instruction set
Form: **op{S} Rd, Rn, operand2**. The destination comes first. With **S** the flags are changed (ADDS).
| Group | Examples
| Move | MOV R0, #5; MOVW and MOVT for 32-bit numbers; MVN (inverted)
| Arithmetic | ADD, ADC, SUB, SBC, RSB, MUL, UDIV, SDIV, MLA
| Logic | AND, ORR, EOR, BIC (clear bits)
| Shift | LSL, LSR, ASR, ROR
| Compare | CMP, CMN, TST, TEQ
| Memory | LDR, STR, LDRB, STRB, LDRH, LDM, STM, PUSH, POP
| Branch | B, BL (call), BX LR (return), CBZ, CBNZ
@Shift of an operand
The second operand can be shifted in the same instruction: ADD R0, R1, R1, LSL #2 gives R0 = R1 + 4·R1 = 5·R1.
**Conditions** after a compare: EQ, NE, HI and LS (unsigned), GT, LE, GE, LT (signed), MI, PL.

# 5.3 Addressing memory
| Form | Example | Meaning
| Offset | LDR R0, [R1, #8] | address R1 + 8
| Pre-index | LDR R0, [R1, #8]! | the same, and R1 = R1 + 8
| Post-index | LDR R0, [R1], #4 | address R1, then R1 = R1 + 4
| Register | LDR R0, [R1, R2, LSL #2] | address R1 + 4·R2
@Load with offset
@Post-index
@Array element
ex: walking through an array
R1 = 2000 0100H. LDR R0, [R1], #4 is done three times.
Each time R1 grows by 4 bytes.
$ 100_{16}+3(4)&=10C_{16}
ans: R1 = 2000 010CH
**Example program.** Sum of ten words:
1. LDR R1, =list ; address of the array
2. MOV R2, #10 ; counter
3. MOV R0, #0 ; sum
4. loop: LDR R3, [R1], #4 ; next word
5. ADD R0, R0, R3
6. SUBS R2, R2, #1 ; one less, and set the flags
7. BNE loop
8. BX LR ; return; the result is in R0
**Calling rule (AAPCS):** the first four arguments go in R0 to R3, and the result returns in R0. A function must keep R4 to R11 as they were.
@Branch target
where: \text{offset} = signed number in the instruction ; 4 = because of the pipeline, PC is read as the present address + 4

# 5.4 STM32CubeIDE
ST's free tool, based on Eclipse and GCC. **CubeMX** inside it lets you click the pins and the clock tree, and it writes the start-up code.
| Level | Example | Notes
| Registers (CMSIS) | GPIOA->BSRR = 1 << 5; | smallest and fastest
| LL library | LL_GPIO_SetOutputPin(GPIOA, LL_GPIO_PIN_5); | thin
| **HAL** library | HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, GPIO_PIN_SET); | easy to move to another STM32; larger
Write your code only between the **USER CODE** marks, or CubeMX will erase it.

# 5.5 Mbed and Mbed Studio
**Mbed OS** is a C++ platform for Cortex-M boards, with an RTOS inside. The pins are objects:
DigitalOut led(LED1); while (true) { led = !led; ThisThread::sleep_for(500ms); }
It is short and works on many boards. **Heads-up:** Arm ended Mbed in **July 2026**, so for new projects use STM32CubeIDE; the online tools no longer build Mbed projects, but the source code stays available and the ideas are the same.

# 5.6 MicroPython
A small Python 3 **interpreter** that runs on the chip itself. Commands can be tried live in the **REPL**.
from machine import Pin; led = Pin("PA5", Pin.OUT); led.toggle()
| | C (compiled) | MicroPython (interpreted)
| Speed | fast | often 10 to 100 times slower
| Memory | small | the interpreter needs about 256 KB of flash
| Test cycle | build and flash | type and see
| Timing | exact | the garbage collector may pause it

# 5.7 Debugging
**ST-LINK** talks to the chip with **SWD** (two wires: SWDIO and SWCLK) or **JTAG** (four or five wires).
- **Breakpoint**: stop at a line. The Cortex-M4 has 6 in hardware.
- **Step into, over, out**.
- **Watch** variables and registers; **live expressions** while it runs.
- **Watchpoint**: stop when a variable changes.
- **SWO** or a UART for printf messages.
If the program ends in **HardFault_Handler**, look for a bad pointer, a stack that is too small, or a peripheral without a clock.

tip: Key ideas
- Compiler: before running. Interpreter: while running.
- .data uses flash **and** RAM.
- SUBS changes flags, SUB does not.
- SWD needs only two wires.

trap:
- Forgetting the S, so that BNE looks at old flags.
- Mixing up pre-index and post-index.
- Writing code outside the USER CODE marks.
- Debugging with full optimization: lines seem to jump.
""".replace("| | C (compiled)", "| &nbsp; | C (compiled)"), r"""
Which tool joins object files and gives them addresses? :: Linker :: Compiler :: Assembler :: Debugger :: It follows the linker script.
Which tool changes assembly language to machine code? :: Assembler :: Interpreter :: Linker :: Editor :: One line, one instruction.
A program that runs source code line by line on the chip is :: an interpreter :: a compiler :: a linker :: an assembler :: MicroPython, for example.
A compiler on a PC that makes code for an ARM chip is a :: cross-compiler :: self-compiler :: interpreter :: bootloader :: For example arm-none-eabi-gcc.
Which section holds variables that start at zero? :: .bss :: .text :: .data :: .rodata :: It takes no flash for the values.
Which section takes both flash and RAM? :: .data :: .bss :: .text :: stack :: The starting values are copied from flash.
What does the S in ADDS mean? :: Change the flags :: Signed numbers :: Short instruction :: Store the result in memory :: ADD leaves the flags alone.
Which instruction calls a subroutine in ARM assembly? :: BL :: B :: BX LR :: PUSH :: It saves the return address in LR.
How does a simple function return? :: BX LR :: BL LR :: MOV LR, PC :: RET :: Branch to the address in the link register.
In the ARM calling rule, the result of a function is in :: R0 :: R4 :: LR :: R12 :: Arguments go in R0 to R3.
Which ARM instruction clears chosen bits? :: BIC :: ORR :: EOR :: MVN :: Bit clear.
LDR R0, [R1], #4 is an example of :: post-index addressing :: pre-index addressing :: immediate addressing :: an implied operand :: R1 is changed after the load.
Which part of STM32CubeIDE makes the start-up code from a picture of the pins? :: CubeMX :: GDB :: SWO :: HAL :: You choose pins and clocks by clicking.
Which level of ST software is the easiest to move between STM32 families? :: HAL :: Direct registers :: Assembly :: Machine code :: Hardware abstraction layer.
How many signal wires does SWD need? :: 2 :: 4 :: 5 :: 8 :: SWDIO and SWCLK.
What stops the program at a chosen line? :: Breakpoint :: Watchdog :: Prescaler :: Linker :: The debugger sets it.
The live prompt of MicroPython is called the :: REPL :: HAL :: ELF :: SWD :: Read, evaluate, print, loop.
""")
@c.t(5)
def armt(r):
    a, b, k = r.randrange(3, 60), r.randrange(3, 60), r.choice([1, 2, 3]); o = r.choice(["ADD", "SUB", "RSB", "MLA"]); x = b << k
    if o == "SUB" and a * 8 < x: a += 60
    if o == "SUB": a *= 8
    if o == "RSB" and x < a: a, b = b % 5 + 1, a; x = b << k
    if o == "MLA": m = r.randrange(2, 9); v = a * b + m; return I("R1 = ‹a›, R2 = ‹b› and R3 = ‹m›. What is in R0 after MLA R0, R1, R2, R3?", v, [a * (b + m), a + b * m, a * b], "", "Multiply, then add: ‹a› × ‹b› + ‹m› = ‹ANS›.")
    v = {"ADD": a + x, "SUB": a - x, "RSB": x - a}[o]; return I("R1 = ‹a› and R2 = ‹b›. What is in R0 after ‹o› R0, R1, R2, LSL #‹k›?", v, [abs(a - b) if o != "ADD" else a + b, (a << k) + b if o == "ADD" else a + x, x], "", "R2 is shifted first: ‹b› × ‹2**k› = ‹x›. ‹{'ADD':f'{a} + {x}','SUB':f'{a} − {x}','RSB':f'RSB subtracts the other way round: {x} − {a}'}[o]› = ‹ANS›.")
@c.t(5)
def armb(r):
    a, m, o = r.randrange(0x100, 0x1000), r.choice([0x0F, 0xF0, 0xFF, 0x33, 0x0F0]), r.choice(["AND", "ORR", "EOR", "BIC"]); f = {"AND": a & m, "ORR": a | m, "EOR": a ^ m, "BIC": a & ~m}; return H("R1 = ‹hx(a,3)›. What is in R0 after ‹o› R0, R1, #0x‹f'{m:X}'›?", f[o], [f[x] for x in f if x != o], 3, "‹{'AND':'AND keeps only the bits of the mask','ORR':'ORR sets the bits of the mask','EOR':'EOR flips the bits of the mask','BIC':'BIC clears the bits of the mask'}[o]›: ‹ANS›.")
@c.t(5)
def idx(r):
    b, d, i, k = 0x20000000 + r.randrange(0, 0x1000, 4), r.choice([4, 8, 12, 16, 20]), r.randrange(2, 40), r.randrange(3)
    if k == 0: return H("R1 = ‹hx(b,8)›. Which address does LDR R0, [R1, #‹d›] read?", b + d, [b, b + 4 * d, b - d], 8, "R1 + ‹d› = ‹ANS›. (‹d› = ‹hx(d,2)›)")
    if k == 1: return H("R1 = ‹hx(b,8)›. What is in R1 after LDR R0, [R1], #‹d›?", b + d, [b, b + 4, b + 4 * d], 8, "Post-index: the load uses the old R1, and then R1 grows by ‹d›: ‹ANS›.")
    return H("R1 = ‹hx(b,8)› and R2 = ‹i›. Which address does LDR R0, [R1, R2, LSL #2] read?", b + 4 * i, [b + i, b + 2 * i, b + 8 * i], 8, "R2 × 4 = ‹4*i› = ‹hx(4*i,2)›. R1 + ‹hx(4*i,2)› = ‹ANS›.")
@c.t(5)
def memu(r):
    t, d, b, s = r.choice([12, 24, 36.5, 58, 120]), r.choice([.4, 1.2, 2, 3.5]), r.choice([2, 6, 10, 18]), r.choice([1, 2, 4]); k = r.random() < .5; return N(r"The build report shows .text = \(‹t›\) KB, .data = \(‹d›\) KB and .bss = ‹b› KB" + "‹'' if k else f'. The stack and the heap need {s} KB'›" + r". How much ‹'flash' if k else 'RAM'› is used?", t + d if k else d + b + s, [t, t + d + b, d + b, t + b] if k else [b + s, t + d, t + d + b + s, d + b], "KB", r"\(‹t if k else d›+‹d if k else b›‹'' if k else '+'+str(s)›=\)‹ANS›. " + ("The starting values of .data are kept in flash." if k else ".text stays in flash."))
@c.t(5)
def armloop(r):
    n, a, s = r.randrange(4, 15), r.randrange(0, 20), r.randrange(2, 12); v = a + n * s; return I("MOV R0, #‹a›; MOV R2, #‹n›; loop: ADD R0, R0, #‹s›; SUBS R2, R2, #1; BNE loop. What is in R0 at the end?", v, [a + (n - 1) * s, a + (n + 1) * s, a + s], "", "The loop runs ‹n› times: ‹a› + ‹n› × ‹s› = ‹ANS›.")
@c.t(5)
def cndq(r):
    a, b = r.sample([5, 0x7F, 0x80000000, 0xFFFFFFFF, 0xFFFFFFF0, 100], 2); sg = lambda x: x - 2 ** 32 if x >= 2 ** 31 else x; j, t, u = r.choice([("BHI", a > b, 1), ("BLS", a <= b, 1), ("BGT", sg(a) > sg(b), 0), ("BLT", sg(a) < sg(b), 0)]); return Mc("R0 = ‹hx(a,8)› and R1 = ‹hx(b,8)›. After CMP R0, R1, is the branch ‹j› taken?", ["Yes" if t else "No", "No" if t else "Yes", "Only if R0 = R1", "It depends on LR"], "‹j› is for ‹'unsigned' if u else 'signed'› numbers: ‹f'{a if u else sg(a):,}'› and ‹f'{b if u else sg(b):,}'›.")
c.cases(5, "Which tool is meant: {}?", {"Compiler": "it turns C into object code before the program runs", "Linker": "it places the code at 0800 0000H and joins the libraries", "Interpreter": "it reads Python on the chip and does it line by line", "Debugger": "it stops at a breakpoint and shows the registers", "Assembler": "it turns MOV R0, #5 into machine code"}, "It is the {k}.")
c.cases(5, "Which platform is this: {}?", {"STM32CubeIDE": "you click the clock tree, and HAL code is made for you", "Mbed": "DigitalOut led(LED1); in C++, for many boards", "MicroPython": "you type led.toggle() in the REPL and see it at once", "Bare assembly": "you write LDR and STR yourself"}, "It is {k}.")
@c.t(5)
def mpspd(r):
    a, k = r.choice([.2, .5, 1, 2, 4]), r.choice([20, 30, 50, 80]); n = r.choice([100, 500, 1000]); return N(r"A loop pass takes \(‹a›\ \mathrm{\mu s}\) in C, and MicroPython is ‹k› times slower. How long do ‹n› passes take in MicroPython?", a * k * n / 1e3, [a * n / 1e3, a / k * n, a * k * n, a * k * n / 2e3], "ms", r"\(‹a›(‹k›)(‹n›)\ \mathrm{\mu s}=\)‹ANS›.")

# ---------------------------------------------------------------- M6
c.module(6, "Digital input and output, interrupts and power management", "GPIO, NVIC, power", "Weeks 8 and 9. ST RM0090; syllabus reading: Brown, Discovering the STM32 Microcontroller", r"""
Configure pins with MODER, OTYPER, PUPDR and BSRR
Connect LEDs, keys, transistors and displays
Set interrupt priorities, and explain what the NVIC does
Choose a low-power mode and estimate the battery life
""", r"""
Mode bits of pin n :: \mathrm{MODER}\ |\!=\ (\text{mode}\ll2n)
Set and reset with BSRR :: \text{set: }1\ll n,\qquad\text{reset: }1\ll(n+16)
LED series resistor :: R=\frac{V_{DD}-V_F}{I_F}
Pull-up current :: I=\frac{V_{DD}}{R_{pu}}
Base resistor of a switch :: R_B=\frac{(V_{pin}-V_{BE})\,\beta}{k\,I_C}
Vector table entry :: A=4\times(IRQ+16)
Interrupt latency :: t=\frac{12}{f}\ \text{at least}
Average current with sleep :: I_{avg}=\frac{I_{on}t_{on}+I_{sleep}t_{sleep}}{t_{on}+t_{sleep}}
Battery life :: t=\frac{\text{capacity}\times\text{usable part}}{I_{avg}}
Dynamic power of CMOS :: P=C\,V^{2}f
""", r"""
This is the first hands-on part: make a pin go high, read a key, react at once, and use little power.

# 6.1 GPIO registers
Each port has 16 pins and these registers:
| Register | Bits for each pin | Meaning
| MODER | 2 | 00 input, 01 output, 10 alternate function, 11 analog
| OTYPER | 1 | 0 push-pull, 1 open-drain
| OSPEEDR | 2 | speed of the edges
| PUPDR | 2 | 00 none, 01 pull-up, 10 pull-down
| IDR | 1 | reads the pin
| ODR | 1 | output level
| **BSRR** | 1 + 1 | low half sets, high half resets
| AFRL, AFRH | 4 | which peripheral uses the pin (AF0 to AF15)
@Mode bits of pin n
ex: PA5 as an output
Pin 5 uses bits 11 and 10 of MODER.
$ 01_2\ll2(5)&=400_{16}
ans: GPIOA->MODER &= ~(3 << 10); then GPIOA->MODER |= (1 << 10);
**BSRR** changes pins in **one write**, so an interrupt cannot disturb it.
@Set and reset with BSRR
**Push-pull** drives high and low. **Open-drain** only pulls low; it needs a pull-up, and is used for I²C and shared lines.

# 6.2 Outputs
@LED series resistor
A pin gives up to 25 mA, but keep it near 8 mA, and watch the total of the chip (about 150 mA). For more, use a transistor.
@Base resistor of a switch
where: k = overdrive factor, 2 to 10 ; I_C = load current
A coil needs a **flyback diode**.

# 6.3 Inputs
A key to ground with a pull-up reads **0 when pressed**. The pull-up inside is about 40 kΩ.
@Pull-up current
Contacts **bounce** for 5 to 20 ms: read again after a delay, or count several equal samples. A **matrix keypad** with 4 rows and 4 columns needs 8 pins for 16 keys.

# 6.4 Interrupts and the NVIC
**Polling** wastes time and may miss a short event. With an **interrupt**, the hardware calls a function.
!nvic | From a key to the interrupt handler in an STM32. | 600
**EXTI** lines 0 to 15 watch the pins (line n for pin n of one chosen port) for a rising or falling edge. The **NVIC** (nested vectored interrupt controller) then decides:
- each interrupt can be turned on and off, and has a **priority**; a **lower number is more urgent**
- the STM32F4 has 4 priority bits, so 16 levels, split into preemption and sub-priority
- a more urgent interrupt can stop a running handler (**nesting**)
- **tail-chaining**: from one handler to the next without restoring in between
@Vector table entry
At entry the core itself pushes 8 registers (R0 to R3, R12, LR, PC, xPSR), which is 32 bytes.
@Interrupt latency
ex: an EXTI interrupt
EXTI0 is IRQ number 6.
$ 4\times(6+16)&=88=58_{16}
ans: its vector is at offset 58H
**Rules for a handler:** keep it short; **clear the pending flag** (EXTI->PR = 1 << n), or it runs again and again; share data through **volatile** variables; no long delays.
With HAL: write HAL_GPIO_EXTI_Callback(uint16_t pin).

# 6.5 Power management
@Dynamic power of CMOS
where: C = capacitance that switches
So lower the voltage and the clock, turn off clocks of unused peripherals, and **sleep**.
| Mode | What stops | Typical current | Wakes by
| Run | nothing | tens of mA | not needed
| **Sleep** | the CPU | some mA | any interrupt
| **Stop** | all fast clocks; RAM is kept | tens to hundreds of μA | EXTI, RTC
| **Standby** | nearly all; RAM is lost | 2 to 4 μA | reset, RTC, WKUP pin
The instruction **WFI** (wait for interrupt) starts the sleep.
@Average current with sleep
@Battery life
ex: a sensor node
It is awake 1 s with 20 mA and sleeps 59 s with 10 μA. The battery has 2000 mAh, of which 80% is usable.
$ I_{avg}&=\frac{20(1)+0.01(59)}{60}=0.3432\ \mathrm{mA}
$ t&=\frac{2000(0.8)}{0.3432}=4662\ \mathrm h
ans: about 194 days

tip: Key ideas
- Two MODER bits for each pin.
- BSRR: safe, one write.
- Lower priority number: more urgent.
- Clear the flag in the handler.

trap:
- Forgetting the clock of the port.
- Leaving SWD pins PA13 and PA14 as normal outputs. The debugger is then locked out.
- A long delay inside a handler.
- Mixing μA and mA in the average.
""", r"""
How many bits of MODER belong to one pin? :: 2 :: 1 :: 4 :: 8 :: Four modes.
MODER bits 01 make a pin :: an output :: an input :: analog :: an alternate function :: 00 input, 10 alternate function, 11 analog.
Which register sets and resets pins in one write? :: BSRR :: MODER :: IDR :: PUPDR :: The low half sets, the high half resets.
Which register is read to know the level of a pin? :: IDR :: ODR :: OTYPER :: AFRL :: Input data register.
Which output type can only pull the line low? :: Open-drain :: Push-pull :: Analog :: Pull-down input :: It needs a pull-up resistor.
What does NVIC mean? :: Nested vectored interrupt controller :: New voltage input circuit :: Non-volatile internal clock :: Numbered vector instruction code :: It belongs to the Cortex-M core.
In a Cortex-M, which priority is more urgent? :: The lower number :: The higher number :: The even number :: All are equal :: Priority 0 is the highest that can be set.
What must an EXTI handler do so that it does not run again at once? :: Clear the pending flag :: Turn off the CPU :: Reset the chip :: Read ODR :: EXTI->PR.
How many registers does the Cortex-M4 push by itself at an interrupt (without FPU)? :: 8 :: 1 :: 3 :: 16 :: R0 to R3, R12, LR, PC and xPSR.
A more urgent interrupt stops a running handler. This is :: preemption (nesting) :: polling :: tail-chaining :: debouncing :: The first handler goes on later.
Going from one handler to the next without restoring the registers is :: tail-chaining :: bit-banding :: cycle stealing :: pipelining :: It saves time.
Which low-power mode loses the contents of the RAM? :: Standby :: Sleep :: Stop :: Run :: The program then starts as after a reset.
Which instruction puts the core to sleep until an interrupt? :: WFI :: NOP :: BX LR :: BKPT :: Wait for interrupt.
In Sleep mode, what stops? :: Only the CPU :: All clocks :: The RAM :: The supply :: The peripherals go on.
A key between a pin and ground, with a pull-up, reads when pressed :: 0 :: 1 :: analog :: nothing :: The pin is connected to ground.
Lowering the supply voltage from 3.3 V to half cuts the dynamic power to :: one quarter :: one half :: one third :: the same :: P goes with V².
Which pins must be left alone for the debugger? :: PA13 and PA14 :: PA0 and PA1 :: PB6 and PB7 :: PC13 only :: SWDIO and SWCLK.
""")
@c.t(6)
def moder(r):
    n = r.randrange(16); m, t = r.choice([(1, "an output"), (2, "an alternate function"), (3, "analog")]); return H("Which value must be ORed into MODER (after clearing the bits) to make pin ‹n› ‹t›?", m << 2 * n, [m << n, 1 << 2 * n if m != 1 else 2 << 2 * n, m << (2 * n + 2) % 32], 8, r"The mode is ‹bn(m,2)›, and it is moved \(2\times‹n›=‹2*n›\) places: ‹ANS›.")
@c.t(6)
def bsrr(r):
    n, k = r.randrange(16), r.random() < .5; return H("Which value written to BSRR makes pin ‹n› ‹'high' if k else 'low'›?", 1 << (n if k else n + 16), [1 << (n + 16 if k else n), 1 << 2 * n if n not in (0,) else 2, n], 8, "To ‹'set' if k else 'reset'› a pin, use bit ‹n if k else n+16›: ‹ANS›.")
@c.t(6)
def bs2(r):
    a, b = r.sample(range(16), 2); return H("One write to BSRR must set pin ‹a› and reset pin ‹b›. Which value is written?", 1 << a | 1 << (b + 16), [1 << b | 1 << (a + 16), 1 << a | 1 << b, 1 << a], 8, "Bit ‹a› sets, and bit ‹b›+16 = ‹b+16› resets: ‹ANS›.")
@c.t(6)
def vecm(r):
    n = r.choice([6, 7, 8, 9, 10, 18, 23, 28, 29, 30, 37, 38, 40, 54]); return H("Find the offset in the vector table of interrupt number (IRQ) ‹n› of an STM32.", 4 * (n + 16), [4 * n, n + 16, 8 * n + 16], 3, "The first 16 entries are for the core. 4 × (‹n› + 16) = ‹4*(n+16)› = ‹ANS›.")
@c.t(6)
def npri(r):
    L = r.sample(["EXTI0", "USART2", "TIM3", "ADC", "SPI1", "CAN1 RX"], 3); P_ = r.sample(range(0, 16), 3); a = L[P_.index(min(P_))]; return Mc("‹L[0]› has priority ‹P_[0]›, ‹L[1]› has ‹P_[1]› and ‹L[2]› has ‹P_[2]›. All three are pending. Which handler runs first?", [a, *[x for x in L if x != a], "The one that was turned on last"], "The lowest number is the most urgent: ‹min(P_)›.")
@c.t(6)
def lat(r):
    f = r.choice([16, 48, 84, 100, 168]); k = r.choice([0, 2, 5]); n = 12 + k; return N(r"A Cortex-M4 at ‹f› MHz needs 12 clocks to enter a handler" + "‹f', and the flash adds {k} wait states' if k else ''›" + ". Find the shortest latency.", n / f * 1e3, [n / f * 1e2, f / n * 1e2, n * f / 1e1, 2 * n / f * 1e3], "ns", r"\(\frac{‹n›}{‹f›\times10^6}=\)‹ANS›.")
@c.t(6)
def ledr(r):
    V, vf, i = r.choice([(5, 2, 10), (5, 1.8, 8), (3.3, 2, 5), (5, 3.2, 10), (3.3, 1.8, 6), (5, 2.1, 15), (12, 2, 20)]); return N(r"An output pin at \(‹V›\) V drives an LED with \(V_F=‹vf›\) V. Find the series resistor for ‹i› mA.", (V - vf) / i * 1e3, [V / i * 1e3, vf / i * 1e3, (V + vf) / i * 1e3, (V - vf) / i * 500], r"\Omega", r"\(R=\frac{‹V›-‹vf›}{‹i›\times10^{-3}}=\)‹ANS›.")
@c.t(6)
def pullc(r):
    V, R = r.choice([3.3, 5]), r.choice([4.7, 10, 20, 35, 47, 50]); return N(r"A key connects an input to ground. The pull-up is \(‹R›\ \mathrm{k\Omega}\) and \(V_{CC}=‹V›\) V. Find the current while the key is pressed.", V / R * 1e3, [V * R, R / V * 100, V / R * 100, V / R * 2e3], r"\mu A", r"\(\frac{‹V›}{‹R›\times10^3}=\)‹ANS›.")
@c.t(6)
def iavg(r):
    a, s, on, T = r.choice([8, 15, 20, 50, 80, 120]), r.choice([1, 5, 10, 20, 50, 100]), r.choice([.1, .5, 1, 2, 5]), r.choice([10, 30, 60, 300]); v = (a * 1e3 * on + s * (T - on)) / T; return N(r"In every ‹T› s, a sensor node is awake for \(‹on›\) s with ‹a› mA and sleeps the rest with \(‹s›\ \mathrm{\mu A}\). Find the average current.", v, [(a * 1e3 + s) / 2, a * 1e3 * on / T * 2, (a * on + s * (T - on)) / T, s], r"\mu A", r"\(\frac{‹a*1000›(‹on›)+‹s›(‹T-on›)}{‹T›}=\)‹ANS›.")
@c.t(6)
def blife(r):
    C_, u, i = r.choice([220, 1000, 2000, 2500, 3400]), r.choice([.7, .8, .85, .9]), r.choice([.05, .1, .2, .5, 1, 2, 5]); return N(r"A ‹C_› mAh battery is usable to \(‹u*100›\%\). The average current is \(‹i›\) mA. Find the battery life.", C_ * u / i / 24, [C_ / i / 24, C_ * u / i, C_ * u * i / 24, C_ * u / i / 48], "days", r"\(\frac{‹C_›(‹u›)}{‹i›}=‹C_*u/i›\ \mathrm{h}\). Divided by 24, this is ‹ANS›.")
@c.t(6)
def cmosp(r):
    v1, v2 = r.choice([(5, 3.3), (3.3, 1.8), (5, 2.7), (3.3, 2.5)]); k = r.choice([1, 2, 4]); return N(r"The supply of a CMOS chip goes from ‹v1› V to \(‹v2›\) V" + "‹'' if k==1 else f' and its clock is divided by {k}'›" + r". The dynamic power becomes what part of the old one?", (v2 / v1) ** 2 / k * 100, [v2 / v1 / k * 100, (v2 / v1) ** 2 * 100 if k > 1 else v2 / v1 * 50, (v1 / v2) ** 2 * 10, 100 - (v2 / v1) ** 2 / k * 100], r"\%", r"\(\left(\frac{‹v2›}{‹v1›}\right)^2\times\frac{1}{‹k›}\times100=\)‹ANS›.")
@c.t(6)
def rbq(r):
    V, I_, b, k = r.choice([3.3, 5]), r.choice([50, 100, 200, 300]), r.choice([100, 150, 200]), r.choice([2, 3, 5]); ib = k * I_ / b; return N(r"A \(‹V›\) V pin switches a ‹I_› mA relay with a transistor of \(\beta=‹b›\) and \(V_{BE}=0.7\) V. Find the base resistor for an overdrive factor of ‹k›.", (V - .7) / ib * 1e3, [(V - .7) / (I_ / b) * 1e3, V / ib * 1e3, (V - .7) / I_ * 1e3, (V - .7) / ib * 500], r"\Omega", r"\(I_B=‹k›\left(\frac{‹I_›}{‹b›}\right)=‹ib›\) mA. \(R_B=\frac{‹V›-0.7}{‹ib›\times10^{-3}}=\)‹ANS›.")
@c.t(6)
def seg7(r):
    S7 = {0: 0x3F, 1: 0x06, 2: 0x5B, 3: 0x4F, 4: 0x66, 5: 0x6D, 6: 0x7D, 7: 0x07, 8: 0x7F, 9: 0x6F}; d, k = r.randrange(10), r.random() < .6; v = S7[d] if k else ~S7[d] & 0x7F; ot = [S7[x] if k else ~S7[x] & 0x7F for x in range(10) if x != d]; r.shuffle(ot); on = ', '.join('abcdefg'[i] for i in range(7) if S7[d] >> i & 1)
    return H("Bits 0 to 6 of a port drive segments a to g of a common-‹'cathode' if k else 'anode'› display (bit 7 = 0). Which byte shows the digit ‹d›?", v, [~v & 0x7F, *ot[:2]], 2, "Segments on: ‹on›. ‹'A 1 lights a segment' if k else 'A 0 lights a segment'›: ‹bn(v)› = ‹ANS›.")
c.cases(6, "Which power mode fits: {}?", {"Sleep": "the CPU waits for the next byte, and the UART must go on", "Stop": "wake up from a key in microseconds, with the RAM kept", "Standby": "the lowest current for months; the RAM may be lost", "Run": "the CPU is calculating at full speed"}, "The best fit is {k}.")
c.cases(6, "Which GPIO setting fits: {}?", {"Output, push-pull": "driving an LED", "Output, open-drain": "a line that several chips can pull low", "Input with pull-up": "a key that connects the pin to ground", "Alternate function": "a pin that is the TX of a USART", "Analog": "a pin that goes to the ADC"}, "Use: {k}.")
