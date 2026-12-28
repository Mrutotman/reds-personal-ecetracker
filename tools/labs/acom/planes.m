% Real airplanes. planes.bin: 0.18 s of 1090 MHz from an RTL-SDR stick, 2 million samples each second, 8-bit I and Q.
% Every plane sends its name, place, height and speed. One bit is 1 us long: 2 samples.
% A message: 8 us of preamble (pulses at the samples 0, 2, 7 and 9), then 112 bits.
% Bit 1 = first half high, bit 0 = second half high (pulse position modulation).
1;
function r = crc_ok(b)
  G = bitget(33551369, 25:-1:1);                      % 1111111111111010000001001
  for k = 1:88, if b(k), b(k:k+24) = xor(b(k:k+24), G); end, end
  r = ! any(b(89:112));
end
num = @(b, a, c) sum(b(a:c) .* 2 .^ (c-a:-1:0));      % bits a to c as a number
f = fopen("real/planes.bin"); d = fread(f, Inf, "uint8") - 127.5; fclose(f);
I = d(1:2:end); Q = d(2:2:end); n = numel(I) - 240; i = (1:n)';

% --- your work 1: the size of each sample, from I and Q
m = abs(I);                          % TODO: this uses only I

% --- your work 2: where can a message start? The four pulses must be larger than the gaps between them.
hi = min([m(i), m(i+2), m(i+7), m(i+9)], [], 2);
lo = m(i+1);                         % TODO: look at all gaps: 1, 3, 4, 5, 6 and 8
start = find(hi > lo); printf("%d places look like a preamble\n", numel(start));

T = []; name = ""; last = 0;
for s = start'
  if s < last, continue, end
  % --- your work 3: 112 bits. Bit k has the samples s+16+2(k-1) and the next one.
  k = 0:111;
  b = (m(s + 16 + 2*k) > 20)';                 % TODO: compare the two halves of the bit
  if num(b, 1, 5) != 17 || ! crc_ok(b), continue, end  % 17 = ADS-B. The CRC finds each wrong bit.
  last = s + 240; tc = num(b, 33, 37); t = s / 2000; id = num(b, 9, 32); alt = NaN; v = NaN; w = NaN;
  if tc >= 1 && tc <= 4
    c = "#ABCDEFGHIJKLMNOPQRSTUVWXYZ##### ###############0123456789######"; name = "";
    for q = 0:7, name(end + 1) = c(num(b, 41 + 6*q, 46 + 6*q) + 1); end
  elseif tc >= 9 && tc <= 18
    a = num(b, 41, 52); alt = 25 * (floor(a / 32) * 16 + mod(a, 16)) - 1000;
    P(b(54) + 1, :) = [num(b, 55, 71), num(b, 72, 88)] / 131072;   % even and odd position
  elseif tc == 19
    x = (1 - 2*b(46)) * (num(b, 47, 56) - 1); y = (1 - 2*b(57)) * (num(b, 58, 67) - 1); v = hypot(x, y); w = mod(atan2d(x, y), 360);
  end
  T(end + 1, :) = [t, id, alt, v, w];
end
if isempty(T), printf("%d places look like a start, but no message has a good CRC.\n", numel(start)); exit, end
if ! exist("P") || rows(P) < 2 || ! all(P(:, 1)), P = nan(2); end
j = floor(59 * P(1, 1) - 60 * P(2, 1) + .5); la = 6 * (mod(j, 60) + P(1, 1));                  % CPR: two rough places give one exact place
nl = floor(2*pi / acos(1 - (1 - cos(pi/30)) / cosd(la)^2)); q = floor(P(1, 2) * (nl - 1) - P(2, 2) * nl + .5); lo_ = 360 / nl * (mod(q, nl) + P(1, 2));
A = T(! isnan(T(:, 3)), [1 3]); V = T(! isnan(T(:, 4)), [1 4 5]);
printf("%d messages with a good CRC, from %d plane(s)\n", rows(T), numel(unique(T(:, 2))));
printf("plane %06X, flight %s, near %.2f N %.2f E\n", T(1, 2), strtrim(name), la, lo_);
printf("height %d ft at %.0f ms, %d ft at %.0f ms. Speed %.0f knots, direction %.0f degrees\n", A(1, 2), A(1, 1), A(end, 2), A(end, 1), V(1, 2), V(1, 3));
if rows(T) >= 100, printf("CODE %d\n", 4000 + mod(sum(double(strtrim(name))) * 7 + A(end, 2) / 25, 5000)); else, printf("Some messages are missing: a good receiver finds more than 100.\n"); end
