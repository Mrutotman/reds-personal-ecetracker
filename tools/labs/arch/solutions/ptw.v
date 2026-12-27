// Lab 6: the page table walker of RISC-V Sv32. It translates a virtual address into a physical address.
// The memory answers one clock after req: rdata is the word at address addr.
module ptw(input clk, rst, start, input [31:0] va, input [21:0] root, input write,
           output reg req, output reg [33:0] addr, input [31:0] rdata,
           output reg done, fault, output reg [33:0] pa);
  // PTE: bits 31..20 PPN1, 19..10 PPN0, 7 D, 6 A, 5 G, 4 U, 3 X, 2 W, 1 R, 0 V
  localparam IDLE = 0, WAIT1 = 1, READ1 = 2, WAIT0 = 3, READ0 = 4;
  reg [2:0] st;
  wire v = rdata[0], r = rdata[1], w = rdata[2], x = rdata[3];
  wire leaf = r | x, bad = !v | (!r & w), deny = write & !w;
  always @(posedge clk)
    if (rst) begin st <= IDLE; req <= 0; done <= 0; fault <= 0; end
    else begin
      req <= 0; done <= 0;
      case (st)
        IDLE: if (start) begin addr <= {root, va[31:22], 2'b00}; req <= 1; fault <= 0; st <= WAIT1; end
        WAIT1: st <= READ1;
        READ1:
          if (bad) begin fault <= 1; done <= 1; st <= IDLE; end
          else if (leaf) begin                       // a large page with 4 MiB
            fault <= deny | (rdata[19:10] != 0); pa <= {rdata[31:20], va[21:0]}; done <= 1; st <= IDLE;
          end else begin addr <= {rdata[31:10], va[21:12], 2'b00}; req <= 1; st <= WAIT0; end
        WAIT0: st <= READ0;
        READ0: begin fault <= bad | !leaf | deny; pa <= {rdata[31:10], va[11:0]}; done <= 1; st <= IDLE; end
      endcase
    end
endmodule
