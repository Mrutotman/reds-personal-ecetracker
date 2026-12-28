% Final project: electricity for an island village, hour by hour for one year.   octave village.m
% village.csv: load, output of 1 kWp of solar modules, output of one wind turbine with 10 kW
D = dlmread("village.csv", ",", 1, 0); load_ = D(:,2)'; pv1 = D(:,3)'; w1 = D(:,4)';
% ================= your work 1: the sizes =================
PV = 80;                                  % kWp
NW = 1;                                   % number of wind turbines
CAP = 175;                                % usable battery in kWh
% ==========================================================
G = 35; e = 0.95;                         % diesel generator in kW, efficiency of charging and of discharging
soc = CAP / 2; n = numel(load_); fuel = 0; hours = 0; miss = 0; waste = 0; S = zeros(1, n); Dg = zeros(1, n);
for i = 1:n
  net = PV * pv1(i) + NW * w1(i) - load_(i);          % more than 0: too much. Less than 0: something is missing
  gen = 0;                                            % diesel in this hour in kW
  % ================= your work 2: the control =================
  if net < 0
    fromBattery = min(-net, soc * e);
    soc -= fromBattery / e; net += fromBattery;       % first the battery
    if net < -1e-9                                    % then the diesel: at least 30% of its power
      gen = min(G, max(-net, 0.3 * G)); net += gen;
    end
  end
  if net > 0
    charge = min(net, (CAP - soc) / e);               % what is too much, goes into the battery
    soc += charge * e; net -= charge;
  end
  % ============================================================
  if soc < -1e-6 || soc > CAP + 1e-6, error("the battery is below 0 or above CAP: check your control"); end
  if gen > 0 && (gen < 0.3 * G - 1e-9 || gen > G), error("the diesel runs with 30%% to 100%% of its power, or not at all"); end
  miss += max(0, -net); waste += max(0, net); fuel += gen; hours += gen > 0; S(i) = soc; Dg(i) = gen;
end
crf = @(y) 0.08 * 1.08 ^ y / (1.08 ^ y - 1);          % 8% interest
year = PV * 42e3 * (crf(25) + 0.015) + NW * 6.5e5 * (crf(20) + 0.03) + CAP / 0.8 * 13e3 * (crf(12) + 0.01) + 6e5 * crf(15) + fuel * 26 + hours * 60;
cost = year / sum(load_); ren = 100 * (1 - fuel / sum(load_));
bal = sum(PV * pv1 + NW * w1 + Dg) - sum(load_) - waste + miss - (soc - CAP / 2);        % what is lost in the battery
printf("cost %.2f pesos/kWh, renewable %.1f%%, diesel %.0f kWh in %d hours, thrown away %.0f kWh, missing %.1f kWh\n", cost, ren, fuel, hours, waste, miss);
if bal < -1, error("your control makes energy from nothing"); end
if miss < 0.5 && ren >= 85 && cost <= 10.50, printf("CODE 9408\n"); else printf("rules: nothing missing, renewable 85%% or more, at most 10.50 pesos/kWh\n"); end
if ! isempty(getenv("DISPLAY")) || ispc, k = 24 * 200 + (1:24 * 14); subplot(2,1,1); plot(k / 24, load_(k), k / 24, PV * pv1(k), k / 24, NW * w1(k), k / 24, Dg(k)); legend("load", "solar", "wind", "diesel"); subplot(2,1,2); plot(k / 24, S(k)); ylabel("battery kWh"); xlabel("day"); pause; end
