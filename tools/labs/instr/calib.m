% Lab 1: calibration of a pressure transmitter, 0 to 10 bar = 4 to 20 mA
% Start with:  octave calib.m      (or open it in the Octave window and press F5)
f = fopen("calib.csv"); D = textscan(f, "%s %f %f", "Delimiter", ",", "HeaderLines", 1); fclose(f);
dir = D{1}; p = D{2}; i = D{3};            % reference in bar, output in mA

ideal = 4 + 16 * p / 10;                    % what a perfect transmitter gives
err = (i - ideal) / 16 * 100;               % error in % of span
printf("p = %4.1f bar  %-4s  %.3f mA   error %+.2f %%\n", [num2cell(p) dir num2cell(i) num2cell(err)]'{:});

% TODO 1: the largest error (absolute value) in % of span
% TODO 2: the best straight line through all points: c = polyfit(...), gain in mA/bar, zero in mA
% TODO 3: the largest distance from this line in % of span (non-linearity)
% TODO 4: hysteresis: the largest difference between "down" and "up" at the same pressure, in % of span
% TODO 5: pressure from the current with your line: the PLC reads 12.80 mA. How many bar?

plot(p, err, "o"); grid on; xlabel("reference pressure in bar"); ylabel("error in % of span");
