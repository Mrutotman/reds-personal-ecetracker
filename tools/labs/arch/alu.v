// Lab 3: an ALU with the operations of RISC-V, and a multiplier that works step by step.
module alu(input [31:0] a, b, input [3:0] op, output reg [31:0] y, output zero, lt, ltu);
  // op = {bit 30 of the instruction, funct3}
  // 0000 add, 1000 sub, 0001 shift left, 0010 less (signed), 0011 less (unsigned)
  // 0100 xor, 0101 shift right, 1101 shift right with sign, 0110 or, 0111 and
  assign zero = (y == 0);
  assign lt  = 0;                    // your work
  assign ltu = 0;                    // your work
  always @* case (op)
    4'b0000: y = a + b;
    // your work: the other nine operations. Shifts use only b[4:0]
    default: y = 0;
  endcase
endmodule

module mul(input clk, start, input [31:0] a, b, output reg [63:0] p, output reg done);
  // unsigned, one bit of b in each clock. Without the * operator.
  // start = 1 for one clock: take a and b, done = 0. When p is ready: done = 1.
  initial done = 0;
  // your work
endmodule
