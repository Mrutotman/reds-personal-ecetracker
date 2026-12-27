% Lab 5: a satellite sends a tone at 437.000 MHz and flies over you. The recording pass.iq has 300 s.
%   octave pass.m         (make pass.iq first:  python3 make_iq.py)
fs = 24000; f0 = 437e6; c = 2.998e8; v = 7500;
fid = fopen("pass.iq", "r"); raw = fread(fid, [2 Inf], "float32=>single"); fclose(fid); x = raw(1, :) + 1i * raw(2, :); clear raw
T = floor(numel(x) / fs); f = zeros(1, T);
w = 0.5 - 0.5 * cos(2 * pi * (0:fs - 1) / fs);
for k = 1:T
  s = x((k - 1) * fs + 1 : k * fs) .* w;      % one second
  % ================= your work 1 =================
  S = abs(fftshift(fft(s, fs)));              % spectrum: 24000 lines with a distance of 1 Hz
  [~, i] = max(S); f(k) = i - 1 - fs / 2;     % frequency of the strongest line in Hz, from -12000 to 11999
  % ===============================================
end
t = (1:T) - 0.5;
% ================= your work 2 =================
near = abs(f) < 1500;                         % only the straight part
p = polyfit(t(near), f(near), 1);             % f = p(1) t + p(2)
t0 = -p(2) / p(1);                            % time of the nearest point: frequency error = 0
dmin = f0 * v ^ 2 / (c * abs(p(1))) / 1000;   % nearest distance in km
% ===============================================
printf("largest shift %.0f Hz, slope %.1f Hz/s, nearest point at %.1f s, distance %.0f km\n", max(abs(f)), p(1), t0, dmin);
if abs(t0 - 140) < 1.5 && abs(dmin - 640) < 25, printf("CODE 9035\n"); else printf("not right yet\n"); end
if ! isempty(getenv("DISPLAY")) || ispc, plot(t, f, "."); grid on; xlabel("s"); ylabel("Doppler shift in Hz"); pause; end
