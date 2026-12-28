// Runs one official test:  see run.py
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst = 1; wire [31:0] pc, addr, wd; wire [3:0] we; always #5 clk = ~clk; reg [31:0] m [0:4095]; reg [8*64:1] f; integer n = 0, k; reg [31:0] res; reg seen = 0;
  cpu u(clk, rst, pc, m[pc[13:2]], addr, wd, we, m[addr[13:2]]);
  always @(posedge clk) if (!rst) begin
    for (k = 0; k < 4; k = k + 1) if (we[k]) m[addr[13:2]][8*k +: 8] <= wd[8*k +: 8];
    if (we == 4'b1111 && addr == 32'h3ff0) begin res = wd; seen = 1; end
  end
  initial begin
    for (k = 0; k < 4096; k = k + 1) m[k] = 0; if (!$value$plusargs("f=%s", f)) $finish; $readmemh(f, m);
    repeat (2) @(negedge clk); rst = 0; while (!seen && n < 20000) begin @(negedge clk); n = n + 1; end
    if (seen && res === 1) $display("PASS %0d", n); else if (seen) $display("FAIL case %0d", res >> 1); else $display("FAIL no end, pc = %h", pc); $finish;
  end
endmodule
