// Test of lab 3:  iverilog -o t alu.v alu_tb.v  and then  vvp t
`timescale 1ns/1ps
module tb;
  reg [31:0] a, b, r; reg [3:0] op; wire [31:0] y; wire z, lt, ltu; integer i, k, bad = 0, good = 0, e, n; reg clk = 0, st = 0; wire [63:0] p; wire d; reg [63:0] w;
  alu u(a, b, op, y, z, lt, ltu); mul v(clk, st, a, b, p, d); always #5 clk = ~clk;
  reg [3:0] ops [0:9]; reg [8*4:1] nm [0:9]; reg [31:0] sp [0:7];
  initial begin
    ops[0]=0; ops[1]=8; ops[2]=1; ops[3]=2; ops[4]=3; ops[5]=4; ops[6]=5; ops[7]=13; ops[8]=6; ops[9]=7;
    nm[0]="add"; nm[1]="sub"; nm[2]="sll"; nm[3]="slt"; nm[4]="sltu"; nm[5]="xor"; nm[6]="srl"; nm[7]="sra"; nm[8]="or"; nm[9]="and";
    sp[0]=0; sp[1]=1; sp[2]=32'hffffffff; sp[3]=32'h80000000; sp[4]=32'h7fffffff; sp[5]=32'h55555555; sp[6]=31; sp[7]=33;
    for (k = 0; k < 10; k = k + 1) begin
      e = 0; op = ops[k];
      for (i = 0; i < 300; i = i + 1) begin
        a = i < 64 ? sp[i[5:3]] : $random; b = i < 64 ? sp[i[2:0]] : $random; #1;
        case (k) 0: r = a + b; 1: r = a - b; 2: r = a << b[4:0]; 3: r = $signed(a) < $signed(b); 4: r = a < b; 5: r = a ^ b; 6: r = a >> b[4:0]; 7: begin r = a >> b[4:0]; if (a[31]) r = r | ~(32'hffffffff >> b[4:0]); end 8: r = a | b; 9: r = a & b; endcase
        if (y !== r || z !== (r == 0) || lt !== ($signed(a) < $signed(b)) || ltu !== (a < b)) begin if (e == 0) $display("%s: a=%h b=%h gives %h, right is %h (zero %b lt %b ltu %b)", nm[k], a, b, y, r, z, lt, ltu); e = e + 1; end
      end
      if (e == 0) begin good = good + 1; $display("%s ok", nm[k]); end
    end
    e = 0; n = 0;
    for (i = 0; i < 40; i = i + 1) begin
      a = i < 8 ? sp[i] : $random; b = i < 8 ? sp[7 - i] : $random; if (i == 8) begin a = 32'hffffffff; b = 32'hffffffff; end w = {32'b0, a} * {32'b0, b};
      @(negedge clk) st = 1; @(negedge clk) st = 0; n = 1; while (d !== 1 && n < 100) begin @(negedge clk); n = n + 1; end
      if (p !== w) begin if (e == 0) $display("mul: %h * %h gives %h, right is %h", a, b, p, w); e = e + 1; end
    end
    if (e == 0) begin good = good + 1; $display("mul ok, clocks for the last one: %0d", n); end
    if (good == 11) $display("CODE 5208"); else $display("%0d of 11 parts are right", good);
    $finish;
  end
endmodule
