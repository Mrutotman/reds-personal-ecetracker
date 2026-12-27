% Lab 4: design the blades of a small wind turbine, and compute its power.   octave rotor.m
% It reads polar.txt from XFOIL or QBlade (or polar_example.txt).
R = 2.0; B = 3; rho = 1.18;               % radius in m, number of blades, air
name = "polar.txt"; if ! exist(name, "file"), name = "polar_example.txt"; end
P = dlmread(name, "", 12, 0); P = P(P(:,2) != 0 & P(:,3) > 0, :); al = P(:,1); cl = P(:,2); cd = P(:,3);
TSR = 6;                                  % tip speed ratio of the design
r = linspace(0.15, 0.985, 24) * R;        % places along the blade in m
% ================= your work =================
[~, i] = max(cl ./ cd);                   % the best angle of attack
alpha = al(i); CL = cl(i);
lr = TSR * r / R;                         % speed ratio at the radius r
phi = 2 / 3 * atan(1 ./ lr);              % angle of the wind at the blade, in rad
twist = phi * 180 / pi - alpha;           % pitch of the blade in degrees
chord = 8 * pi * r ./ (B * CL) .* (1 - cos(phi));      % width of the blade in m
% =============================================
chord = min(chord, 0.30);                 % limit near the hub
function Cp = bem(tsr, r, R, B, chord, twist, al, cl, cd)
  a = 0.3 * ones(size(r)); b = zeros(size(r)); s = B * chord ./ (2 * pi * r); x = tsr * r / R;
  for k = 1:300
    p = atan2(1 - a, x .* (1 + b)); q = p * 180 / pi - twist; L = interp1(al, cl, q, "linear", "extrap"); D = interp1(al, cd, q, "linear", "extrap");
    o = q > max(al) | q < min(al); L(o) = 1.1 * sin(2 * p(o)) .* sign(q(o)); D(o) = 0.1 + 1.2 * sin(p(o)) .^ 2;
    F = 2 / pi * acos(min(1, exp(-B / 2 * (R - r) ./ (r .* max(sin(p), 1e-3))))); F = max(F, 0.05);
    n = L .* cos(p) + D .* sin(p); t = L .* sin(p) - D .* cos(p);
    K = 4 * F .* sin(p) .^ 2 ./ max(s .* n, 1e-6); a2 = 1 ./ (K + 1); g = a2 > 0.2; a2(g) = 0.5 * (2 + K(g) * 0.6 - sqrt((K(g) * 0.6 + 2) .^ 2 + 4 * (K(g) * 0.04 - 1)));
    b2 = 1 ./ (4 * F .* sin(p) .* cos(p) ./ (s .* t + 1e-9) - 1); b2 = max(-0.5, min(b2, 1)); a = 0.8 * a + 0.2 * max(-0.2, min(a2, 0.95)); b = 0.8 * b + 0.2 * b2;
  end
  w = ((1 - a) .^ 2 + (x .* (1 + b)) .^ 2); dT = 0.5 * B * chord .* w .* t .* r; Cp = trapz(r, dT) * tsr / R / (0.5 * pi * R ^ 2);
endfunction
T = 2:0.5:10; C = arrayfun(@(t) bem(t, r, R, B, chord, twist, al, cl, cd), T); [Cm, k] = max(C); C6 = bem(TSR, r, R, B, chord, twist, al, cl, cd);
printf("angle of attack %.1f deg, CL %.2f, chord at the middle %.0f mm, twist at the middle %.1f deg\n", alpha, CL, 1000 * interp1(r, chord, R / 2), interp1(r, twist, R / 2));
printf("Cp at tip speed ratio 6: %.3f. Best Cp %.3f at %.1f\n", C6, Cm, T(k));
printf("rotor power at 8 m/s: %.0f W\n", 0.5 * rho * pi * R ^ 2 * 8 ^ 3 * C6);
if C6 > 0.42 && C6 < 0.55, printf("CODE 5520\n"); else printf("not right yet: a good rotor reaches more than 0.42\n"); end
if ! isempty(getenv("DISPLAY")) || ispc, subplot(3,1,1); plot(r, chord); ylabel("chord m"); subplot(3,1,2); plot(r, twist); ylabel("twist deg"); subplot(3,1,3); plot(T, C); xlabel("tip speed ratio"); ylabel("Cp"); pause; end
