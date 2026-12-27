`timescale 1ns/1ps
module tb;
  reg [7:0] a, b; reg [2:0] op; wire [7:0] y; wire zero, carry, ovf;
  integer i, k, err = 0, sum = 0, seed = 11, bad [0:7]; integer sa, sb, r;
  reg [7:0] ey; reg ec, eo, ez;
  alu dut (.a(a), .b(b), .op(op), .y(y), .zero(zero), .carry(carry), .ovf(ovf));
  initial begin
    for (k = 0; k < 8; k = k + 1) bad[k] = 0;
    for (i = 0; i < 4000; i = i + 1) begin
      a = $random(seed); b = $random(seed); op = i % 8; if (i % 40 < 8) b = a;
      #1; sa = $signed(a); sb = $signed(b); ec = 0; eo = 0;
      case (op)
        0: begin r = a + b; ey = r; ec = r > 255; eo = (sa + sb > 127) || (sa + sb < -128); end
        1: begin r = a - b; ey = r; ec = a >= b; eo = (sa - sb > 127) || (sa - sb < -128); end
        2: ey = a & b;
        3: ey = a | b;
        4: ey = a ^ b;
        5: ey = a << b[2:0];
        6: ey = a >> b[2:0];
        7: ey = sa < sb;
      endcase
      ez = ey == 0;
      if ({y, zero, carry, ovf} !== {ey, ez, ec, eo}) begin
        if (bad[op] == 0) $display("op %b a=%h b=%h: y=%h z=%b c=%b v=%b, expected y=%h z=%b c=%b v=%b", op, a, b, y, zero, carry, ovf, ey, ez, ec, eo);
        bad[op] = bad[op] + 1; err = err + 1;
      end
      sum = (sum * 33 + y + zero * 256 + carry * 512 + ovf * 1024) % 99991;
    end
    for (k = 0; k < 8; k = k + 1) $display("op %b: %s", k[2:0], bad[k] == 0 ? "ok" : "wrong");
    if (err == 0) $display("PASS: 4000 tests. CODE %0d", sum); else $display("FAIL: %0d errors", err);
    $finish;
  end
endmodule
