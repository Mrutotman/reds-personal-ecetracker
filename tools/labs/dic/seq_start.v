// Lab 3 - find the pattern 1011 in a serial stream (overlap is allowed)
module seq1011 (input clk, input rst_n, input din, output reg hit);
  localparam S0 = 3'd0,  // nothing yet
             S1 = 3'd1,  // 1
             S2 = 3'd2,  // 10
             S3 = 3'd3;  // 101
  reg [2:0] state, next;

  always @(posedge clk or negedge rst_n)
    if (!rst_n) state <= S0;
    else        state <= next;

  always @(*) begin
    next = state;
    case (state)
      S0: next = din ? S1 : S0;
      S1: next = din ? S1 : S2;
      S2: next = S0;               // TODO: this line is not finished
      S3: next = S0;               // TODO: which end of 1011 can start a new pattern?
      default: next = S0;
    endcase
  end

  // hit is 1 in the clock cycle after the last bit of the pattern
  always @(posedge clk or negedge rst_n)
    if (!rst_n) hit <= 1'b0;
    else        hit <= 1'b0;       // TODO
endmodule
