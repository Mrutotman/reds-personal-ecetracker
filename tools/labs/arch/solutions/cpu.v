// Final project: a RISC-V processor (RV32I) that does one instruction in each clock.
// Use your alu.v from lab 3.
module cpu(input clk, rst, output reg [31:0] pc, input [31:0] ins,
           output [31:0] addr, output reg [31:0] wdata, output reg [3:0] we, input [31:0] rdata);
  // memory: rdata is the whole word at address addr (the two low bits are ignored).
  // we has one bit for each byte of the word: 0001 = bits 7..0, 1000 = bits 31..24.
  reg [31:0] x [0:31]; integer i;
  wire [6:0] opc = ins[6:0]; wire [2:0] f3 = ins[14:12]; wire [4:0] rd = ins[11:7], rs1 = ins[19:15], rs2 = ins[24:20];
  wire [31:0] a = rs1 == 0 ? 0 : x[rs1], b = rs2 == 0 ? 0 : x[rs2];
  wire [31:0] immI = {{20{ins[31]}}, ins[31:20]}, immS = {{20{ins[31]}}, ins[31:25], ins[11:7]},
    immB = {{19{ins[31]}}, ins[31], ins[7], ins[30:25], ins[11:8], 1'b0}, immU = {ins[31:12], 12'b0},
    immJ = {{11{ins[31]}}, ins[31], ins[19:12], ins[20], ins[30:21], 1'b0};
  localparam LUI = 7'h37, AUIPC = 7'h17, JAL = 7'h6f, JALR = 7'h67, BRANCH = 7'h63, LOAD = 7'h03, STORE = 7'h23, OPIMM = 7'h13, OP = 7'h33;
  wire mem = opc == LOAD || opc == STORE;
  wire [31:0] opb = opc == STORE ? immS : (opc == OP || opc == BRANCH) ? b : immI;
  wire [3:0] aop = mem || opc == JALR ? 4'b0000 : opc == OP ? {ins[30], f3} : {ins[30] && f3 == 3'b101, f3};
  wire [31:0] y; wire z, lt, ltu;
  alu u(a, opb, aop, y, z, lt, ltu);
  assign addr = y;
  wire take = (f3[2:1] == 2'b00 ? a == b : f3[2:1] == 2'b10 ? lt : ltu) ^ f3[0];
  wire [31:0] pc4 = pc + 4, sh = rdata >> {y[1:0], 3'b000};
  reg [31:0] ld, wb, next; reg wr;
  always @* begin
    case (f3) 3'b000: ld = {{24{sh[7]}}, sh[7:0]}; 3'b001: ld = {{16{sh[15]}}, sh[15:0]}; 3'b100: ld = {24'b0, sh[7:0]}; 3'b101: ld = {16'b0, sh[15:0]}; default: ld = rdata; endcase
    wdata = b << {y[1:0], 3'b000};
    we = opc != STORE ? 4'b0000 : (f3[1:0] == 0 ? 4'b0001 : f3[1:0] == 1 ? 4'b0011 : 4'b1111) << y[1:0];
    wr = opc == LUI || opc == AUIPC || opc == JAL || opc == JALR || opc == LOAD || opc == OPIMM || opc == OP;
    wb = opc == LUI ? immU : opc == AUIPC ? pc + immU : (opc == JAL || opc == JALR) ? pc4 : opc == LOAD ? ld : y;
    next = opc == JAL ? pc + immJ : opc == JALR ? {y[31:1], 1'b0} : (opc == BRANCH && take) ? pc + immB : pc4;
  end
  always @(posedge clk)
    if (rst) begin pc <= 0; for (i = 0; i < 32; i = i + 1) x[i] <= 0; x[2] <= 32'h3f00; end
    else begin pc <= next; if (wr && rd != 0) x[rd] <= wb; end
endmodule
