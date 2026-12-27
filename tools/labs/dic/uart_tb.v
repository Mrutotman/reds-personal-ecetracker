`timescale 1ns/1ps
module tb;
  localparam DIV = 16, N = 40;
  reg clk = 0, rst_n = 0, valid = 0; reg [7:0] data = 0; wire ready, tx;
  reg [7:0] sent [0:N-1]; integer i, k, err = 0, sum = 0, seed = 5, got = 0; reg [7:0] rx;
  uart_tx #(.DIV(DIV)) dut (.clk(clk), .rst_n(rst_n), .data(data), .valid(valid), .ready(ready), .tx(tx));
  always #5 clk = ~clk;
  initial begin #400000 $display("FAIL: timeout after %0d of %0d bytes", got, N); $finish; end
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #22 rst_n = 1; #1 if (tx !== 1'b1) begin $display("tx must be 1 when idle"); err = err + 1; end
    for (i = 0; i < N; i = i + 1) begin
      @(negedge clk); while (ready !== 1'b1) @(negedge clk);
      if (i % 5 == 4) repeat (37) @(negedge clk);
      data = $random(seed); sent[i] = data; valid = 1; @(negedge clk); valid = 0; data = 8'hxx;
    end
  end
  initial begin                         // an independent receiver
    @(posedge rst_n);
    for (k = 0; k < N; k = k + 1) begin
      @(negedge tx); repeat (DIV / 2) @(posedge clk); #1
      if (tx !== 1'b0) begin err = err + 1; $display("byte %0d: bad start bit", k); end
      for (integer j = 0; j < 8; j = j + 1) begin repeat (DIV) @(posedge clk); #1 rx[j] = tx; end
      repeat (DIV) @(posedge clk); #1 if (tx !== 1'b1) begin err = err + 1; $display("byte %0d: bad stop bit", k); end
      if (rx !== sent[k]) begin err = err + 1; if (err < 6) $display("byte %0d: sent %h, received %h", k, sent[k], rx); end
      sum = (sum * 37 + rx) % 99991; got = got + 1;
    end
    if (err == 0) $display("PASS: %0d bytes. CODE %0d", N, sum); else $display("FAIL: %0d errors", err);
    $finish;
  end
endmodule
