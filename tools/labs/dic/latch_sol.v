// Lab 7 - this design simulates well, but the synthesis shows a problem
module led_ctrl (input clk, input rst_n, input en, input [1:0] mode, output reg [7:0] led);
  reg [7:0] count;
  reg [7:0] pattern;

  always @(posedge clk or negedge rst_n)
    if (!rst_n)  count <= 8'd0;
    else if (en) count <= count + 8'd1;

  always @(*)
    case (mode)
      2'b00: pattern = count;
      2'b01: pattern = ~count;
      2'b10: pattern = {count[3:0], count[7:4]};
      default: pattern = 8'h00;
    endcase

  always @(posedge clk or negedge rst_n)
    if (!rst_n) led <= 8'd0;
    else        led <= pattern;
endmodule
