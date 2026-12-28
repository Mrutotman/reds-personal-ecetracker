// Your processor on a real chip: Lattice iCE40-HX8K (board "iCE40-HX8K Breakout", 12 MHz, 8 LEDs).
// The memory blocks of an FPGA answer one clock later, but your processor wants the answer in the same clock.
// So the processor gets one clock for each eight clocks of the board:
//   0: the memory reads the instruction   1: keep it   2, 3: your ALU computes the address
//   4: the memory reads the data   5: keep it   6: the memory writes   7: the processor goes on
module top(input clk, output [7:0] led);
  reg [2:0] step = 0; reg cclk = 0; reg [3:0] start = 0; wire rst = !start[3]; always @(posedge clk) begin step <= step + 1; cclk <= step == 7; if (step == 3 && rst) start <= start + 1; end
  reg [31:0] m [0:1023]; reg [31:0] q, ins = 32'h13, rdata = 0; initial $readmemh("leds.hex", m);
  wire [31:0] pc, addr, wdata; wire [3:0] we; wire io = addr[31]; wire [9:0] a = step < 2 ? pc[11:2] : addr[11:2]; wire w = step == 6 && !rst && !io;
  always @(posedge clk) begin
    if (w && we[0]) m[a][7:0] <= wdata[7:0]; if (w && we[1]) m[a][15:8] <= wdata[15:8]; if (w && we[2]) m[a][23:16] <= wdata[23:16]; if (w && we[3]) m[a][31:24] <= wdata[31:24];
    q <= m[a]; if (step == 1) ins <= q; if (step == 5) rdata <= q;
  end
  cpu u(cclk, rst, pc, ins, addr, wdata, we, rdata);
  reg [7:0] l = 0; always @(posedge clk) if (step == 6 && !rst && io && we != 0) l <= wdata[7:0]; assign led = l;
endmodule
