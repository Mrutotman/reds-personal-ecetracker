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
      3'b001: begin
        t = {1'b0, a} + {1'b0, ~b} + 9'd1; y = t[7:0]; carry = t[8];
        ovf = (a[7] != b[7]) && (y[7] != a[7]);
      end
      3'b010: y = a & b;
      3'b011: y = a | b;
      3'b100: y = a ^ b;
      3'b101: y = a << b[2:0];
      3'b110: y = a >> b[2:0];
      3'b111: y = ($signed(a) < $signed(b)) ? 8'd1 : 8'd0;
    endcase
  end
  assign zero = (y == 8'd0);
endmodule
