// Lab 3: an ALU with the operations of RISC-V, and a multiplier that works step by step.
module alu(input [31:0] a, b, input [3:0] op, output reg [31:0] y, output zero, lt, ltu);
  // op = {bit 30 of the instruction, funct3}
  // 0000 add, 1000 sub, 0001 shift left, 0010 less (signed), 0011 less (unsigned)
  // 0100 xor, 0101 shift right, 1101 shift right with sign, 0110 or, 0111 and
  assign zero = (y == 0);
  assign lt  = $signed(a) < $signed(b);
  assign ltu = a < b;
  always @* case (op)
    4'b0000: y = a + b;
    4'b1000: y = a - b;
    4'b0001: y = a << b[4:0];
    4'b0010: y = {31'b0, lt};
    4'b0011: y = {31'b0, ltu};
    4'b0100: y = a ^ b;
    4'b0101: y = a >> b[4:0];
    4'b1101: y = $signed(a) >>> b[4:0];
    4'b0110: y = a | b;
    4'b0111: y = a & b;
    default: y = 0;
  endcase
endmodule

module mul(input clk, start, input [31:0] a, b, output reg [63:0] p, output reg done);
  // unsigned, one bit of b in each clock. Without the * operator.
  // start = 1 for one clock: take a and b, done = 0. When p is ready: done = 1.
  reg [31:0] m; reg [5:0] n;
  initial done = 0;
  wire [32:0] s = {1'b0, p[63:32]} + (p[0] ? {1'b0, m} : 33'b0);
  always @(posedge clk)
    if (start) begin m <= a; p <= {32'b0, b}; n <= 32; done <= 0; end
    else if (n != 0) begin p <= {s, p[31:1]}; n <= n - 1; done <= (n == 1); end
  initial n = 0;
endmodule
