// Lab 8 - stuck-at faults in a small circuit (6 NAND gates, 11 nets, 22 faults)
// Put your test vectors in the task "vectors". Goal: 100% coverage with few vectors.
module c17 (input [4:0] in, input [3:0] net, input sa, input on, output [1:0] out);
  wire [10:0] n; wire [10:0] raw;
  assign raw[4:0] = in;                 // nets 0 to 4 are the inputs a b c d e
  assign raw[5]   = ~(n[0] & n[2]);
  assign raw[6]   = ~(n[2] & n[3]);
  assign raw[7]   = ~(n[1] & n[6]);
  assign raw[8]   = ~(n[6] & n[4]);
  assign raw[9]   = ~(n[5] & n[7]);     // output 0
  assign raw[10]  = ~(n[7] & n[8]);     // output 1
  genvar g; generate for (g = 0; g < 11; g = g + 1) begin : inj
    assign n[g] = (on && net == g) ? sa : raw[g];
  end endgenerate
  assign out = {n[10], n[9]};
endmodule

module tb;
  reg [4:0] v; reg [3:0] net = 0; reg sa = 0; wire [1:0] good, bad;
  reg [21:0] found = 0; integer f, count = 0, cov = 0;
  c17 g (.in(v), .net(4'd0), .sa(1'b0), .on(1'b0), .out(good));
  c17 b (.in(v), .net(net), .sa(sa), .on(1'b1), .out(bad));

  task apply(input [4:0] x);            // bits: e d c b a
    begin
      v = x; count = count + 1;
      for (f = 0; f < 22; f = f + 1) begin
        net = f / 2; sa = f % 2; #1;
        if (good !== bad) found[f] = 1;
      end
    end
  endtask

  task vectors;
    begin
      apply(5'b00000);
      apply(5'b11111);
      // TODO: add your own vectors here
    end
  endtask

  initial begin
    vectors;
    for (f = 0; f < 22; f = f + 1)
      if (found[f]) cov = cov + 1;
      else $display("not found: net %0d stuck at %0d", f / 2, f % 2);
    $display("vectors %0d, coverage %0d of 22", count, cov);
    $finish;
  end
endmodule
