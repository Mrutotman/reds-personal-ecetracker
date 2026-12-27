% Lab 8: is this transmitter allowed? tx.iq has a sample rate of 200 kHz. The channel is 25 kHz wide.
%   octave mask.m
fs = 200e3; B = 25e3;
fid = fopen("tx.iq", "r"); raw = fread(fid, [2 Inf], "float32"); fclose(fid); x = raw(1, :) + 1i * raw(2, :);
n = 2000; w = 0.5 - 0.5 * cos(2 * pi * (0:n - 1) / n); P = zeros(1, n); m = floor(numel(x) / n) * 2 - 1;
for k = 1:m, s = x((k - 1) * n / 2 + (1:n)) .* w; P += abs(fftshift(fft(s))) .^ 2; end
P /= sum(P); f = ((0:n - 1) - n / 2) * fs / n;  % P: power in each line (sum = 1), f in Hz, distance 100 Hz
% ================= your work =================
obw = 0;                                      % 99% bandwidth in Hz: leave 0.5% of the power on each side
aclr = 0;                                     % power in our channel against the stronger neighbor, in dB
% =============================================
printf("99%% bandwidth %.1f kHz, neighbor channel %.1f dB below\n", obw / 1000, aclr);
if abs(obw - 22100) < 300 && abs(aclr - 39.0) < .4, printf("CODE 2849\n"); else printf("not right yet\n"); end
if ! isempty(getenv("DISPLAY")) || ispc, plot(f / 1000, 10 * log10(P / max(P))); grid on; xlabel("kHz"); ylabel("dB"); ylim([-80 5]); pause; end
