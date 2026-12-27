% Lab 5: tune a PI controller for a heater with dead time.  Start with:  octave pid.m
% ---------- part A: the step test ----------
f = fopen("step.csv"); D = textscan(f, "%f %f %f", "Delimiter", ",", "HeaderLines", 1); fclose(f);
t = D{1}; u = D{2}; y = D{3};               % s, %, degrees C. The output went from 40 to 50 % at t = 60 s
plot(t, y); grid on; xlabel("s"); ylabel("degrees C");
y0 = mean(y(t < 60)); y1 = mean(y(t > 500));
printf("start %.2f, end %.2f degrees C\n", y0, y1);
% TODO: gain K (degrees C for each %), and the times when 28.3 % and 63.2 % of the change are reached.
%       T = 1.5 (t63 - t28),  L = t63 - 60 - T     (interp1 or the plot helps)

% ---------- part B: your settings ----------
Kp = 1.0;      % TODO: % for each degree C
Ti = 1000;     % TODO: s

% ---------- part C: the test loop, do not change ----------
function [y, u] = loop(Kp, Ti, K, T, L, load)
  dt = 1; n = 1500; y = zeros(1, n); u = zeros(1, n); s = 0; x = 0; d = round(L / dt);
  for k = 2:n
    r = 10; e = r - y(k - 1);
    v = Kp * e + s; u(k) = min(60, max(-40, v));              % limits of the valve
    if v == u(k), s = s + Kp / Ti * e * dt; end               % no windup
    w = 0; if k > d, w = u(k - d); end
    if k > 900, w = w + load; end                             % disturbance at 900 s
    x = x + dt / T * (K * w - x); y(k) = x;
  end
end
ok = true;
for c = [1 1.3; 1 0.8]'                                       % the real plant is never exactly the model
  [y, u] = loop(Kp, Ti, 0.8 * c(1), 90, 20 * c(2), -10);
  over = (max(y(1:899)) - 10) * 10;                           % % of the step
  out = find(abs(y(1:899) - 10) > 0.5); ts = out(end);
  dip = 10 - min(y(900:end)); back = find(abs(y(900:end) - 10) > 0.5); tb = 0; if numel(back), tb = back(end); end
  printf("dead time x %.1f: overshoot %.1f %%, settled after %d s, disturbance %.2f degrees, back after %d s\n", c(2), over, ts, dip, tb);
  ok = ok && over < 15 && ts < 250 && tb < 230 && tb > 0;
end
if ok, disp("All requirements met.  CODE 5561"), else, disp("Not yet: overshoot < 15 %, settled < 250 s, back < 230 s, for both dead times"), end
