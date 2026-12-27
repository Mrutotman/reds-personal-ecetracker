% QPSK and 16-QAM: bit error rate against theory. Runs in GNU Octave or MATLAB.
% Start it with:  octave --no-gui ber.m
1;                                  % this file is a script, not a function
rand("seed", 1); randn("seed", 1);  % the same numbers in each run
function p = q_(x)
  p = 0.5 * erfc(x / sqrt(2));
end
EbN0 = 0:2:12;
nBits = 400000;
for M = [4 16]
  k = log2(M);                      % bits in a symbol
  m = k / 2;                        % bits on one axis
  for g = EbN0
    b = rand(nBits / m, m) > 0.5;   % one row for one axis value
    if M == 4
      a = 2 * b(:, 1) - 1;                          % 0 -> -1, 1 -> +1
      scale = sqrt(2);
    else
      a = (2 * b(:, 1) - 1) .* (3 - 2 * b(:, 2));   % Gray: 00 01 11 10
      scale = sqrt(10);
    end
    N0 = 1 / (k * 10^(g / 10));     % symbol energy is 1
    r = a / scale + sqrt(N0 / 2) * randn(size(a));
    r = r * scale;
    d = r > 0;
    if M == 16
      d = [d, abs(r) < 2];
    end
    ber = mean(d(:) != b(:));
    th = 4 / k * (1 - 1 / sqrt(M)) * q_(sqrt(3 * k / (M - 1) * 10^(g / 10)));
    printf("M = %2d   Eb/N0 = %2d dB   measured %.2e   theory %.2e\n", M, g, ber, th);
  end
end
