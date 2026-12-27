// Test of lab 6:  iverilog -o t ptw.v ptw_tb.v  and then  vvp t
`timescale 1ns/1ps
module tb;
  reg clk = 0, rst = 1, start = 0, wr = 0; reg [31:0] va = 0, rd = 0; wire req, done, fault; wire [33:0] addr, pa; integer n, reads = 0, good = 0; always #5 clk = ~clk;
  ptw u(clk, rst, start, va, 22'h00080, wr, req, addr, rd, done, fault, pa);
  reg [31:0] m [0:4095];                              // tables from 0x80000 to 0x83fff
  always @(posedge clk) if (req) begin reads = reads + 1; rd <= addr[33:14] == 20'h00020 ? m[addr[13:2]] : 32'h0; end
  task t(input [8*34:1] name, input [31:0] v, input w, input f, input [33:0] p, input integer rn); begin
    @(negedge clk); va = v; wr = w; reads = 0; start = 1; @(negedge clk); start = 0; n = 0; while (done !== 1 && n < 30) begin @(negedge clk); n = n + 1; end
    if (done === 1 && fault === f && (f || pa === p) && reads == rn) begin good = good + 1; $display("ok    %s %h -> %s", name, v, f ? "page fault" : "address"); end
    else $display("wrong %s %h: done %b fault %b pa %h reads %0d, right is fault %b pa %h reads %0d", name, v, done, fault, pa, reads, f, p, rn);
  end endtask
  integer i; initial begin
    for (i = 0; i < 4096; i = i + 1) m[i] = 0;
    m[1] = (22'h00081 << 10) | 1; m[2] = (22'h00082 << 10) | 1; m[768] = (22'h00083 << 10) | 1;       // pointers
    m[512] = (22'h00400 << 10) | 8'hcf; m[513] = (22'h00401 << 10) | 8'hcf; m[5] = (22'h00081 << 10) | 5;   // large page, large page with a bad address, bad entry
    m[1024 + 0] = (22'h12345 << 10) | 8'hc7; m[1024 + 3] = (22'h3abcd << 10) | 8'h43; m[1024 + 1023] = (22'h00007 << 10) | 8'hcb; m[1024 + 5] = (22'h00099 << 10) | 1; m[1024 + 6] = 32'h7;
    m[2048 + 8] = (22'h00555 << 10) | 8'hc6; m[3072 + 1] = (22'h00321 << 10) | 8'hc7; repeat (3) @(negedge clk); rst = 0;
    t("normal page, read", 32'h00400123, 0, 0, 34'h12345123, 2); t("normal page, write", 32'h00400ffc, 1, 0, 34'h12345ffc, 2); t("read-only page, read", 32'h00403004, 0, 0, 34'h3abcd004, 2); t("read-only page, write", 32'h00403004, 1, 1, 0, 2);
    t("last page of the table", 32'h007ff800, 0, 0, 34'h00007800, 2); t("entry without V, level 1", 32'h00c00000, 0, 1, 0, 1); t("entry without V, level 0", 32'h00401000, 0, 1, 0, 2); t("V is missing, but R and W are set", 32'h00808010, 0, 1, 0, 2);
    t("large page", 32'h80123456, 1, 0, 34'h00523456, 1); t("large page, not aligned", 32'h80400000, 0, 1, 0, 1); t("W without R", 32'h01400000, 0, 1, 0, 1); t("pointer in level 0", 32'h00405000, 0, 1, 0, 2); t("high address", 32'hc0001abc, 0, 0, 34'h00321abc, 2);
    if (good == 13) $display("CODE 6934"); else $display("%0d of 13 are right", good); $finish;
  end
endmodule
