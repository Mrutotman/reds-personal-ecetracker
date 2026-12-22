// Formula sheet for Digital Electronics 1 (ECEN 205): module number → [name, LaTeX].
(window.FORMULAS = window.FORMULAS || {})["de1"] = {
  1: [
    ["Positional value", String.raw`N = \sum_i d_i\,r^{\,i}`],
    ["Range of n bits", String.raw`\text{unsigned: } 0\ \text{to}\ 2^n - 1,\qquad \text{2's complement: } -2^{n-1}\ \text{to}\ 2^{n-1}-1`],
    ["1's and 2's complement", String.raw`\overline{N} = (2^n - 1) - N,\qquad N_{2's} = 2^n - N = \overline N + 1`],
    ["Hex and octal grouping", String.raw`1\ \text{hex digit} = 4\ \text{bits},\qquad 1\ \text{octal digit} = 3\ \text{bits}`],
    ["Gray code", String.raw`g_i = b_i\oplus b_{i+1},\qquad b_i = g_i\oplus b_{i+1}`],
    ["Hamming parity bits", String.raw`2^p \ge m + p + 1`]
  ],
  2: [
    ["Basic gates", String.raw`\text{AND: } AB,\quad \text{OR: } A+B,\quad \text{NOT: } \overline A`],
    ["Universal gates", String.raw`\text{NAND: } \overline{AB},\qquad \text{NOR: } \overline{A+B}`],
    ["XOR and XNOR", String.raw`A\oplus B = A\overline B + \overline AB,\qquad A\odot B = AB + \overline A\,\overline B`],
    ["Noise margins", String.raw`NM_H = V_{OH(min)} - V_{IH(min)},\qquad NM_L = V_{IL(max)} - V_{OL(max)}`],
    ["Fan-out", String.raw`\text{fan-out} = \min\!\left(\frac{I_{OH}}{I_{IH}},\ \frac{I_{OL}}{I_{IL}}\right)`],
    ["Speed–power product", String.raw`\text{SPP} = t_{pd}\times P_D`],
    ["Average power", String.raw`P_D = V_{CC}\,\frac{I_{CCH} + I_{CCL}}{2}`]
  ],
  3: [
    ["Identity and null", String.raw`A + 0 = A,\quad A\cdot1 = A,\quad A + 1 = 1,\quad A\cdot0 = 0`],
    ["Idempotent and complement", String.raw`A + A = A,\quad AA = A,\quad A + \overline A = 1,\quad A\overline A = 0`],
    ["Absorption", String.raw`A + AB = A,\qquad A + \overline AB = A + B`],
    ["Distributive", String.raw`A(B+C) = AB + AC,\qquad A + BC = (A+B)(A+C)`],
    ["DeMorgan's theorems", String.raw`\overline{AB} = \overline A + \overline B,\qquad \overline{A + B} = \overline A\,\overline B`],
    ["Consensus", String.raw`AB + \overline AC + BC = AB + \overline AC`]
  ],
  4: [
    ["Minterms and maxterms", String.raw`F = \sum m(\dots) = \prod M(\text{the other indices})`],
    ["K-map grouping", String.raw`\text{groups of } 2^k \text{ cells eliminate } k \text{ variables}`],
    ["Cells in an n-variable map", String.raw`2^n`],
    ["POS from 0s", String.raw`\overline F = \text{SOP of the 0 cells} \;\Rightarrow\; F = \overline{\overline F}\ \text{(DeMorgan)}`]
  ],
  5: [
    ["NAND-only implementation", String.raw`\text{SOP} \to \text{two-level NAND–NAND}`],
    ["NOR-only implementation", String.raw`\text{POS} \to \text{two-level NOR–NOR}`],
    ["NOT from NAND / NOR", String.raw`\overline A = \overline{AA} = \overline{A + A}`],
    ["Gate count (two-level SOP)", String.raw`\text{gates} = \text{product terms} + 1`]
  ],
  6: [
    ["Half adder", String.raw`S = A\oplus B,\qquad C = AB`],
    ["Full adder", String.raw`S = A\oplus B\oplus C_{in},\qquad C_{out} = AB + C_{in}(A\oplus B)`],
    ["Half subtractor", String.raw`D = A\oplus B,\qquad B_{out} = \overline AB`],
    ["Carry look-ahead", String.raw`G_i = A_iB_i,\quad P_i = A_i\oplus B_i,\quad C_{i+1} = G_i + P_iC_i`],
    ["Ripple-carry delay", String.raw`t_{total}\approx n\,t_{carry}`],
    ["Overflow (2's complement)", String.raw`V = C_{n}\oplus C_{n-1}`],
    ["1-bit comparator", String.raw`(A = B) = \overline{A\oplus B},\quad (A>B) = A\overline B,\quad (A<B) = \overline AB`]
  ],
  7: [
    ["n-to-2ⁿ decoder", String.raw`\text{outputs} = 2^n,\ \text{each a minterm}`],
    ["Encoder", String.raw`2^n\ \text{inputs} \to n\ \text{outputs}`],
    ["Multiplexer select lines", String.raw`2^n\ \text{data inputs need } n\ \text{select lines}`],
    ["4-to-1 MUX", String.raw`Y = \overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3`],
    ["Function with a MUX", String.raw`n\text{-variable function} \to 2^{n-1}\text{-to-1 MUX}`]
  ],
  8: [
    ["SR latch (NOR)", String.raw`Q_{next} = S + \overline RQ,\qquad SR = 0`],
    ["D flip-flop", String.raw`Q_{next} = D`],
    ["JK flip-flop", String.raw`Q_{next} = J\overline Q + \overline KQ`],
    ["T flip-flop", String.raw`Q_{next} = T\oplus Q`],
    ["Maximum clock frequency", String.raw`f_{max} = \frac{1}{t_{pd} + t_{su}}`],
    ["Duty cycle", String.raw`D = \frac{t_H}{T}\times100\%`],
    ["555 astable", String.raw`f = \frac{1.44}{(R_1 + 2R_2)C},\qquad D = \frac{R_1 + R_2}{R_1 + 2R_2}`]
  ],
  9: [
    ["Modulus and flip-flops", String.raw`\text{MOD-}N\ \text{needs } n = \lceil\log_2N\rceil\ \text{flip-flops}`],
    ["Ripple counter output", String.raw`f_{out} = \frac{f_{clk}}{N}`],
    ["Ripple counter maximum clock", String.raw`f_{max} = \frac{1}{n\,t_{pd}}`],
    ["Synchronous counter maximum clock", String.raw`f_{max} = \frac{1}{t_{pd,FF} + t_{pd,gates} + t_{su}}`],
    ["Cascaded counters", String.raw`N_{total} = N_1N_2\cdots`]
  ],
  10: [
    ["Shift-register delay", String.raw`t_d = \frac{n}{f_{clk}}`],
    ["Ring counter", String.raw`\text{MOD-}n\ \text{with } n\ \text{flip-flops}`],
    ["Johnson counter", String.raw`\text{MOD-}2n\ \text{with } n\ \text{flip-flops}`],
    ["Mealy vs Moore outputs", String.raw`\text{Mealy: } Z = f(\text{state},\text{input}),\qquad \text{Moore: } Z = f(\text{state})`],
    ["State assignment", String.raw`n\ \text{flip-flops for up to } 2^n\ \text{states}`]
  ]
};
