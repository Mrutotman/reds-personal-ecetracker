// Final project: a RISC-V processor (RV32I) that does one instruction in each clock.
// Use your alu.v from lab 3. This start can do only addi, add and the other register operations.
module cpu(input clk, rst, output reg [31:0] pc, input [31:0] ins,
           output [31:0] addr, output reg [31:0] wdata, output reg [3:0] we, input [31:0] rdata);
  // memory: rdata is the whole word at address addr (the two low bits are ignored).
  // we has one bit for each byte of the word: 0001 = bits 7..0, 1000 = bits 31..24.
  reg [31:0] x [0:31]; integer i;
  wire [6:0] opc = ins[6:0]; wire [2:0] f3 = ins[14:12]; wire [4:0] rd = ins[11:7], rs1 = ins[19:15], rs2 = ins[24:20];
  wire [31:0] a = rs1 == 0 ? 0 : x[rs1], b = rs2 == 0 ? 0 : x[rs2];
  wire [31:0] immI = {{20{ins[31]}}, ins[31:20]};
  // step 3: immS, immB, immU, immJ
  localparam LUI = 7'h37, AUIPC = 7'h17, JAL = 7'h6f, JALR = 7'h67, BRANCH = 7'h63, LOAD = 7'h03, STORE = 7'h23, OPIMM = 7'h13, OP = 7'h33;
  wire [31:0] opb = opc == OP ? b : immI;                   // second input of the ALU
  wire [3:0] aop = opc == OP ? {ins[30], f3} : {1'b0, f3};  // operation. What is wrong for srai?
  wire [31:0] y; wire z, lt, ltu;
  alu u(a, opb, aop, y, z, lt, ltu);
  assign addr = y;
  reg [31:0] wb, next; reg wr;
  always @* begin
    wdata = b; we = 4'b0000;
    wr = opc == OPIMM || opc == OP;                         // which instructions write a register?
    wb = y;                                                 // what do they write?
    next = pc + 4;                                          // where is the next instruction?
  end
  always @(posedge clk)
    if (rst) begin pc <= 0; for (i = 0; i < 32; i = i + 1) x[i] <= 0; x[2] <= 32'h3f00; end
    else begin pc <= next; if (wr && rd != 0) x[rd] <= wb; end
endmodule
