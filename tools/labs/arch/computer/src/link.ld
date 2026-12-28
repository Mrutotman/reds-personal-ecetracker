OUTPUT_ARCH("riscv") ENTRY(_start)
SECTIONS { . = 0; .text : { *(.text.init) *(.text*) } .rodata : { *(.rodata*) *(.srodata*) } .data : { *(.data*) *(.sdata*) } . = ALIGN(4); __bss_start = .; .bss : { *(.bss*) *(.sbss*) *(COMMON) } . = ALIGN(4); _end = .; }
