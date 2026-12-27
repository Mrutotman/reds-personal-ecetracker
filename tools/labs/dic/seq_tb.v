`timescale 1ns/1ps
module tb;
  reg clk = 0, rst_n = 0, din = 0; wire hit;
  reg [3:0] last = 0; reg want = 0; integer i, err = 0, n = 0, sum = 0, seed = 7;
  seq1011 dut (.clk(clk), .rst_n(rst_n), .din(din), .hit(hit));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst_n = 1;
    for (i = 0; i < 300; i = i + 1) begin
      @(negedge clk); din = $random(seed);
      @(posedge clk); last = {last[2:0], din}; want = (last == 4'b1011);
      #1 if (hit !== want) begin
        if (err < 5) $display("t=%0t: last four bits %b, hit=%b, expected %b", $time, last, hit, want);
        err = err + 1;
      end
      if (hit === 1'b1) begin n = n + 1; sum = (sum * 31 + i) % 9973; end
    end
    if (err == 0) $display("PASS: %0d patterns found. CODE %0d", n, sum);
    else          $display("FAIL: %0d errors", err);
    $finish;
  end
endmodule
