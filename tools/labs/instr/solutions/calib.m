f = fopen("calib.csv"); D = textscan(f, "%s %f %f", "Delimiter", ",", "HeaderLines", 1); fclose(f);
dir = D{1}; p = D{2}; i = D{3};
ideal = 4 + 16 * p / 10;
err = (i - ideal) / 16 * 100;
[m, k] = max(abs(err)); printf("largest error %.2f %% at %.0f bar\n", err(k), p(k));
c = polyfit(p, i, 1); printf("gain %.4f mA/bar, zero %.3f mA\n", c(1), c(2));
printf("non-linearity %.2f %%\n", max(abs(i - polyval(c, p))) / 16 * 100);
up = strcmp(dir, "up"); h = [];
for q = 0:2:8
  h(end + 1) = i(!up & p == q) - i(up & p == q);
end
printf("hysteresis %.2f %%\n", max(abs(h)) / 16 * 100);
printf("12.80 mA = %.3f bar\n", (12.80 - c(2)) / c(1));
