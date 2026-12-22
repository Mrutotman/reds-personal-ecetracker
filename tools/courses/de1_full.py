r"""Digital Electronics 1 (ECEN 205) — full lesson text in the statement → equation → "where" style.
L: module → lesson HTML for reviewers/de1/data/lessons.json (KaTeX renders in the page, figures by data-fig name).
The formula sheet stays content/de1/formulas.js; every formula on it is explained here."""
import pathlib
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

HERE = pathlib.Path(__file__).parent
GATES = (HERE / "origfig" / "de1" / "gates.html").read_text(encoding="utf8")     # inline SVG gate symbols from the original lesson

def FIG(name, cap=""):
    return (f'<div class="fig"><img data-fig="{name}" alt="{name}"/>' + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")

def ROW(*figs):
    return '<div class="figrow">' + "".join(figs) + "</div>"

REF = lambda t: f'<p class="lead">Reference: {t}</p>'
L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
REF("Floyd, Digital Fundamentals, Ch. 2 · Mano &amp; Ciletti, Digital Design, Ch. 1"),
p(r"Digital circuits work with two voltage levels, so every number, letter and instruction inside them is a pattern of bits. This module covers how "
  r"those patterns represent numbers (unsigned and signed), how to convert between bases, how to add and subtract in binary, and the common codes."),
sec("1. Positional notation",
  p(r"In a positional number system every digit is multiplied by a power of the base (radix) \(r\), and the products are added. Digits left of the point "
    r"have positive powers; digits right of it have negative powers:"),
  eq(r"N = d_{n-1}r^{n-1} + \cdots + d_1r^1 + d_0r^0 + d_{-1}r^{-1} + \cdots"),
  where((r"d_i", r"the digit in position \(i\), from 0 to \(r - 1\)"), (r"r", "the base: 2 binary, 8 octal, 10 decimal, 16 hexadecimal")),
  p(r"Binary uses the bits 0 and 1, octal 0–7, hexadecimal 0–9 and A–F (A = 10 … F = 15). The leftmost bit is the most significant bit (MSB), the "
    r"rightmost the least significant (LSB). With \(n\) bits there are \(2^n\) patterns, so an unsigned number ranges from 0 to \(2^n - 1\)."),
  FIG("m1_weights", r"Bit weights: 10110101₂ = 128 + 32 + 16 + 4 + 1 = 181."),
  tbl(["Dec", "Binary", "Octal", "Hex", "BCD"], ["0", "0000", "0", "0", "0000"], ["1", "0001", "1", "1", "0001"], ["2", "0010", "2", "2", "0010"],
      ["3", "0011", "3", "3", "0011"], ["4", "0100", "4", "4", "0100"], ["5", "0101", "5", "5", "0101"], ["6", "0110", "6", "6", "0110"], ["7", "0111", "7", "7", "0111"],
      ["8", "1000", "10", "8", "1000"], ["9", "1001", "11", "9", "1001"], ["10", "1010", "12", "A", "0001 0000"], ["11", "1011", "13", "B", "0001 0001"],
      ["12", "1100", "14", "C", "0001 0010"], ["13", "1101", "15", "D", "0001 0011"], ["14", "1110", "16", "E", "0001 0100"], ["15", "1111", "17", "F", "0001 0101"])),
sec("2. Conversions",
  ul(r"<b>Binary → decimal:</b> add the weights of the 1 bits.",
     r"<b>Decimal → binary:</b> divide by 2 repeatedly and read the remainders bottom-up (or subtract the largest weights that fit). For a fraction, "
     r"multiply by 2 repeatedly and read the integer parts top-down.",
     r"<b>Decimal → any base \(r\):</b> the same, dividing or multiplying by \(r\)."),
  p(r"Because \(8 = 2^3\) and \(16 = 2^4\), octal and hex are shorthand for binary — group the bits outward from the binary point:"),
  eq(r"1\ \text{hex digit} = 4\ \text{bits},\qquad 1\ \text{octal digit} = 3\ \text{bits}")),
ex("decimal to binary, octal and hex", r"Convert 45.375.",
   [r"45 \div 2 &\to \text{remainders } 1, 0, 1, 1, 0, 1 \Rightarrow 101101", r"0.375\times2 &= 0.75\ (0),\quad 0.75\times2 = 1.5\ (1),\quad 0.5\times2 = 1.0\ (1) \Rightarrow .011",
    r"45.375 &= 101101.011_2 = 0010\,1101.0110_2 = \mathrm{2D.6}_{16} = 101\,101.011_2 = 55.3_8"], r"101101.011₂ = 2D.6₁₆ = 55.3₈."),
sec("3. Signed numbers",
  p(r"Three ways to show a sign. <b>Sign-magnitude</b> uses the MSB as the sign and the rest as the size. <b>1's complement</b> negates by inverting every bit. "
    r"<b>2's complement</b> — used by every computer — negates by inverting and adding 1:"),
  eq(r"-N = \overline{N} + 1,\qquad \text{MSB weight} = -2^{n-1}"),
  p(r"Reading a 2's complement number is just positional notation with a negative MSB weight. A shortcut for negating: copy the bits from the right up to and "
    r"including the first 1, then invert the rest."),
  FIG("m1_signed", r"2's complement weights: 11101100 = −128 + 64 + 32 + 8 + 4 = −20."),
  tbl(["Form", "−20 in 8 bits", "Range (8 bits)", "Zeros"], ["Sign-magnitude", "1001 0100", "−127 … +127", "two"], ["1's complement", "1110 1011", "−127 … +127", "two"],
      ["2's complement", "1110 1100", "−128 … +127", "one"]),
  p(r"The ranges for \(n\) bits are"),
  eq(r"\text{unsigned: } 0 \ldots 2^n - 1,\qquad \text{2's complement: } -2^{n-1} \ldots 2^{n-1} - 1"),
  p(r"The 2's complement range is asymmetric because zero takes one of the non-negative patterns.")),
sec("4. 2's complement arithmetic",
  p(r"Add the bit patterns normally and <b>discard</b> any carry out of the MSB. To subtract, add the 2's complement of the subtrahend. The result is wrong "
    r"(<b>overflow</b>) only when two numbers of the same sign give a result of the other sign; in hardware this is detected when the carry into the MSB "
    r"differs from the carry out of it: \(V = C_n\oplus C_{n-1}\). Adding numbers of opposite signs can never overflow.")),
ex("overflow", r"8-bit 2's complement: (+75) + (+82) and (+75) + (−82).",
   [r"01001011 + 01010010 &= 10011101 \Rightarrow \text{negative from two positives: overflow } (157 \gt 127)",
    r"01001011 + 10101110 &= 11111001 = -7\ \ \checkmark"], r"the first overflows; the second gives −7."),
sec("5. Codes",
  p(r"<b>Gray code</b>: consecutive values differ in exactly one bit, so a shaft encoder never reads a false value between positions. Each Gray bit is the XOR of "
    r"two neighbouring binary bits; going back, each binary bit is the XOR of the binary bit above it and the Gray bit:"),
  eq(r"g_i = b_{i+1}\oplus b_i,\qquad b_i = b_{i+1}\oplus g_i"),
  p(r"(The MSB is copied unchanged both ways.)"),
  FIG("m1_gray", "Binary and Gray code."),
  p(r"<b>BCD</b> (8421) codes each decimal digit in 4 bits; 1010–1111 are unused. <b>Excess-3</b> is BCD + 0011 and is self-complementing (its 9's complement "
    r"is its bit-inverse). <b>ASCII</b> is a 7-bit code for 128 characters: 'A' = 41h, 'a' = 61h, '0' = 30h."),
  FIG("m1_codes", "BCD and Excess-3."),
  p(r"<b>Parity</b>: one extra bit makes the number of 1s even (even parity) or odd. It detects any single-bit error but cannot locate it. A <b>Hamming code</b> "
    r"adds enough parity bits, at positions 1, 2, 4, 8 …, to point to the bad bit and correct it. With \(m\) data bits the number of parity bits \(p\) must satisfy"),
  eq(r"2^p \ge m + p + 1"),
  p(r"because the \(p\) check bits must name every one of the \(m + p\) bit positions plus 'no error'.")),
ex("Hamming parity bits", r"How many parity bits for 4 and for 8 data bits?",
   [r"m = 4:\ 2^3 = 8 &\ge 4 + 3 + 1 = 8 \Rightarrow p = 3\ \ \text{(the (7,4) code)}", r"m = 8:\ 2^4 = 16 &\ge 8 + 4 + 1 = 13 \Rightarrow p = 4"], r"3 and 4."),
tip("Key ideas", r"Hex = 4 bits, octal = 3 bits.", r"2's complement: invert and add 1; MSB weight \(-2^{n-1}\).", "Overflow only for same-sign operands.",
    r"Gray \(g_i = b_{i+1}\oplus b_i\).", r"Hamming \(2^p \ge m + p + 1\)."),
trap("BCD is not binary: 25 = 0010 0101 (BCD) but 11001₂.", "Gray → binary: XOR with the previous binary bit, not the previous Gray bit.",
     r"The 2's complement range is asymmetric: \(-2^{n-1}\) … \(2^{n-1} - 1\).", "A carry out of the MSB is not overflow."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
REF("Floyd Ch. 3 · Mano &amp; Ciletti §2.8, Ch. 10"),
sec("1. The seven gates",
  GATES,
  tbl(["A B", "AND", "OR", "NAND", "NOR", "XOR", "XNOR"], ["0 0", "0", "0", "1", "1", "0", "1"], ["0 1", "0", "1", "1", "0", "1", "0"],
      ["1 0", "0", "1", "1", "0", "1", "0"], ["1 1", "1", "1", "0", "0", "0", "1"]),
  p(r"An <b>AND</b> gate gives 1 only if all inputs are 1; an <b>OR</b> gives 0 only if all are 0. <b>NAND</b> and <b>NOR</b> are AND and OR followed by NOT:"),
  eq(r"\text{AND: } AB,\quad \text{OR: } A+B,\quad \text{NAND: } \overline{AB},\quad \text{NOR: } \overline{A+B}"),
  p(r"The <b>XOR</b> gives 1 when the inputs differ (an odd number of 1s — a parity or 'difference' detector); <b>XNOR</b> gives 1 when they are equal (a 1-bit comparator):"),
  eq(r"A\oplus B = A\overline B + \overline AB,\qquad \overline{A\oplus B} = AB + \overline A\,\overline B"),
  p(r"NAND and NOR are <b>universal</b>: any function can be built from either alone. An \(n\)-input gate has \(2^n\) truth-table rows. A bubble on a "
    r"symbol means inversion (active-LOW).")),
sec("2. Timing diagrams and enable/inhibit",
  p(r"To read a timing diagram, slice it at every input change and apply the truth table in each interval. A gate can act as a switch for a signal: with a clock "
    r"on A and a control on B, an AND gate passes the clock only while B = 1 (B = 0 forces 0); an OR gate passes it only while B = 0 (B = 1 forces 1)."),
  FIG("m2_enable", "Enable/inhibit with AND and OR gates.")),
sec("3. Logic levels and noise margins",
  p(r"A gate's output promises at least \(V_{OH(min)}\) for HIGH and at most \(V_{OL(max)}\) for LOW; its input needs at least \(V_{IH(min)}\) and at most "
    r"\(V_{IL(max)}\). The gap between what an output guarantees and what an input needs is the noise it can tolerate:"),
  eq(r"NM_H = V_{OH} - V_{IH},\qquad NM_L = V_{IL} - V_{OL}"),
  p(r"The circuit's noise margin is the smaller of the two. For 74LS (\(V_{OH} = 2.7\), \(V_{IH} = 2.0\), \(V_{IL} = 0.8\), \(V_{OL} = 0.5\) V): \(NM_H = 0.7\) V, \(NM_L = 0.3\) V."),
  FIG("m2_levels", "Logic levels and noise margins.")),
sec("4. Speed, power and loading",
  p(r"Propagation delay is measured between the 50% points of input and output. \(t_{PHL}\) is for the <b>output</b> going HIGH→LOW, \(t_{PLH}\) for LOW→HIGH, "
    r"and the gate's delay is their average:"),
  eq(r"t_p = \frac{t_{PHL} + t_{PLH}}{2}"),
  FIG("m2_tpd", "Propagation delay between 50% points."),
  p(r"Supply current differs with the output HIGH and LOW, so the power uses the average. CMOS draws almost nothing when idle, and its power grows with frequency:"),
  eq(r"I_{CC(avg)} = \frac{I_{CCH} + I_{CCL}}{2},\quad P_D = V_{CC}I_{CC(avg)},\quad \text{CMOS } P_D \approx C_{pd}V_{DD}^2f"),
  where((r"C_{pd}", "power-dissipation capacitance from the data sheet"), (r"f", "switching frequency")),
  p(r"A fast gate that burns a lot of power isn't necessarily better, so families are compared by the <b>speed–power product</b>, an energy:"),
  eq(r"SPP = t_p\times P_D\ \ (\mathrm{pJ})"),
  p(r"<b>Fan-out</b> is how many gate inputs one output can drive. Check both states, since an output must sink the LOW input currents and source the HIGH ones:"),
  eq(r"\text{fan-out} = \min\!\left(\frac{I_{OL}}{I_{IL}},\ \frac{I_{OH}}{I_{IH}}\right)\ \text{rounded down}")),
ex("fan-out and speed–power", r"74LS00: \(I_{OL} = 8\) mA, \(I_{IL} = 0.4\) mA, \(I_{OH} = 400\ \mu\)A, \(I_{IH} = 20\ \mu\)A; \(t_{PHL} = 10\) ns, \(t_{PLH} = 9\) ns; \(P_D = 2\) mW per gate.",
   [r"\frac{8}{0.4} &= 20,\qquad \frac{400}{20} = 20 \Rightarrow \text{fan-out} = 20", r"t_p &= \frac{10 + 9}{2} = 9.5\ \mathrm{ns},\qquad SPP = (9.5\ \mathrm{ns})(2\ \mathrm{mW}) = 19\ \mathrm{pJ}"],
   r"20 unit loads; 19 pJ."),
sec("5. Families and output types",
  tbl(["", "TTL (74LS)", "CMOS (74HC)"], ["Supply", "5 V ± 5%", "2–6 V"], ["Static power", "mW per gate", "≈ 0 (rises with f)"],
      ["Unused inputs", "AND/NAND → HIGH; OR/NOR → LOW", "never leave floating"], ["Handling", "robust", "static-sensitive"]),
  ul("<b>Totem-pole</b> outputs must never be wired together.", "<b>Open-collector / open-drain</b> outputs need a pull-up resistor and can be wired together (wired-AND).",
     "<b>Tri-state</b> outputs add a high-impedance state so several devices can share a bus.", "<b>ECL</b> is the fastest (non-saturating) but power-hungry.")),
tip("Key ideas", "NAND and NOR are universal.", r"\(NM_H = V_{OH} - V_{IH}\), \(NM_L = V_{IL} - V_{OL}\); use the smaller.", r"\(t_p = (t_{PHL} + t_{PLH})/2\); SPP = \(t_pP_D\).", "Fan-out: the smaller ratio."),
trap("NAND is 0 only for all-1 inputs — not 'when any input is 1'.", r"\(t_{PHL}\) refers to the output going HIGH→LOW.", "Leaving CMOS inputs floating."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
REF("Floyd Ch. 4 (§4.1–4.8) · Mano &amp; Ciletti Ch. 2"),
p(r"Boolean algebra lets you shrink a logic expression before you build it — fewer gates, fewer inputs, less delay. Each rule below can be checked with a two- "
  r"or three-row truth table."),
sec("1. Laws and rules",
  p(r"Commutative, associative and distributive laws hold for both + and ·. Twelve basic rules follow. A variable ORed with 0 or ANDed with 1 is unchanged; "
    r"ORed with 1 or ANDed with 0 it is forced:"),
  eq(r"A + 0 = A,\quad A\cdot1 = A,\quad A + 1 = 1,\quad A\cdot0 = 0"),
  p(r"A variable combined with itself is unchanged, and with its complement gives the constant:"),
  eq(r"A + A = A,\quad AA = A,\quad A + \overline A = 1,\quad A\overline A = 0"),
  p(r"<b>Absorption</b> removes redundant terms. The second form is the one most often missed:"),
  eq(r"A + AB = A,\qquad A + \overline AB = A + B"),
  p(r"(Proof of the second: \(A + \overline AB = (A + \overline A)(A + B) = A + B\).) Unlike ordinary algebra, + also distributes over ·:"),
  eq(r"A(B+C) = AB + AC,\qquad A + BC = (A+B)(A+C)"),
  p(r"The <b>consensus</b> theorem drops a term that is implied by two others:"),
  eq(r"AB + \overline AC + BC = AB + \overline AC"),
  p(r"The <b>dual</b> of any rule swaps + ↔ · and 0 ↔ 1 (without complementing variables) and is also true: \(A(A + B) = A\), \(A(\overline A + B) = AB\). "
    r"Double complement gives \(\overline{\overline A} = A\).")),
sec("2. De Morgan's theorems",
  p(r"The complement of a product is the sum of the complements, and the complement of a sum is the product of the complements — 'break the bar, change the sign':"),
  eq(r"\overline{AB} = \overline A + \overline B,\qquad \overline{A + B} = \overline A\,\overline B"),
  p(r"They extend to any number of variables, and they give the gate equivalences: a NAND is a <b>negative-OR</b> (OR with bubbled inputs) and a NOR is a "
    r"<b>negative-AND</b>.")),
sec("3. From circuit to expression",
  p(r"Write the output of each gate in turn, working from the inputs to the output, then simplify."),
  FIG("m3_analysis", r"Gate outputs \(A\overline B\), \(\overline{BC}\), \(\overline AC\); OR them: \(Y = A\overline B + \overline B + \overline C + \overline AC = \overline B + \overline C + \overline A = \overline{ABC}\)."),
  p(r"The whole circuit reduces to a single 3-input NAND.")),
ex("simplification", r"Simplify \(Y = AB + A(B + C) + B(B + C)\).",
   [r"Y &= AB + AB + AC + BB + BC", r"&= AB + AC + B + BC\qquad(AB + AB = AB,\ BB = B)", r"&= AB + AC + B\qquad(B + BC = B)", r"&= B + AC\qquad(B + AB = B)"], r"\(Y = B + AC\)."),
sec("4. Standard forms",
  p(r"A <b>minterm</b> \(m_i\) is a product of all the variables that is 1 for exactly one row (for example \(m_5 = A\overline BC\)). A function in standard "
    r"SOP form lists the rows where it is 1:"),
  eq(r"F = \sum m(\ldots)"),
  p(r"A <b>maxterm</b> \(M_i\) is a sum of all the variables that is 0 for exactly one row (\(M_5 = \overline A + B + \overline C\)). Standard POS lists the 0-rows:"),
  eq(r"F = \prod M(\ldots)"),
  p(r"The two lists of the same function are complementary, and \(\overline F\) uses the minterms missing from \(F\)."),
  ROW(FIG("m3_tt", r"\(F = \sum m(1, 2, 5, 7) = \prod M(0, 3, 4, 6)\)."), FIG("m3_sop", r"Two-level AND-OR circuit of the simplified \(F = \overline AB\overline C + \overline BC + AC\)."))),
tip("Key ideas", r"\(A + \overline AB = A + B\).", r"\(A + BC = (A + B)(A + C)\).", "De Morgan: break the bar, change the sign.", "Σm lists the 1s; ΠM lists the 0s."),
trap(r"\(\overline{AB} \ne \overline A\,\overline B\): one long bar is not two short bars.", r"\(A + \overline AB = A + B\), not \(AB\).", "The dual does not complement the variables."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
REF("Floyd §4.9–4.11 · Mano &amp; Ciletti Ch. 3"),
p(r"A Karnaugh map is a truth table arranged so that neighbouring cells differ in one variable. Adjacent 1s can then be grouped by eye, and each group "
  r"drops the variables that change across it — the algebra rule \(AB + A\overline B = A\) done visually."),
sec("1. Map layout",
  p(r"A map for \(n\) variables has one cell per truth-table row, and the rows and columns are in Gray order (00, 01, 11, 10) so neighbours differ in one bit:"),
  eq(r"2^n\ \text{cells; edges wrap around}"),
  p(r"Left and right edges are adjacent, and so are top and bottom; the four corners of a 4-variable map form one group."),
  ROW(FIG("m4_3var", "3-variable map: rows A, columns BC."), FIG("m4_4var", "4-variable map: rows AB, columns CD."))),
sec("2. Grouping rules",
  ul(r"Groups are rectangles of \(2^k\) cells (1, 2, 4, 8, 16) containing only 1s (and don't cares).", "Make each group as large as possible, and use as few groups as possible.",
     "Groups may overlap and may wrap around edges and corners."),
  p(r"A bigger group means a simpler term. Each doubling removes one variable — the one that changes inside the group:"),
  eq(r"\text{group of } 2^k \text{ cells} \to \text{term with } n - k \text{ literals}"),
  p(r"Write each term from the variables that stay constant across the group. To fill the map, put a 1 in each cell named by the minterm list:"),
  eq(r"F = \sum m(\dots)\ \text{— a 1 in each listed cell}")),
FIG("m4_example", r"\(F = \sum m(0, 2, 5, 7, 8, 10, 13, 15)\): the corners give \(\overline B\,\overline D\), the centre quad \(BD\), so \(F = \overline B\,\overline D + BD = \overline{B\oplus D}\)."),
sec("3. Prime and essential prime implicants",
  p(r"A <b>prime implicant</b> (PI) is a group that cannot be enlarged. Some PIs are compulsory:"),
  eq(r"\text{essential PI: a PI that covers a 1 no other PI covers}"),
  ol("List all prime implicants.", "Take every essential PI.", "Cover the remaining 1s with the fewest extra PIs."),
  FIG("m4_pi", r"\(\overline AB\overline C\) is essential (only it covers m4), \(BCD\) is essential (m15), \(\overline ABD\) is redundant: \(F = \overline AB\overline C + BCD\).")),
sec("4. Don't cares",
  p(r"Some input combinations never occur (1010–1111 in a BCD circuit) or their output does not matter. Mark them X and treat each one as 1 only if it makes a "
    r"group larger."),
  FIG("m4_dc", "With the don't cares at 7, 11, 13 and 15, eight cells group into F = D.")),
sec("5. Product-of-sums",
  p(r"To get a POS result, group the <b>0s</b>. This gives \(\overline F\) as an SOP; De Morgan then turns it into a POS, complementing every literal:"),
  eq(r"\text{group the 0s; complement the literals in each sum term}"),
  FIG("m4_pos", r"Group the 0s: \(\overline F = A\overline B + AC\), so \(F = (\overline A + B)(\overline A + \overline C)\)."),
  p(r"Choose whichever form needs fewer gates.")),
sec("6. Larger problems",
  p(r"<b>Five variables:</b> draw two 4-variable maps (E = 0 and E = 1). Cells in the same position on both maps are adjacent; a group spanning both maps drops E."),
  p(r"<b>Quine–McCluskey:</b> a tabular method for computers. List minterms grouped by number of 1s; combine pairs that differ in one bit (writing a dash); repeat. "
    r"The unmarked terms are the PIs, and a PI chart picks the essential ones and a minimum cover.")),
ex("K-map", r"Minimize \(F(A,B,C) = \sum m(1, 2, 5, 7)\).",
   [r"m_1, m_5 &\to \overline BC\qquad m_5, m_7 \to AC\qquad m_2 \text{ alone} \to \overline AB\overline C", r"F &= \overline BC + AC + \overline AB\overline C"], r"three terms, as in the Module 3 circuit."),
tip("Key ideas", "Gray order: 00, 01, 11, 10.", r"Group of \(2^k\) cells → \(n - k\) literals.", "Take essential PIs first.", "Don't cares: use only if they help.", "POS: group the 0s."),
trap("Columns 11 and 10 are swapped compared with binary order — read minterm numbers carefully.", "A group of three or six is never allowed.",
     r"For POS, complement the literals: a group where A = 1 gives \(\overline A\) in the sum term."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
REF("Floyd Ch. 5 · Mano &amp; Ciletti §3.7–3.8, Ch. 4"),
sec("1. Basic combinational structures",
  p(r"Most two-level circuits are AND-OR (SOP), OR-AND (POS) or AND-OR-Invert. An XOR is itself a small AND-OR circuit."),
  ROW(FIG("m5_aoi", r"AND-OR-Invert: \(Y = \overline{AB + CD}\)."), FIG("m5_xor", r"XOR from AND-OR: \(Y = A\overline B + \overline AB\)."))),
sec("2. Design procedure",
  ol("State the problem; name the inputs and outputs.", "Build the truth table.", "Minimize (K-map).", "Draw the circuit; convert to the gates available.", "Verify with a truth table or simulation.")),
ex("majority voter", r"Y = 1 when at least two of A, B, C are 1.",
   [r"Y &= \sum m(3, 5, 6, 7)", r"\text{K-map: three overlapping pairs} &\Rightarrow Y = AB + BC + AC"], r"\(Y = AB + BC + AC\)."),
FIG("m5_maj", "Majority function as a two-level AND-OR circuit."),
sec("3. Universal-gate implementations",
  p(r"A NAND with its inputs tied is a NOT; NAND followed by NOT is AND; NANDs on complemented inputs give OR (De Morgan). Counting gates:"),
  eq(r"\text{NOT } 1,\quad \text{AND } 2,\quad \text{OR } 3,\quad \text{XOR } 4"),
  FIG("m5_univ", "NOT, AND, OR and XOR from NAND gates."),
  p(r"Any two-level SOP circuit converts directly: replace every gate with a NAND. Redraw the output NAND as a negative-OR and the bubbles cancel in pairs:"),
  eq(r"\overline{\overline{AB}\cdot\overline{CD}} = AB + CD"),
  p(r"So NAND–NAND realizes AND–OR, and by the dual argument NOR–NOR realizes OR–AND:"),
  eq(r"\text{NAND–NAND} = \text{AND–OR (SOP)},\qquad \text{NOR–NOR} = \text{OR–AND (POS)}"),
  p(r"A single-literal term enters the output gate complemented."),
  FIG("m5_nn", "NAND–NAND realization of AB + CD.")),
sec("4. Levels, delay and hazards",
  p(r"Two-level circuits are fastest: two gate delays plus any input inverters. Count levels along the longest path. A <b>static-1 hazard</b> is a brief 0 "
    r"when one input changes and the output should stay 1, because two product terms hand over through gates with different delays. Adding the "
    r"<b>consensus term</b> — the redundant K-map group bridging the two adjacent groups — covers the hand-over and removes it."),
  FIG("m5_hazard", r"\(Y = A\overline B + BC\) with the consensus term \(AC\) added to prevent a glitch when B changes with A = C = 1.")),
tip("Key ideas", "Design: truth table → K-map → circuit → convert → verify.", "NAND–NAND = SOP; NOR–NOR = POS.", "NOT 1, AND 2, OR 3, XOR 4 NANDs.", "Consensus term removes a static-1 hazard."),
trap("In NAND–NAND, a single-literal term feeds the output NAND complemented.", "NOR–NOR gives POS, not SOP.", "Counting gates instead of levels for delay."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
REF("Floyd §2.6, Ch. 6 (§6.1–6.4) · Mano &amp; Ciletti §4.5–4.8"),
sec("1. Half and full adders",
  p(r"A <b>half adder</b> adds two bits. The sum is 1 when exactly one bit is 1 (XOR); the carry is 1 when both are (AND):"),
  eq(r"S = A\oplus B,\qquad C = AB"),
  p(r"A <b>full adder</b> also takes a carry in. The sum is the XOR of all three; a carry comes out if both bits are 1, or if one is and there is a carry in:"),
  eq(r"S = A\oplus B\oplus C_{in},\qquad C_{out} = AB + C_{in}(A\oplus B)"),
  p(r"It is built from two half adders and an OR gate."),
  ROW(FIG("m6_ha", "Half adder."), FIG("m6_fa", "Full adder.")),
  tbl(["A", "B", "Cin", "Cout", "S"], ["0", "0", "0", "0", "0"], ["0", "0", "1", "0", "1"], ["0", "1", "0", "0", "1"], ["0", "1", "1", "1", "0"],
      ["1", "0", "0", "0", "1"], ["1", "0", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "1", "1", "1"])),
sec("2. Ripple-carry adder",
  p(r"Chaining \(n\) full adders, each carry out feeding the next carry in, adds \(n\)-bit words (the 74LS283 is a 4-bit adder). The answer is not final until the "
    r"carry has rippled through every stage, so the worst-case delay grows with word length:"),
  eq(r"t \approx (n - 1)\,t_{carry} + t_{sum}"),
  FIG("m6_ripple", "4-bit ripple-carry adder: 1011 + 0110 = 1 0001 (11 + 6 = 17).")),
sec("3. Carry look-ahead",
  p(r"Each stage either <b>generates</b> a carry by itself (both bits 1) or <b>propagates</b> an incoming one (exactly one bit 1):"),
  eq(r"G_i = A_iB_i,\quad P_i = A_i\oplus B_i,\quad C_{i+1} = G_i + P_iC_i"),
  p(r"Substituting each carry into the next expresses every carry directly in terms of the inputs, for example \(C_2 = G_1 + P_1G_0 + P_1P_0C_0\). Every carry is "
    r"then two gate levels deep, whatever the word length (74LS182)."),
  FIG("m6_cla", "Carry look-ahead logic.")),
sec("4. Adder/subtractor and overflow",
  p(r"Subtraction is addition of the 2's complement. A control line M feeds XOR gates on every B input and the first carry: with M = 0 the circuit adds; with M = 1 "
    r"it inverts B and adds 1:"),
  eq(r"A + \overline B + 1 = A - B"),
  p(r"For signed numbers, overflow occurs when the carry into the sign bit differs from the carry out of it:"),
  eq(r"V = C_4\oplus C_3"),
  FIG("m6_addsub", "4-bit adder/subtractor.")),
sec("5. BCD adder and comparator",
  p(r"Adding two BCD digits in binary gives a correct result up to 9. For sums 10–19 the binary result must skip the six unused codes, so:"),
  eq(r"\text{add } 0110 \text{ if the sum} > 9 \text{ or a carry occurs}"),
  p(r"and send a decimal carry to the next digit."),
  FIG("m6_bcd", "BCD adder with the 0110 correction."),
  p(r"A <b>magnitude comparator</b> (74LS85) finds A = B when every bit pair is equal, using XNORs:"),
  eq(r"A = B \iff \overline{A_i\oplus B_i} = 1 \text{ for every bit}"),
  p(r"A > B or A < B is decided by the most significant bit where they differ."),
  FIG("m6_cmp", "Magnitude comparator.")),
ex("BCD addition", r"Add 7 + 5 in BCD.",
   [r"0111 + 0101 &= 1100 = 12 \gt 9", r"1100 + 0110 &= 1\,0010", r"&\Rightarrow \text{BCD } 0001\ 0010 = 12\ \ \checkmark"], r"0001 0010."),
ex("subtraction and overflow", r"4-bit 2's complement: 0101 − 0011, and 0110 + 0011.",
   [r"0101 + 1100 + 1 &= 1\,0010 \Rightarrow 0010 = 2\ \ (\text{carry discarded})", r"0110 + 0011 &= 1001:\ C_3 = 1,\ C_4 = 0 \Rightarrow V = 1"], r"2; the second overflows (6 + 3 = 9 > 7)."),
tip("Key ideas", r"\(S = A\oplus B\oplus C_{in}\), \(C_{out} = AB + C_{in}(A\oplus B)\).", r"Ripple delay grows with \(n\); look-ahead does not.", "Subtract: invert B and set C0 = 1.",
    r"\(V = C_4\oplus C_3\).", "BCD: add 0110 when the sum exceeds 9."),
trap("Subtraction needs both the XOR inversion and C0 = 1.", "In 2's complement the end carry is discarded; in 1's complement it is added back.",
     "The BCD correction is also needed for sums 16–19, which produce a carry."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
REF("Floyd Ch. 6 (§6.5–6.10) · Mano &amp; Ciletti §4.9–4.11"),
sec("1. Decoders",
  p(r"A decoder recognizes each input code and activates exactly one output for it. With \(n\) inputs there is one output per code, and each output is a minterm:"),
  eq(r"n \text{ inputs} \to 2^n \text{ outputs, each a minterm}"),
  FIG("m7_dec", "3-to-8 decoder with active-LOW outputs: input 101 drives Y5 LOW."),
  p(r"So a decoder plus an OR gate realizes any function — OR the active-HIGH outputs of the function's minterms, or NAND the active-LOW ones. The 74LS138 has "
    r"three enables (G1 active-HIGH, \(\overline{G2A}\), \(\overline{G2B}\) active-LOW); two of them make a 4-to-16 decoder, the MSB enabling one directly and the "
    r"other through its active-LOW enable."),
  FIG("m7_decfn", r"Decoder as a minterm generator: \(F = \sum m(1, 2, 4, 7)\).")),
sec("2. Encoders",
  p(r"An encoder does the reverse: one active input produces its binary code. If several inputs can be active at once, a <b>priority encoder</b> resolves it:"),
  eq(r"\text{the highest-numbered active input wins}"),
  FIG("m7_penc", "Priority encoder: with D1 and D4 active, the output is 100."),
  p(r"The 74LS148 (8-line to 3-line) uses active-LOW inputs and outputs; the 74LS147 encodes decimal to BCD.")),
sec("3. Seven-segment displays",
  ROW(FIG("m7_seg0"), FIG("m7_seg2"), FIG("m7_seg7"), FIG("m7_seg9")),
  p(r"Segment lists: 0 = abcdef, 1 = bc, 2 = abdeg, 3 = abcdg, 4 = bcfg, 5 = acdfg, 6 = acdefg, 7 = abc, 8 = all, 9 = abcdfg. A BCD-to-7-segment decoder "
    r"drives them: the 7447 (active-LOW, open collector) for common-anode displays, the 7448 (active-HIGH) for common-cathode. Each segment needs a current-limiting resistor.")),
sec("4. Multiplexers",
  p(r"A multiplexer (data selector) routes one of its data inputs to the output, chosen by the select lines. For a 4:1 MUX each data input is ANDed with the "
    r"select minterm that picks it:"),
  eq(r"Y = \overline{S_1}\,\overline{S_0}I_0 + \overline{S_1}S_0I_1 + S_1\overline{S_0}I_2 + S_1S_0I_3"),
  FIG("m7_mux", "4:1 multiplexer."),
  p(r"A MUX with \(n - 1\) select lines can realize any \(n\)-variable function. For three variables:"),
  eq(r"\text{any 3-variable } F:\ A, B \text{ on selects; } 0,\ 1,\ C,\ \overline C \text{ on data inputs}"),
  p(r"For each AB pair, look at the two truth-table rows (C = 0 and C = 1) and see whether F is 0, 1, C or \(\overline C\)."),
  FIG("m7_muxfn", r"\(F = \sum m(1, 4, 6, 7)\) on a 4:1 MUX.")),
ex("MUX implementation", r"\(F(A,B,C) = \sum m(1, 4, 6, 7)\).",
   [r"AB = 00:\ F &= C\ (m_1 \text{ only}) \Rightarrow I_0 = C", r"AB = 01:\ F &= 0 \Rightarrow I_1 = 0", r"AB = 10:\ F &= \overline C\ (m_4) \Rightarrow I_2 = \overline C",
    r"AB = 11:\ F &= 1\ (m_6, m_7) \Rightarrow I_3 = 1"], r"\(I_0 = C\), \(I_1 = 0\), \(I_2 = \overline C\), \(I_3 = 1\)."),
sec("5. Demultiplexers",
  p(r"A demultiplexer routes one data input to the output chosen by the selects. A decoder with its enable used as the data input does the same job."),
  FIG("m7_demux", "1-to-4 demultiplexer.")),
tip("Key ideas", r"Decoder: \(n\) → \(2^n\), each output a minterm.", "Priority encoder: highest active input wins.", "MUX: selects choose the input; n − 1 selects suffice for n variables.",
    "7447 → common anode; 7448 → common cathode."),
trap("Active-LOW decoder outputs need a NAND (not an OR) to form a sum of minterms.", "A 32:1 MUX from 8:1 MUXes needs 4 + 1 = 5 devices.", "Mixing up 7447/7448 display types."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
REF("Floyd Ch. 7 · Mano &amp; Ciletti §5.1–5.4"),
p(r"Combinational outputs depend only on the present inputs. Sequential circuits also remember: their outputs depend on past inputs, stored in latches and flip-flops."),
sec("1. S-R latches",
  p(r"Two cross-coupled NOR gates hold either state. S = 1 sets Q, R = 1 resets it, and S = R = 0 holds. The next state is"),
  eq(r"Q^+ = S + \overline RQ,\qquad S = R = 1 \text{ not allowed}"),
  p(r"(S = R = 1 forces both outputs to 0 and leaves the final state unpredictable when released.) The NAND latch is the same with active-LOW inputs: \(\overline S = 0\) sets. "
    r"It is the classic switch debouncer."),
  ROW(FIG("m8_nor", "NOR latch (active-HIGH S, R)."), FIG("m8_nand", "NAND latch (active-LOW inputs).")),
  tbl(["S R", "NOR latch Q", "S̄ R̄", "NAND latch Q"], ["0 0", "hold", "1 1", "hold"], ["1 0", "1 (set)", "0 1", "1 (set)"], ["0 1", "0 (reset)", "1 0", "0 (reset)"],
      ["1 1", "invalid", "0 0", "invalid"])),
sec("2. Latches versus flip-flops",
  p(r"A gated D latch is <b>transparent</b> while its enable is 1 (Q follows D). An edge-triggered flip-flop samples its inputs only at the clock edge, so the "
    r"output changes once per clock. A bubble at the clock input means falling-edge triggered."),
  FIG("m8_dvsff", "Gated D latch versus rising-edge D flip-flop.")),
sec("3. D, J-K and T flip-flops",
  p(r"The <b>D</b> flip-flop stores whatever is on D at the edge:"),
  eq(r"Q^+ = D"),
  p(r"The <b>J-K</b> flip-flop is an S-R with the invalid state put to use: J = K = 1 toggles. Its characteristic equation is"),
  eq(r"Q^+ = J\overline Q + \overline KQ"),
  p(r"The <b>T</b> (toggle) flip-flop holds when T = 0 and toggles when T = 1:"),
  eq(r"Q^+ = T\oplus Q"),
  ROW(FIG("m8_dsym", "D flip-flop."), FIG("m8_jksym", "J-K flip-flop with PRE and CLR."), FIG("m8_tsym", "T flip-flop.")),
  tbl(["Type", "Function", "Excitation (Q → Q⁺)"], ["D", "Q⁺ = D", "D = Q⁺"], ["J-K", "00 hold, 01 reset, 10 set, 11 toggle", "0→0: 0X; 0→1: 1X; 1→0: X1; 1→1: X0"],
      ["T", "0 hold, 1 toggle", "T = Q ⊕ Q⁺"], ["S-R", "00 hold, 10 set, 01 reset, 11 invalid", "0→0: 0X; 0→1: 10; 1→0: 01; 1→1: X0"]),
  p(r"The <b>excitation table</b> runs the other way — given the transition you want, what inputs are needed — and is the tool for designing counters. "
    r"PRE and CLR are <b>asynchronous</b>: they act at once and override the clock. A master-slave (pulse-triggered) flip-flop changes on the trailing edge of the clock pulse.")),
sec("4. Timing",
  p(r"D must be stable for the <b>setup time</b> \(t_{su}\) before the edge and the <b>hold time</b> \(t_h\) after it. In a synchronous circuit, a signal leaves one "
    r"flip-flop, passes through logic and must arrive at the next one a setup time before the next edge, so the clock period sets a limit:"),
  eq(r"f_{max} = \frac{1}{t_{pd(FF)} + t_{pd(comb)} + t_{su}}"),
  FIG("m8_setup", "Setup and hold window."),
  p(r"A toggling flip-flop divides its clock by 2.")),
sec("5. One-shots and the 555 timer",
  p(r"A <b>one-shot</b> (monostable) gives one pulse of fixed width per trigger. For the 74121:"),
  eq(r"t_W \approx 0.7R_{EXT}C_{EXT}"),
  p(r"Retriggerable one-shots (74122/123) restart their timing on every trigger. The <b>555</b> as an <b>astable</b> runs freely; the capacitor charges through "
    r"\(R_1 + R_2\) and discharges through \(R_2\):"),
  eq(r"f = \frac{1.44}{(R_1 + 2R_2)C},\qquad D = \frac{R_1 + R_2}{R_1 + 2R_2}\times100\%"),
  p(r"so the duty cycle is always above 50% in this circuit. As a <b>monostable</b>, one trigger gives a pulse of"),
  eq(r"t_W = 1.1R_1C_1")),
ex("555 astable", r"\(R_1 = 2.2\) kΩ, \(R_2 = 4.7\) kΩ, \(C = 0.022\ \mu\)F.",
   [r"f &= \frac{1.44}{(2.2\ \mathrm k + 9.4\ \mathrm k)(0.022\ \mu)} = 5.64\ \mathrm{kHz}", r"D &= \frac{2.2 + 4.7}{2.2 + 9.4}\times100\% = 59.5\%"], r"5.64 kHz at 59.5% duty."),
ex("maximum clock", r"\(t_{pd(FF)} = 10\) ns, logic delay 5 ns, \(t_{su} = 3\) ns.", [r"f_{max} &= \frac{1}{10 + 5 + 3\ \mathrm{ns}} = 55.6\ \mathrm{MHz}"], r"55.6 MHz."),
tip("Key ideas", r"S-R \(Q^+ = S + \overline RQ\); D \(Q^+ = D\); J-K \(J\overline Q + \overline KQ\); T \(T\oplus Q\).", "Excitation tables drive counter design.",
    "PRE/CLR ignore the clock.", r"555 \(f = 1.44/[(R_1 + 2R_2)C]\); monostable \(1.1R_1C_1\)."),
trap(r"The NAND latch's inputs are active-LOW: \(\overline S = 0\) sets.", "J = K = 1 toggles — it does not set.", "A bubble on the clock input means falling edge."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
REF("Floyd Ch. 9 · Mano &amp; Ciletti §6.3–6.5"),
p(r"A counter is a set of flip-flops that steps through a fixed sequence of states, one per clock. Its <b>modulus</b> (MOD) is the number of states. Each flip-flop "
  r"doubles the number of states available, so for MOD-N you need"),
eq(r"\text{smallest } n \text{ with } 2^n \ge N\ \ (N = \text{MOD})"),
sec("1. Asynchronous (ripple) counters",
  p(r"Each J-K flip-flop has J = K = 1, so it toggles on every falling edge of its clock. The first is clocked by the input, and each output clocks the next stage:"),
  eq(r"\text{each T flip-flop divides the clock by } 2"),
  p(r"so \(Q_0 = f/2\), \(Q_1 = f/4\), \(Q_2 = f/8\)."),
  ROW(FIG("m9_ripple", "3-bit ripple up counter."), FIG("m9_ripwave", "Waveforms: count 0 → 7 → 0.")),
  p(r"To count down with falling-edge flip-flops, take the next stage's clock from the complement output:"),
  eq(r"\text{clock each stage from } \overline Q \text{ of the previous one}"),
  p(r"The drawback is that each stage changes one delay after the previous one, so the outputs settle only after \(n\) delays. If all outputs must settle in one period:"),
  eq(r"f_{max} = \frac{1}{n\,t_{pd}}"),
  p(r"The intermediate wrong states during the ripple can also cause decoding glitches.")),
sec("2. Truncated (MOD-N) ripple counters",
  p(r"To count to fewer than \(2^n\), detect the first unwanted state N and use it to clear the counter."),
  FIG("m9_mod6", "MOD-6: the NAND detects 110 and clears the counter, so states 0–5 are used."),
  p(r"The state 110 exists only for a moment — a glitch.")),
sec("3. Synchronous counters",
  p(r"All flip-flops share one clock. A stage toggles when all the lower bits are 1 (AND gates feed the T or J-K inputs). Every output changes together, and the "
    r"speed limit no longer depends on the number of bits:"),
  eq(r"f_{max} = \frac{1}{t_{pd(FF)} + t_{pd(AND)} + t_{su}}"),
  FIG("m9_sync", "3-bit synchronous binary counter."),
  p(r"A synchronous decade counter (74LS160) adds logic so 1001 → 0000. The 74LS163 is a 4-bit binary counter with synchronous clear and parallel load; its RCO/TC "
    r"output enables the next stage when cascading.")),
sec("4. Designing a synchronous counter",
  ol("Draw the state diagram and the next-state table.", "Use the flip-flop excitation table to write the J, K (or D, T) needed for every transition.",
     "Minimize each input with a K-map (unused states are don't cares).", "Draw the circuit and check unused states for lock-up.")),
ex("3-bit Gray-code counter", r"Sequence 000 → 001 → 011 → 010 → 110 → 111 → 101 → 100 → 000 with J-K flip-flops.",
   [r"Q_0:\ J_0 &= 1 \text{ at } Q_2Q_1 = 00, 11 \Rightarrow J_0 = \overline{Q_2\oplus Q_1},\quad K_0 = Q_2\oplus Q_1", r"Q_1:\ J_1 &= \overline{Q_2}Q_0,\quad K_1 = Q_2Q_0",
    r"Q_2:\ J_2 &= Q_1\overline{Q_0},\quad K_2 = \overline{Q_1}\,\overline{Q_0}"], r"the six input equations above."),
FIG("m9_states", "State diagram of the 3-bit Gray-code counter."),
sec("5. Cascading and frequency division",
  p(r"Cascaded counters multiply their moduli: MOD-10 driving MOD-6 is MOD-60 (digital clocks turn 60 Hz into 1 Hz this way). The last output runs at \(f_{in}/\text{MOD}\).")),
ex("counter speed", r"4-bit counter, flip-flop delay 10 ns, AND delay 5 ns, setup 3 ns.",
   [r"\text{ripple: } f_{max} &= \frac{1}{4(10\ \mathrm{ns})} = 25\ \mathrm{MHz}", r"\text{synchronous: } f_{max} &= \frac{1}{10 + 5 + 3\ \mathrm{ns}} = 55.6\ \mathrm{MHz}"],
   r"25 MHz ripple; 55.6 MHz synchronous (and it stays that at 8 bits, while the ripple counter drops to 12.5 MHz)."),
tip("Key ideas", r"MOD-N needs \(2^n \ge N\).", r"Ripple \(f_{max} = 1/(nt_{pd})\); synchronous independent of \(n\).", "Truncate by clearing on state N.", "Design: excitation table + K-maps."),
trap("A MOD-N counter with a NAND clear decodes state N, not N − 1.", "The MSB of a decade counter has a 20% duty cycle, not 50%.", "Forgetting to check unused states for lock-up."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
REF("Floyd Ch. 8 · Mano &amp; Ciletti §5.5–5.8, §6.1–6.2"),
sec("1. Shift registers",
  p(r"A chain of D flip-flops, each Q feeding the next D, moves the data one stage per clock. Data can enter serially or in parallel and leave serially or in "
    r"parallel: SISO, SIPO, PISO (74HC165), PIPO. The universal 74HC194 holds, shifts right, shifts left or loads (S1S0 = 00, 01, 10, 11)."),
  FIG("m10_sipo", "4-bit serial-in shift register."),
  tbl(["Clock", "Din", "Q0", "Q1", "Q2", "Q3"], ["0", "—", "0", "0", "0", "0"], ["1", "1", "1", "0", "0", "0"], ["2", "0", "0", "1", "0", "0"], ["3", "1", "1", "0", "1", "0"],
      ["4", "1", "1", "1", "0", "1"]),
  p(r"Loading \(n\) bits serially takes \(n\) clocks (2n to load and shift them all out). A bit entering an \(n\)-stage register reaches the end after \(n\) clocks, so the register is a delay line:"),
  eq(r"t_d = \frac{n}{f_{CLK}}"),
  p(r"Moving every bit one place changes its weight by 2:"),
  eq(r"\text{left} = \times2,\qquad \text{right} = \div2\ \ \text{(unsigned)}")),
sec("2. Ring and Johnson counters",
  p(r"Feeding the last output back to the first input turns a shift register into a counter. The <b>ring counter</b> circulates a single 1 (preset to 1000):"),
  eq(r"Q_3 \to D_0:\ \text{MOD-}n"),
  p(r"The <b>Johnson</b> (twisted-ring) counter feeds back the complement, filling with 1s and then 0s, so it has twice the states:"),
  eq(r"\overline{Q_3} \to D_0:\ \text{MOD-}2n"),
  p(r"For four stages: 0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001. Both decode with simple 2-input gates and are glitch-free."),
  ROW(FIG("m10_ring", "Ring counter."), FIG("m10_johnson", "Johnson counter."))),
sec("3. Analysis of clocked sequential circuits",
  ol("Write the flip-flop input equations from the circuit (for D flip-flops these are the next-state equations).", "Build the state table: present state + input → next state + output.",
     "Draw the state diagram."),
  FIG("m10_seq", r"\(A^+ = Ax + Bx\), \(B^+ = \overline Ax\), \(y = (A + B)\overline x\)."),
  tbl(["Present AB", "x = 0: next, y", "x = 1: next, y"], ["00", "00, 0", "01, 0"], ["01", "00, 1", "11, 0"], ["10", "00, 1", "10, 0"], ["11", "00, 1", "10, 0"])),
sec("4. Mealy and Moore machines",
  p(r"A state machine's output either depends on the state and the present input (Mealy) or on the state alone (Moore):"),
  eq(r"\text{Mealy: output on the arrows (state, input)},\qquad \text{Moore: output in the state}"),
  p(r"A Moore machine usually needs one more state but its outputs cannot glitch with the input. To build a machine with \(k\) states:"),
  eq(r"\text{binary: } \lceil\log_2 k\rceil\ \text{flip-flops},\qquad \text{one-hot: } k"),
  p(r"Equivalent states (same outputs and same or equivalent next states for every input) can be merged before encoding."),
  ROW(FIG("m10_mealy", "Mealy '101' detector: outputs on the arrows."), FIG("m10_moore", "Moore '101' detector: output in the state."))),
ex("shift-register delay", r"An 8-stage register clocked at 1 MHz.", [r"t_d &= \frac{8}{1\ \mathrm{MHz}} = 8\ \mu\mathrm s"], r"8 µs."),
ex("flip-flops for a state machine", r"A machine with 5 states.", [r"\text{binary: } \lceil\log_2 5\rceil &= 3", r"\text{one-hot: } &5"], r"3 binary-encoded or 5 one-hot."),
tip("Key ideas", r"Delay \(n/f_{CLK}\); left shift ×2.", r"Ring MOD-\(n\); Johnson MOD-\(2n\); binary \(2^n\).", "Analysis: input equations → state table → diagram.", "Mealy output on arrows; Moore in states."),
trap("In a Mealy machine read the output from the arrow being taken, before moving to the next state.", "Serial loading shifts toward Q3: the first bit in ends in the last stage.",
     "Johnson = 2n states, not n."),
)
