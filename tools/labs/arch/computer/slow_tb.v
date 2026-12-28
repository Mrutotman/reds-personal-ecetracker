// The computer with Icarus Verilog: slow, but it needs no other program. Writes pictures and text into files.
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst = 1; wire [31:0] ins, pc, n; wire [7:0] leds, ch; wire tx, fr; reg [8*64:1] f; integer i, o, k; reg [31:0] c [0:7]; soc s(clk, rst, 0, ins, pc, leds, tx, ch, fr, n); always #5 clk = ~clk;
  always @(posedge clk) if (!rst) begin
    if (tx) begin $fwrite(o, "T %0d\n", ch); $fflush(o); end
    case (ins[6:0]) 7'h13: k = 0; 7'h33: k = 1; 7'h03: k = 2; 7'h23: k = 3; 7'h63: k = 4; 7'h6f, 7'h67: k = 5; 7'h37, 7'h17: k = 6; default: k = 7; endcase c[k] = c[k] + 1;
    if (n % 100000 == 99999) begin $fwrite(o, "P %0d %0d %0d %0d", n, leds, pc, ins); for (i = 0; i < 8; i = i + 1) begin $fwrite(o, " %0d", c[i]); c[i] = 0; end $fwrite(o, " "); for (i = 0; i < 4800; i = i + 1) $fwrite(o, "%08x", s.m[57344 + i]); $fwrite(o, "\n"); $fflush(o); end
  end
  initial begin o = $fopen("out.txt", "w"); for (i = 0; i < 65536; i = i + 1) s.m[i] = 0; for (i = 0; i < 8; i = i + 1) c[i] = 0; if (!$value$plusargs("f=%s", f)) $finish; $readmemh(f, s.m); repeat (2) @(negedge clk); rst = 0; end
endmodule
