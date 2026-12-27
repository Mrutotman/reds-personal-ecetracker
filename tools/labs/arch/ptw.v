// Lab 6: the page table walker of RISC-V Sv32. It translates a virtual address into a physical address.
// The memory answers one clock after req: rdata is the word at address addr.
module ptw(input clk, rst, start, input [31:0] va, input [21:0] root, input write,
           output reg req, output reg [33:0] addr, input [31:0] rdata,
           output reg done, fault, output reg [33:0] pa);
  // PTE: bits 31..20 PPN1, 19..10 PPN0, 7 D, 6 A, 5 G, 4 U, 3 X, 2 W, 1 R, 0 V
  localparam IDLE = 0, WAIT1 = 1, READ1 = 2, WAIT0 = 3, READ0 = 4;
  reg [2:0] st;
  always @(posedge clk)
    if (rst) begin st <= IDLE; req <= 0; done <= 0; fault <= 0; end
    else begin
      req <= 0; done <= 0;
      case (st)
        IDLE: if (start) begin
          addr <= {root, va[31:22], 2'b00};          // the entry of level 1
          req <= 1; fault <= 0; st <= WAIT1;
        end
        WAIT1: st <= READ1;                          // the memory works
        READ1: begin
          // your work: is the entry bad (V = 0, or W without R)? Is it a leaf (R or X)?
          // If not, read the entry of level 0.
          done <= 1; st <= IDLE;
        end
        WAIT0: st <= READ0;
        READ0: begin
          // your work: check again, build the physical address
          done <= 1; st <= IDLE;
        end
      endcase
    end
endmodule
