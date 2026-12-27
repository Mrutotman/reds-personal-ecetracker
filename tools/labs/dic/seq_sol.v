module seq1011 (input clk, input rst_n, input din, output reg hit);
  localparam S0 = 3'd0, S1 = 3'd1, S2 = 3'd2, S3 = 3'd3;
  reg [2:0] state, next;
  always @(posedge clk or negedge rst_n)
    if (!rst_n) state <= S0;
    else        state <= next;
  always @(*) begin
    next = state;
    case (state)
      S0: next = din ? S1 : S0;
      S1: next = din ? S1 : S2;
      S2: next = din ? S3 : S0;
      S3: next = din ? S1 : S2;    // 1011 ends with 1, and 1010 ends with 10
      default: next = S0;
    endcase
  end
  always @(posedge clk or negedge rst_n)
    if (!rst_n) hit <= 1'b0;
    else        hit <= (state == S3) && din;
endmodule
