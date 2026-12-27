% Lab 4: signal and interference in a mobile network with 19 sites.  octave cells.m
% The file draws a map. Your work: three lines between the lines ====
1;
R = 0.5;                                  % radius of a cell in km
B = [0 0]; a = (0:5)' * pi / 3 + pi / 6;  % 19 sites: one, six, twelve
B = [B; sqrt(3) * R * [cos(a) sin(a)]; 2 * sqrt(3) * R * [cos(a) sin(a)]; 3 * R * [cos(a + pi / 6) sin(a + pi / 6)]];
group = [0 1 2 1 2 1 2 1 2 1 2 1 2 0 0 0 0 0 0]';     % frequency group for reuse 3
[X, Y] = meshgrid(linspace(-R, R, 201)); in = abs(X) < R * sqrt(3) / 2 & abs(Y) + abs(X) / sqrt(3) < R; x = X(in); y = Y(in);
P = 43 + 15 - 3;                          % EIRP in dBm: 20 W, antenna 15 dBi, cable 3 dB
Bw = 10e6; NF = 9;                        % bandwidth in Hz, noise figure of the phone in dB
d = max(0.02, sqrt((x - B(:,1)').^2 + (y - B(:,2)').^2));   % distance: one row for each place, one column for each site

function s = sinr(rx, noise, use)         % rx in dBm: places x sites. use: which sites have our frequency
  w = 10 .^ (rx / 10); n = 10 ^ (noise / 10);
  own = w(:, 1);                          % the place is in cell 1
  % ================= your work =================
  other = 0;                              % sum of all other sites with our frequency
  s = 10 * log10(own / n);                % SINR in dB: add the interference
endfunction
L = 0 * d + 120;                          % path loss in dB, d in km: 128.1 + 37.6 log d
N = -174;                                 % noise in dBm: bandwidth and noise figure are missing
% =============================================
rx = P - L; s1 = sinr(rx, N, ones(19, 1)); s3 = sinr(rx, N, group == 0);
bits = @(s) min(5.5, 0.75 * log2(1 + 10 .^ (s / 10)));  % bit/s for each Hz
edge = @(s) sort(s)(round(0.05 * numel(s)));
printf("reuse 1: median %.1f dB, edge %.1f dB, %.2f bit/s/Hz\n", median(s1), edge(s1), mean(bits(s1)));
printf("reuse 3: median %.1f dB, edge %.1f dB, %.2f bit/s/Hz\n", median(s3), edge(s3), mean(bits(s3)) / 3);
if abs(median(s1) - 5.6148) < .05 && abs(edge(s3) - 10.5464) < .05, printf("CODE 6157\n"); else printf("not right yet\n"); end
if ! isempty(getenv("DISPLAY")) || ispc, Z = nan(size(X)); Z(in) = s1; imagesc(Z); axis xy equal; colorbar; title("SINR in dB, reuse 1"); pause; end
