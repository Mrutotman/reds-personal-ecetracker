% Lab 2: measure a digital TV signal, as a field meter does it.   octave mer.m     (first: python3 make_tv.py)
N = 2048; G = 256; K = 1405; fs = 512e6 / 63;          % FFT, guard, carriers, sample rate
fid = fopen("tv.iq", "r"); raw = fread(fid, [2 Inf], "float32"); fclose(fid); x = raw(1, :) + 1i * raw(2, :); M = floor(numel(x) / (N + G)); k = 0:K - 1;
s = ones(1, 11); P = zeros(1, K); for i = 1:K, P(i) = s(11); b = xor(s(11), s(9)); s = [b s(1:10)]; end
P = (1 - 2 * P) * 4 / 3;                               % the known values of the pilots
Y = zeros(M, K); H = zeros(M, K);
for n = 1:M
  z = x((n - 1) * (N + G) + (1:N + G));                % one symbol: guard interval (256), then 2048 samples
  % ================= your work 1: throw the guard interval away =================
  u = z(1:N);                                          % wrong: these are not the right 2048 samples
  % ==============================================================================
  F = fft(u) / N * sqrt(K); Y(n, :) = F(mod(k - 702, N) + 1);
end
for n = 1:M                                            % pilots: every 12th carrier, 3 further in each symbol. Four symbols together: every 3rd carrier
  hp = nan(1, K); for m = max(1, n - 3):n, q = find(mod(k, 12) == 3 * mod(m - 1, 4)); hp(q) = Y(m, q) ./ P(q); end
  hp(K) = Y(n, K) / P(K); q = find(! isnan(hp));
  % ================= your work 2: the channel between the pilots =================
  H(n, :) = mean(hp(q));                                % too simple: one value for all carriers. You have hp at the carriers k(q)
  % ===============================================================================
end
C = Y ./ H; C = C(5:end, :);                           % corrected symbols
lv = (-7:2:7) / sqrt(42); near = @(v) lv(max(1, min(8, round((v * sqrt(42) + 7) / 2) + 1)));
E = 0; S = 0; for n = 1:rows(C), d = find(mod(k, 12) != 3 * mod(n + 3, 4) & k < K - 1); c = C(n, d); D = near(real(c)) + 1i * near(imag(c));
  % ================= your work 3: S = power of the ideal points D, E = power of the errors =================
  S += 1; E += 1;
  % ==========================================================================================================
end
mer = 10 * log10(S / E); h = abs(ifft(mean(H(5:end, 1:3:end)))); [~, i] = max(h(6:200)); echo_us = (i + 4) / (numel(1:3:K) * 3 * fs / N) * 1e6;
printf("MER %.1f dB, echo after %.1f us\n", mer, echo_us);
if abs(mer - 24.1) < 0.6, printf("CODE 3140\n"); else printf("not right yet\n"); end
if ! isempty(getenv("DISPLAY")) || ispc, subplot(1,2,1); plot(C(10:20, :)(:), "."); axis([-1.5 1.5 -1.5 1.5]); axis square; title("64-QAM"); subplot(1,2,2); plot(k, 20 * log10(abs(H(10, :)))); xlabel("carrier"); ylabel("dB"); title("channel"); pause; end
