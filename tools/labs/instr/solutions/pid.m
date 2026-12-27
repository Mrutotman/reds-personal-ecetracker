f = fopen("step.csv"); D = textscan(f, "%f %f %f", "Delimiter", ",", "HeaderLines", 1); fclose(f);
t = D{1}; y = D{3}; y0 = mean(y(t < 60)); y1 = mean(y(t > 500)); K = (y1 - y0) / 10;
z = (y - y0) / (y1 - y0); at = @(p) t(find(z >= p, 1) - 1) + 5 * (p - z(find(z >= p, 1) - 1)) / (z(find(z >= p, 1)) - z(find(z >= p, 1) - 1));
T = 1.5 * (at(0.632) - at(0.283)); L = at(0.632) - 60 - T;
printf("K = %.3f, T = %.1f s, L = %.1f s\n", K, T, L);
lambda = 1.0 * L;                          % closed-loop time constant
Kp = T / (K * (lambda + L)), Ti = T
