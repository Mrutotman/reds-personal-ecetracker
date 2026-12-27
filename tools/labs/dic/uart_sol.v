module uart_tx #(parameter DIV = 16) (
  input clk, input rst_n, input [7:0] data, input valid,
  output ready, output reg tx);
  reg [$clog2(DIV)-1:0] tick;
  reg [3:0] left;                 // bits that are still to send, 0 = idle
  reg [8:0] shift;
  assign ready = (left == 4'd0);
  always @(posedge clk or negedge rst_n)
    if (!rst_n) begin tx <= 1'b1; tick <= 0; left <= 4'd0; shift <= 9'h1ff; end
    else if (ready) begin
      tick <= 0;
      if (valid) begin tx <= 1'b0; shift <= {1'b1, data}; left <= 4'd10; end
      else tx <= 1'b1;
    end else if (tick == DIV - 1) begin
      tick <= 0; left <= left - 4'd1;
      if (left != 4'd1) begin tx <= shift[0]; shift <= {1'b1, shift[8:1]}; end
    end else tick <= tick + 1'b1;
endmodule
