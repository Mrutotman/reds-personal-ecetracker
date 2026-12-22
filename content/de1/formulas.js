// Formula sheet for Digital Electronics 1 (ECEN 205): module number → [name, LaTeX].
(window.FORMULAS = window.FORMULAS || {})["de1"] = {
  1: [
    ["Positional value", String.raw`N = d_{n-1}r^{n-1} + \cdots + d_1r^1 + d_0r^0 + d_{-1}r^{-1} + \cdots`],
    ["Hex and octal grouping", String.raw`1\ \text{hex digit} = 4\ \text{bits},\qquad 1\ \text{octal digit} = 3\ \text{bits}`],
    ["Range of n bits", String.raw`\text{unsigned: } 0 \ldots 2^n - 1,\qquad \text{2's complement: } -2^{n-1} \ldots 2^{n-1} - 1`],
    ["2's complement", String.raw`-N = \overline{N} + 1,\qquad \text{MSB weight} = -2^{n-1}`],
    ["Gray ↔ binary", String.raw`g_i = b_{i+1}\oplus b_i,\qquad b_i = b_{i+1}\oplus g_i`],
    ["Hamming parity bits", String.raw`2^p \ge m + p + 1`]
  ],
  2: [
    ["Gate outputs", String.raw`\text{AND: } AB,\quad \text{OR: } A+B,\quad \text{NAND: } \overline{AB},\quad \text{NOR: } \overline{A+B}`],
    ["XOR and XNOR", String.raw`A\oplus B = A\overline B + \overline AB,\qquad \overline{A\oplus B} = AB + \overline A\,\overline B`],
    ["Noise margins", String.raw`NM_H = V_{OH} - V_{IH},\qquad NM_L = V_{IL} - V_{OL}`],
    ["Average delay", String.raw`t_p = \frac{t_{PHL} + t_{PLH}}{2}`],
    ["Power", String.raw`I_{CC(avg)} = \frac{I_{CCH} + I_{CCL}}{2},\quad P_D = V_{CC}I_{CC(avg)},\quad \text{CMOS } P_D \approx C_{pd}V_{DD}^2f`],
    ["Speed–power product", String.raw`SPP = t_p\times P_D\ \ (\mathrm{pJ})`],
    ["Fan-out", String.raw`\min\!\left(\frac{I_{OL}}{I_{IL}},\ \frac{I_{OH}}{I_{IH}}\right)\ \text{rounded down}`]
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
    ["Cells in an n-variable map", String.raw`2^n\ \text{cells; edges wrap around}`],
    ["K-map grouping", String.raw`\text{group of } 2^k \text{ cells} \to \text{term with } n - k \text{ literals}`],
    ["Minterm list", String.raw`F = \sum m(\dots)\ \text{— a 1 in each listed cell}`],
    ["POS grouping", String.raw`\text{group the 0s; complement the literals in each sum term}`],
    ["Essential prime implicant", String.raw`\text{a PI that covers a 1 no other PI covers}`]
  ],
  5: [
    ["NAND-only implementation", String.raw`\text{NAND–NAND} = \text{AND–OR (SOP)}`],
    ["NOR-only implementation", String.raw`\text{NOR–NOR} = \text{OR–AND (POS)}`],
    ["Gates from NANDs", String.raw`\text{NOT } 1,\quad \text{AND } 2,\quad \text{OR } 3,\quad \text{XOR } 4`],
    ["Bubble cancelling", String.raw`\overline{\overline{AB}\cdot\overline{CD}} = AB + CD`],
    ["Majority function", String.raw`Y = AB + BC + AC`]
  ],
  6: [
    ["Half adder", String.raw`S = A\oplus B,\qquad C = AB`],
    ["Full adder", String.raw`S = A\oplus B\oplus C_{in},\qquad C_{out} = AB + C_{in}(A\oplus B)`],
    ["Ripple-carry delay", String.raw`t \approx (n - 1)\,t_{carry} + t_{sum}`],
    ["Carry look-ahead", String.raw`G_i = A_iB_i,\quad P_i = A_i\oplus B_i,\quad C_{i+1} = G_i + P_iC_i`],
    ["Adder/subtractor (M = 1)", String.raw`A + \overline B + 1 = A - B`],
    ["Overflow (2's complement)", String.raw`V = C_4\oplus C_3`],
    ["BCD correction", String.raw`\text{add } 0110 \text{ if the sum} > 9 \text{ or a carry occurs}`],
    ["Comparator equality", String.raw`A = B \iff \overline{A_i\oplus B_i} = 1 \text{ for every bit}`]
  ],
  7: [
    ["Decoder", String.raw`n \text{ inputs} \to 2^n \text{ outputs, each a minterm}`],
    ["Priority encoder", String.raw`\text{the highest-numbered active input wins}`],
    ["4-to-1 MUX", String.raw`Y = \overline{S_1}\,\overline{S_0}I_0 + \overline{S_1}S_0I_1 + S_1\overline{S_0}I_2 + S_1S_0I_3`],
    ["Function with a 4:1 MUX", String.raw`\text{any 3-variable } F:\ A, B \text{ on selects; } 0,\ 1,\ C,\ \overline C \text{ on data inputs}`]
  ],
  8: [
    ["S-R latch (NOR)", String.raw`Q^+ = S + \overline RQ,\qquad S = R = 1 \text{ not allowed}`],
    ["D flip-flop", String.raw`Q^+ = D`],
    ["J-K flip-flop", String.raw`Q^+ = J\overline Q + \overline KQ`],
    ["T flip-flop", String.raw`Q^+ = T\oplus Q`],
    ["Maximum clock frequency", String.raw`f_{max} = \frac{1}{t_{pd(FF)} + t_{pd(comb)} + t_{su}}`],
    ["One-shot (74121)", String.raw`t_W \approx 0.7R_{EXT}C_{EXT}`],
    ["555 astable", String.raw`f = \frac{1.44}{(R_1 + 2R_2)C},\qquad D = \frac{R_1 + R_2}{R_1 + 2R_2}\times100\%`],
    ["555 monostable", String.raw`t_W = 1.1R_1C_1`]
  ],
  9: [
    ["Minimum flip-flops", String.raw`\text{smallest } n \text{ with } 2^n \ge N\ \ (N = \text{MOD})`],
    ["Ripple counter maximum clock", String.raw`f_{max} = \frac{1}{n\,t_{pd}}`],
    ["Synchronous counter maximum clock", String.raw`f_{max} = \frac{1}{t_{pd(FF)} + t_{pd(AND)} + t_{su}}\ \ \text{(independent of } n)`],
    ["Toggle stage", String.raw`\text{each T flip-flop divides the clock by } 2`],
    ["Down counter (falling-edge FFs)", String.raw`\text{clock each stage from } \overline Q \text{ of the previous one}`]
  ],
  10: [
    ["Shift-register delay", String.raw`t_d = \frac{n}{f_{CLK}}`],
    ["Shifting", String.raw`\text{left} = \times2,\qquad \text{right} = \div2\ \ \text{(unsigned)}`],
    ["Ring counter", String.raw`Q_3 \to D_0:\ \text{MOD-}n`],
    ["Johnson counter", String.raw`\overline{Q_3} \to D_0:\ \text{MOD-}2n`],
    ["Mealy vs Moore", String.raw`\text{Mealy: output on the arrows (state, input)},\qquad \text{Moore: output in the state}`],
    ["States to flip-flops", String.raw`\text{binary: } \lceil\log_2 k\rceil,\qquad \text{one-hot: } k`]
  ]
};
