// Lab 6 - 8-bit ALU
// op: 000 add, 001 subtract, 010 and, 011 or, 100 xor, 101 shift a left by b[2:0],
//     110 shift a right by b[2:0], 111 set y = 1 if a < b (signed)
module alu (input [7:0] a, input [7:0] b, input [2:0] op,
            output reg [7:0] y, output zero, output reg carry, output reg ovf);
  reg [8:0] t;
  always @(*) begin
    y = 8'd0; carry = 1'b0; ovf = 1'b0; t = 9'd0;
    case (op)
      3'b000: begin
        t = a + b; y = t[7:0]; carry = t[8];
        ovf = (a[7] == b[7]) && (y[7] != a[7]);
      end
      3'b010: y = a & b;
      // TODO: the other five operations
      // subtract: carry = 1 means "no borrow" (a >= b, unsigned)
      default: y = 8'd0;
    endcase
  end
  assign zero = 1'b0;   // TODO
endmodule
