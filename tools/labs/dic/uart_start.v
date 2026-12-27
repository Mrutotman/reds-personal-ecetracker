// Final project - UART transmitter, 8 data bits, no parity, 1 stop bit
// When ready = 1 and valid = 1 at a clock edge, take data and send it.
// Frame: start bit 0, data bit 0 first ... data bit 7, stop bit 1. Each bit lasts DIV clocks.
module uart_tx #(parameter DIV = 16) (
  input clk, input rst_n, input [7:0] data, input valid,
  output ready, output reg tx);

  // TODO: a clock counter (0 to DIV-1), a bit counter (0 to 9), a shift register

  assign ready = 1'b0;
  always @(posedge clk or negedge rst_n)
    if (!rst_n) tx <= 1'b1;
    else        tx <= 1'b1;
endmodule
