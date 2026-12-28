// The computer around your processor: 256 KB of memory, a screen of 160 x 120 points, 8 LEDs, 6 keys, a text output.
//   00000000 to 0003ffff  memory. The screen is at 00038000: one byte for each point, RRRGGGBB
//   80000000 text (write)   80000004 picture is ready (write)   80000008 keys (read)   8000000c clock (read)   80000010 LEDs (write)
module soc(input clk, rst, input [31:0] keys, output [31:0] ins, output [31:0] pc, output reg [7:0] leds, output reg tx, output reg [7:0] ch, output reg frame, output reg [31:0] n);
  wire [31:0] addr, wd; wire [3:0] we; reg [31:0] m [0:65535] /*verilator public_flat*/; wire io = addr[31];
  wire [31:0] rd = !io ? m[addr[17:2]] : addr[4:2] == 2 ? keys : n;
  assign ins = m[pc[17:2]];
  cpu u(clk, rst, pc, ins, addr, wd, we, rd);
  always @(posedge clk) begin
    tx <= 0; frame <= 0; n <= rst ? 0 : n + 1; if (rst) leds <= 0;
    if (!rst && !io) begin if (we[0]) m[addr[17:2]][7:0] <= wd[7:0]; if (we[1]) m[addr[17:2]][15:8] <= wd[15:8]; if (we[2]) m[addr[17:2]][23:16] <= wd[23:16]; if (we[3]) m[addr[17:2]][31:24] <= wd[31:24]; end
    if (!rst && io && we != 0) case (addr[4:2]) 0: begin tx <= 1; ch <= wd[7:0]; end 1: frame <= 1; 4: leds <= wd[7:0]; default: ; endcase
  end
endmodule
