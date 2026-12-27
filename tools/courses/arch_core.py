from kit import *
import struct
from aic_core import eng, E_
c = Course("arch", "ECEN 362", "Computer Systems Architecture",
           "Open references: RISC-V instruction set manual; open course notes on computer organization; Ripes and Venus simulators",
           "A hands-on course with real tools: write RISC-V assembly in Ripes and RARS, watch pipelines and caches, and design an ALU, a page table walker and your own processor in Verilog. Eight labs and one final project.", 362, "CP")
ENV.update(eng=eng)
def cd(t): return f"<code>{t}</code>"
R7 = ["zero", "ra", "sp", "gp", "tp", "t0", "t1", "t2", "s0", "s1", "a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s11", "t3", "t4", "t5", "t6"]
def enc(op, rd=0, a=0, b=0, imm=0):
    """RV32I encoding for the instructions that the questions use."""
    r_ = {"add": (0, 0), "sub": (0, 32), "sll": (1, 0), "slt": (2, 0), "xor": (4, 0), "srl": (5, 0), "sra": (5, 32), "or": (6, 0), "and": (7, 0), "mul": (0, 1)}; i_ = {"addi": 0, "slti": 2, "xori": 4, "ori": 6, "andi": 7}; s = lambda x, h, l: (x >> l) & ((1 << (h - l + 1)) - 1)
    if op in r_: f, g = r_[op]; return g << 25 | b << 20 | a << 15 | f << 12 | rd << 7 | 0x33
    if op in i_: return (imm & 0xfff) << 20 | a << 15 | i_[op] << 12 | rd << 7 | 0x13
    if op == "lw": return (imm & 0xfff) << 20 | a << 15 | 2 << 12 | rd << 7 | 3
    if op == "sw": return s(imm, 11, 5) << 25 | b << 20 | a << 15 | 2 << 12 | s(imm, 4, 0) << 7 | 0x23
    if op in ("beq", "bne", "blt", "bge"): f = dict(beq=0, bne=1, blt=4, bge=5)[op]; return s(imm, 12, 12) << 31 | s(imm, 10, 5) << 25 | b << 20 | a << 15 | f << 12 | s(imm, 4, 1) << 8 | s(imm, 11, 11) << 7 | 0x63
    if op == "jal": return s(imm, 20, 20) << 31 | s(imm, 10, 1) << 21 | s(imm, 11, 11) << 20 | s(imm, 19, 12) << 12 | rd << 7 | 0x6f
    if op == "lui": return (imm & 0xfffff) << 12 | rd << 7 | 0x37
def pool(right, W, f=str):
    o = [f(right)]
    for w in W:
        if f(w) not in o: o.append(f(w))
    assert len(o) >= 4; return o[:4]
