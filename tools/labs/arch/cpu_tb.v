// Test of the project:  iverilog -o t cpu.v alu.v cpu_tb.v  and then  vvp t
// For the waves:  vvp t +wave=3   makes cpu.vcd of program 3 for GTKWave
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst = 1; wire [31:0] pc, addr, wd; wire [3:0] we; always #5 clk = ~clk;
  reg [31:0] m [0:4095]; reg [31:0] res, right; integer n, good = 0, k, w, seen;
  cpu u(clk, rst, pc, m[pc[13:2]], addr, wd, we, m[addr[13:2]]);
  always @(posedge clk) if (!rst) begin
    if (we[0]) m[addr[13:2]][7:0] <= wd[7:0]; if (we[1]) m[addr[13:2]][15:8] <= wd[15:8]; if (we[2]) m[addr[13:2]][23:16] <= wd[23:16]; if (we[3]) m[addr[13:2]][31:24] <= wd[31:24];
    if (we == 4'b1111 && addr == 32'h3ff0) begin res = wd; seen = 1; end
  end
  task run(input [8*12:1] name, input integer num, input [31:0] r); begin
    for (k = 0; k < 4096; k = k + 1) m[k] = 0;
    case (num) 1: begin $readmemh("prog/p1_text.hex", m, 0); end
      2: begin $readmemh("prog/p2_text.hex", m, 0); $readmemh("prog/p2_data.hex", m, 2048); end
      3: begin $readmemh("prog/p3_text.hex", m, 0); $readmemh("prog/p3_data.hex", m, 2048); end
      4: begin $readmemh("prog/p4_text.hex", m, 0); end
      5: begin $readmemh("prog/p5_text.hex", m, 0); $readmemh("prog/p5_data.hex", m, 2048); end endcase
    if (w == num) begin $dumpfile("cpu.vcd"); $dumpvars(0, u); end
    rst = 1; seen = 0; n = 0; repeat (2) @(negedge clk); rst = 0;
    while (!seen && n < 20000) begin @(negedge clk); n = n + 1; end
    if (seen && res === r) begin good = good + 1; $display("%s ok, %0d instructions", name, n); end
    else if (seen) $display("%s wrong: result %h, right is %h", name, res, r); else $display("%s: no result after %0d clocks, pc = %h", name, n, pc);
    if (w == num) $dumpoff;
  end endtask
  initial begin
    if (!$value$plusargs("wave=%d", w)) w = 0;
    run("1 registers", 1, 32'h7ba0031e); run("2 memory", 2, 32'h66556863); run("3 sort", 3, 32'h0f5a44e9); run("4 recursion", 4, 32'h00000090); run("5 CRC-32", 5, 32'hcbf43926);
    if (good == 5) $display("CODE 7490"); else $display("%0d of 5 programs run", good); $finish;
  end
endmodule
