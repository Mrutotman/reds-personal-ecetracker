r"""New AEM questions covering topics the original bank missed.
QUIZ: module → items appended after the original 20 (originals and their ids stay as they are).
FINAL: set → [(retired id, module, item)]: each new item takes the place of a near-duplicate drill, so every set stays at 100.
Item = (question, right, [3 wrong], solution).  python3 aem_questions.py re-computes the numerical answers."""
q = lambda *a: a
QUIZ = {
1: [
 q(r"What does the nth-term test say about \(\sum_{n=1}^{\infty}\dfrac{n}{2n+1}\)?", r"It diverges, because \(a_n\to\tfrac12\ne0\)", [r"It converges to \(\tfrac12\)", r"It converges, because the terms are bounded", "The test gives no conclusion"],
   r"\(\lim\dfrac{n}{2n+1}=\tfrac12\). The terms do not go to zero, so the partial sums grow by about ½ each time and the series diverges."),
 q(r"Find the sum of \(\sum_{n=0}^{\infty}3\left(\tfrac25\right)^n\).", r"\(5\)", [r"\(2\)", r"\(\tfrac{15}{7}\)", r"\(\tfrac{15}{2}\)"], r"Geometric with first term 3 and \(r=\tfrac25\): \(S=\dfrac{3}{1-2/5}=5\)."),
 q(r"Which series converges?", r"\(\sum\dfrac{1}{n^{1.2}}\)", [r"\(\sum\dfrac1n\)", r"\(\sum\dfrac{1}{\sqrt n}\)", r"\(\sum\dfrac{1}{n^{0.9}}\)"], r"A p-series converges only when \(p>1\). Only \(p=1.2\) qualifies; \(p=1\) is the divergent harmonic series."),
 q(r"Use the integral test on \(\sum_{n=2}^{\infty}\dfrac{1}{n\ln n}\).", r"Diverges, because \(\ln(\ln x)\to\infty\)", [r"Converges, because \(a_n\to0\)", r"Converges to \(\ln(\ln2)\)", "The integral test does not apply"],
   r"\(\int_2^{\infty}\dfrac{dx}{x\ln x}=\left[\ln(\ln x)\right]_2^{\infty}=\infty\), so the series diverges even though its terms go to zero."),
 q(r"For \(\sum\dfrac{2n+1}{n^3+4}\), which limit comparison settles the question?", r"With \(\sum\dfrac{1}{n^2}\): the ratio tends to 2, so it converges", [r"With \(\sum\dfrac1n\): the ratio tends to 2, so it diverges", r"With \(\sum\dfrac{1}{n^3}\): the ratio tends to 2, so it converges", r"With \(\sum\dfrac{1}{n^2}\): the ratio tends to 2, so it diverges"],
   r"Leading powers: \(n/n^3=1/n^2\). \(\dfrac{a_n}{1/n^2}=\dfrac{n^2(2n+1)}{n^3+4}\to2\), finite and positive, and \(\sum1/n^2\) converges."),
 q(r"The series \(\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}}{\sqrt n}\) is:", "conditionally convergent", ["absolutely convergent", "divergent by the nth-term test", "divergent by the alternating series test"],
   r"\(1/\sqrt n\) decreases to 0, so the alternating test gives convergence. But \(\sum1/\sqrt n\) is a p-series with \(p=\tfrac12\) and diverges, so the convergence is only conditional."),
 q(r"Apply the ratio test to \(\sum\dfrac{3^n}{n!}\).", r"\(L=0\): converges absolutely", [r"\(L=3\): diverges", r"\(L=1\): no conclusion", r"\(L=\tfrac13\): converges absolutely"], r"\(\dfrac{a_{n+1}}{a_n}=\dfrac{3^{n+1}}{(n+1)!}\cdot\dfrac{n!}{3^n}=\dfrac{3}{n+1}\to0<1\)."),
 q(r"Apply the root test to \(\sum\left(\dfrac{2n+1}{3n-1}\right)^n\).", r"\(L=\tfrac23\): converges", [r"\(L=\tfrac32\): diverges", r"\(L=1\): no conclusion", r"\(L=0\): converges"], r"\(\sqrt[n]{a_n}=\dfrac{2n+1}{3n-1}\to\tfrac23<1\)."),
 q(r"Find the interval of convergence of \(\sum_{n=1}^{\infty}\dfrac{x^n}{n\,3^n}\).", r"\(-3\le x<3\)", [r"\(-3<x<3\)", r"\(-3\le x\le3\)", r"\(-\tfrac13\le x<\tfrac13\)"], r"\(R=3\). At \(x=3\) it is \(\sum\frac1n\), which diverges; at \(x=-3\) it is \(\sum\frac{(-1)^n}{n}\), which converges."),
 q(r"The Cauchy–Riemann equations for \(f=u+jv\) are:", r"\(u_x=v_y,\ u_y=-v_x\)", [r"\(u_x=-v_y,\ u_y=v_x\)", r"\(u_x=v_x,\ u_y=v_y\)", r"\(u_x=v_y,\ u_y=v_x\)"], r"They hold exactly when \(f\) has the same derivative from every direction. Check with \(z^2\): \(u=x^2-y^2\), \(v=2xy\), so \(u_x=2x=v_y\) and \(u_y=-2y=-v_x\)."),
],
2: [
 q(r"Find the eigenvalues of \(\begin{bmatrix}5&4\\1&2\end{bmatrix}\).", r"\(6,\ 1\)", [r"\(5,\ 2\)", r"\(-6,\ -1\)", r"\(3,\ 4\)"], r"\(\lambda^2-7\lambda+6=(\lambda-6)(\lambda-1)=0\). Check: sum 7 = trace, product 6 = determinant."),
 q(r"\(\lambda=6\) is an eigenvalue of \(\begin{bmatrix}5&4\\1&2\end{bmatrix}\). Which is a matching eigenvector?", r"\((4,1)\)", [r"\((1,-1)\)", r"\((1,4)\)", r"\((1,1)\)"], r"\((A-6I)\mathbf v=0\): \(-v_1+4v_2=0\), so \(v_1=4v_2\). Check: \(A(4,1)=(24,6)=6(4,1)\)."),
 q(r"Gauss elimination turns a system into \(x+2y-z=3,\ y+3z=11,\ 2z=6\). Find \(x\).", r"\(2\)", [r"\(3\)", r"\(-1\)", r"\(10\)"], r"Back-substitute: \(z=3\); \(y=11-9=2\); \(x=3-4+3=2\)."),
 q(r"Find the rank of \(\begin{bmatrix}1&2&3\\2&4&6\\1&0&1\end{bmatrix}\).", r"\(2\)", [r"\(3\)", r"\(1\)", r"\(0\)"], r"Row 2 is twice row 1, so it becomes zero. Rows 1 and 3 are independent, leaving two non-zero rows."),
 q(r"For a system in 3 unknowns, \(\operatorname{rank}A=2\) and \(\operatorname{rank}[A|B]=3\). The system has:", "no solution", ["exactly one solution", "infinitely many solutions", "exactly two solutions"], r"The ranks differ, so elimination produces a row like \(0=c\) with \(c\ne0\): the equations contradict each other."),
],
3: [
 q(r"Find \(\mathcal L^{-1}\left\{\dfrac{3}{(s-1)^3}\right\}\).", r"\(\tfrac32t^2e^{t}\)", [r"\(3t^2e^{t}\)", r"\(\tfrac32t^2e^{-t}\)", r"\(\tfrac12t^3e^{t}\)"], r"\(\mathcal L\{t^2\}=2/s^3\), so \(3/s^3\to\tfrac32t^2\); the shift \(s-1\) adds \(e^{t}\)."),
 q(r"Find \(\mathcal L^{-1}\left\{\dfrac{e^{-3s}}{s+1}\right\}\).", r"\(e^{-(t-3)}u(t-3)\)", [r"\(e^{-t}u(t-3)\)", r"\(e^{-(t+3)}u(t+3)\)", r"\(e^{-3t}u(t-1)\)"], r"\(1/(s+1)\to e^{-t}\); the factor \(e^{-3s}\) delays the whole function by 3, so \(t\) becomes \(t-3\) everywhere."),
 q(r"Find \(\mathcal L\{t\sin2t\}\).", r"\(\dfrac{4s}{(s^2+4)^2}\)", [r"\(\dfrac{2}{s^2(s^2+4)}\)", r"\(\dfrac{-4s}{(s^2+4)^2}\)", r"\(\dfrac{s^2-4}{(s^2+4)^2}\)"], r"\(-\dfrac{d}{ds}\dfrac{2}{s^2+4}=\dfrac{4s}{(s^2+4)^2}\)."),
 q(r"Solve \(y''+4y=0,\ y(0)=1,\ y'(0)=2\).", r"\(\cos2t+\sin2t\)", [r"\(\cos2t+2\sin2t\)", r"\(e^{-2t}+2\sin2t\)", r"\(\cos4t+\tfrac12\sin4t\)"], r"\(s^2Y-s-2+4Y=0\Rightarrow Y=\dfrac{s+2}{s^2+4}=\dfrac{s}{s^2+4}+\dfrac{2}{s^2+4}\)."),
 q(r"Find the convolution \(1*e^{-t}=\int_0^te^{-\tau}d\tau\) for \(t\ge0\).", r"\(1-e^{-t}\)", [r"\(e^{-t}\)", r"\(te^{-t}\)", r"\(1+e^{-t}\)"], r"Directly, or in s: \(\dfrac1s\cdot\dfrac1{s+1}=\dfrac1s-\dfrac1{s+1}\to1-e^{-t}\)."),
],
4: [
 q(r"A real signal has exponential coefficients \(c_0=2\) and \(|c_{\pm1}|=3\), all others zero. Find its average power (1 Ω).", r"\(22\)", [r"\(13\)", r"\(8\)", r"\(64\)"], r"Parseval: \(|c_0|^2+|c_1|^2+|c_{-1}|^2=4+9+9=22\) W. Count both \(+1\) and \(-1\)."),
 q(r"If \(f(t)\leftrightarrow F(\omega)\), then \(f(2t)\leftrightarrow\)", r"\(\tfrac12F(\omega/2)\)", [r"\(2F(2\omega)\)", r"\(F(\omega/2)\)", r"\(\tfrac12F(2\omega)\)"], r"Scaling: \(f(at)\leftrightarrow\frac1{|a|}F(\omega/a)\). Compressing time stretches the spectrum."),
 q(r"If \(f(t)\leftrightarrow F(\omega)\), then \(f'(t)\leftrightarrow\)", r"\(j\omega F(\omega)\)", [r"\(F(\omega)/j\omega\)", r"\(-j\omega F(\omega)\)", r"\(F'(\omega)\)"], r"Differentiating \(e^{j\omega t}\) in the inverse transform brings down \(j\omega\), so high frequencies are emphasized."),
 q(r"A rectangular pulse is 4 ms wide. At what frequency is the first zero of its spectrum?", r"\(250\ \text{Hz}\)", [r"\(125\ \text{Hz}\)", r"\(500\ \text{Hz}\)", r"\(1571\ \text{Hz}\)"], r"First zero at \(\omega=2\pi/\tau\), so \(f=1/\tau=1/0.004=250\) Hz."),
 q(r"Which waveform has harmonics that die out fastest as n grows?", r"Triangle wave, as \(1/n^2\)", [r"Square wave, as \(1/n\)", r"Sawtooth wave, as \(1/n\)", "All three fall at the same rate"], r"Jumps (square, sawtooth) give \(1/n\). A triangle has only corners, no jumps, so its harmonics fall as \(1/n^2\)."),
],
5: [
 q(r"What is the order of \(y[n]-3y[n-1]+2y[n-3]=x[n]-x[n-1]\)?", r"\(3\)", [r"\(1\)", r"\(2\)", r"\(4\)"], r"Order = highest index − lowest index of \(y\): \(n-(n-3)=3\). It needs three initial conditions."),
 q(r"\(y[n]=2y[n-1]+1\) with \(y[0]=1\). Find \(y[4]\) by recursion.", r"\(31\)", [r"\(15\)", r"\(16\)", r"\(63\)"], r"\(y[1]=3,\ y[2]=7,\ y[3]=15,\ y[4]=31\)."),
 q(r"Find the general solution of \(y[n]-5y[n-1]+6y[n-2]=0\).", r"\(C_12^n+C_23^n\)", [r"\(C_1(-2)^n+C_2(-3)^n\)", r"\(C_1e^{2n}+C_2e^{3n}\)", r"\((C_1+C_2n)6^n\)"], r"Characteristic equation \(r^2-5r+6=(r-2)(r-3)=0\), so \(r=2,3\). Discrete modes are \(r^n\), not \(e^{rt}\)."),
 q(r"Find the general solution of \(y[n]-4y[n-1]+4y[n-2]=0\).", r"\((C_1+C_2n)2^n\)", [r"\(C_12^n+C_22^n\)", r"\(C_12^n+C_2(-2)^n\)", r"\((C_1+C_2n)4^n\)"], r"\((r-2)^2=0\): a repeated root, so the second solution picks up a factor \(n\)."),
 q(r"With \(y[-1]\ne0\), the one-sided z-transform of \(y[n-1]\) is:", r"\(z^{-1}Y(z)+y[-1]\)", [r"\(z^{-1}Y(z)-y[-1]\)", r"\(zY(z)-zy[0]\)", r"\(z^{-1}Y(z)+z^{-1}y[-1]\)"], r"\(\sum_{n=0}^{\infty}y[n-1]z^{-n}=y[-1]+z^{-1}\sum_{m=0}^{\infty}y[m]z^{-m}\)."),
 q(r"Solve \(y[n]-0.5y[n-1]=0,\ y[-1]=4\) for \(n\ge0\).", r"\(2(0.5)^n\)", [r"\(4(0.5)^n\)", r"\(8(0.5)^n\)", r"\(2(-0.5)^n\)"], r"\(Y-0.5(z^{-1}Y+4)=0\Rightarrow Y=\dfrac{2}{1-0.5z^{-1}}\). Check: \(y[0]=0.5\times4=2\)."),
 q(r"Solve \(y[n+2]-5y[n+1]+6y[n]=0,\ y[0]=0,\ y[1]=1\).", r"\(3^n-2^n\)", [r"\(2^n-3^n\)", r"\(3^n+2^n\)", r"\(\tfrac12(3^n-1)\)"], r"\((z^2Y-z)-5zY+6Y=0\Rightarrow\dfrac Yz=\dfrac1{(z-2)(z-3)}=\dfrac1{z-3}-\dfrac1{z-2}\). Check: \(y[1]=3-2=1\)."),
 q(r"Find the impulse response of \(y[n]-0.8y[n-1]=x[n]\), initially at rest.", r"\((0.8)^nu[n]\)", [r"\((0.8)^{n-1}u[n-1]\)", r"\((-0.8)^nu[n]\)", r"\(5-4(0.8)^n\)"], r"\(H(z)=\dfrac{1}{1-0.8z^{-1}}=\dfrac{z}{z-0.8}\to(0.8)^nu[n]\). (The last choice is the step response.)"),
 q(r"Which difference equation has \(H(z)=\dfrac{1+2z^{-1}}{1-0.3z^{-1}}\)?", r"\(y[n]=0.3y[n-1]+x[n]+2x[n-1]\)", [r"\(y[n]=-0.3y[n-1]+x[n]+2x[n-1]\)", r"\(y[n]=2y[n-1]+x[n]-0.3x[n-1]\)", r"\(y[n]=0.3x[n-1]+x[n]+2y[n-1]\)"], r"\(Y(1-0.3z^{-1})=X(1+2z^{-1})\). Turn each \(z^{-1}\) into a delay and move \(-0.3y[n-1]\) to the right, where it becomes \(+\)."),
 q(r"Find \(X[1]\) of the 4-point DFT of \(x=[1,2,3,4]\).", r"\(-2+2j\)", [r"\(-2-2j\)", r"\(10\)", r"\(-2\)"], r"\(X[1]=1+2(-j)+3(-1)+4(j)=-2+2j\)."),
],
6: [
 q(r"Use the second-order Taylor method on \(y'=y-x,\ y(0)=2\) with \(h=0.1\) to estimate \(y(0.1)\).", r"\(2.205\)", [r"\(2.2\)", r"\(2.21\)", r"\(2.105\)"], r"\(y'=2\); \(y''=y'-1=1\); \(y_1=2+0.1(2)+\tfrac{0.01}{2}(1)=2.205\)."),
 q(r"The power series solution of \(y''+y=0\) has the recurrence:", r"\(a_{n+2}=\dfrac{-a_n}{(n+2)(n+1)}\)", [r"\(a_{n+2}=\dfrac{a_n}{(n+2)(n+1)}\)", r"\(a_{n+1}=\dfrac{-a_n}{n+1}\)", r"\(a_{n+2}=-(n+2)(n+1)a_n\)"], r"Shift \(y''\) to \(\sum(n+2)(n+1)a_{n+2}x^n\) and set each coefficient of \(x^n\) to zero. It rebuilds sine and cosine."),
 q(r"The system \(u_1'=u_2,\ u_2'=-u_1\) starts at \((1,0)\). After two Euler steps with \(h=0.1\), \(u_1\) is:", r"\(0.99\)", [r"\(1\)", r"\(0.98\)", r"\(0.995\)"], r"Step 1: \((1,-0.1)\). Step 2: \(u_1=1+0.1(-0.1)=0.99\)."),
 q(r"When \(f\) depends only on \(x\), one RK4 step is the same as:", r"Simpson's 1/3 rule", ["the trapezoidal rule", "the midpoint rule", "Euler's method"], r"Then \(k_2=k_3=f(x+h/2)\) and \(\tfrac h6(k_1+4k_2+k_4)\) is Simpson's rule with half-width \(h/2\)."),
 q(r"How many evaluations of \(f\) does Heun's method need to go from \(x=0\) to \(x=1\) with \(h=0.1\)?", r"\(20\)", [r"\(10\)", r"\(40\)", r"\(11\)"], r"10 steps × 2 slopes per step = 20. (Euler needs 10, RK4 needs 40.)"),
],
7: [
 q(r"Two Laplace nodes satisfy \(4u_1=60+u_2\) and \(4u_2=40+u_1\). Starting from zero, find \(u_2\) after one Gauss–Seidel sweep.", r"\(13.75\)", [r"\(10\)", r"\(15\)", r"\(14.67\)"], r"\(u_1=(60+0)/4=15\); then use the <b>new</b> value: \(u_2=(40+15)/4=13.75\). (Jacobi would use the old \(u_1=0\) and give 10.)"),
 q(r"A boundary condition that fixes the normal derivative \(\partial u/\partial n\) is called:", "a Neumann condition", ["a Dirichlet condition", "an initial condition", "a CFL condition"], r"Dirichlet fixes \(u\) itself; Neumann fixes its slope, for example an insulated edge where \(\partial u/\partial n=0\)."),
 q(r"The main advantage of the Crank–Nicolson scheme for the heat equation is that it:", "is stable for any time step", ["needs no equations to be solved", "is exact for every initial condition", "uses only one old value"], r"It is implicit, so each step needs a linear solve, but it is unconditionally stable and also second-order in time."),
 q(r"The voltage on a lossless transmission line obeys which type of PDE?", "hyperbolic (wave)", ["parabolic (heat)", "elliptic (Laplace)", "none of these types"], r"\(v_{xx}=LC\,v_{tt}\) is the wave equation. A line dominated by R and C behaves like the heat equation instead."),
 q(r"The explicit heat scheme with \(\lambda=\tfrac12\) starts from \(0,0,100,0,0\) (ends held at 0). Find the centre value after two steps.", r"\(50\)", [r"\(100\)", r"\(25\)", r"\(0\)"], r"Each new value is the average of its neighbours. Step 1: \(0,50,0,50,0\). Step 2, centre: \((50+50)/2=50\)."),
],
8: [
 q(r"Approximate \(\int_0^3\dfrac{dx}{1+x}\) with one application of Simpson's 3/8 rule (\(h=1\)).", r"\(1.40625\)", [r"\(1.45833\)", r"\(1.38629\)", r"\(1.875\)"], r"\(\tfrac38\left[1+3(\tfrac12)+3(\tfrac13)+\tfrac14\right]=\tfrac38(3.75)=1.40625\) (exact \(\ln4=1.38629\))."),
 q(r"Estimate \(f''(2)\) for \(f=\ln x\) with the central formula and \(h=0.1\).", r"\(-0.2503\)", [r"\(0.2503\)", r"\(0.5004\)", r"\(-0.0250\)"], r"\(\dfrac{\ln2.1-2\ln2+\ln1.9}{0.01}=-0.2503\) (exact \(-1/x^2=-0.25\))."),
 q(r"A true value of 2.5 is approximated as 2.45. The relative error is:", r"\(0.02\)", [r"\(0.05\)", r"\(0.0204\)", r"\(0.98\)"], r"\(\dfrac{|2.5-2.45|}{2.5}=0.02\), or 2%. Divide by the <b>true</b> value; 0.05 is the absolute error."),
 q(r"For nodes 1, 2, 3, evaluate the Lagrange basis polynomial \(L_0(2.5)\).", r"\(-0.125\)", [r"\(0.125\)", r"\(0.75\)", r"\(0.375\)"], r"\(L_0=\dfrac{(2.5-2)(2.5-3)}{(1-2)(1-3)}=\dfrac{-0.25}{2}=-0.125\)."),
 q(r"How does regula falsi (false position) differ from the secant method?", "It always keeps the root bracketed", ["It needs the derivative", "It uses the midpoint of the interval", "It does not use a straight line"], r"Both use the line through two points, but regula falsi keeps the pair whose function values have opposite signs, so it cannot jump away."),
],
}
FINAL = {
"A": [
 ("f1q7", 1, q(r"Find the sum of \(\sum_{n=1}^{\infty}\dfrac{1}{n(n+1)}\).", r"\(1\)", [r"\(\tfrac12\)", r"\(2\)", "It diverges"], r"Telescoping: \(\dfrac1n-\dfrac1{n+1}\), so \(s_N=1-\dfrac1{N+1}\to1\).")),
 ("f1q42", 1, q(r"Apply the ratio test to \(\sum\dfrac{n!}{n^n}\).", r"\(L=1/e\): converges", [r"\(L=e\): diverges", r"\(L=1\): no conclusion", r"\(L=0\): converges"], r"\(\dfrac{a_{n+1}}{a_n}=\left(\dfrac n{n+1}\right)^n\to\dfrac1e<1\).")),
 ("f1q52", 1, q(r"Which comparison proves that \(\sum\dfrac{1}{2^n+n}\) converges?", r"\(\dfrac{1}{2^n+n}<\dfrac{1}{2^n}\), and \(\sum\dfrac1{2^n}\) converges", [r"\(\dfrac{1}{2^n+n}<\dfrac1n\), and \(\sum\dfrac1n\) diverges", r"\(\dfrac{1}{2^n+n}>\dfrac1{4^n}\), and \(\sum\dfrac1{4^n}\) converges", r"\(\dfrac1{2^n+n}\to0\), so it converges"], r"Direct comparison needs terms <b>smaller</b> than those of a <b>convergent</b> series. The other statements are true inequalities or limits but prove nothing.")),
 ("f1q67", 1, q(r"Find the interval of convergence of \(\sum_{n=1}^{\infty}\dfrac{(x-2)^n}{n}\).", r"\(1\le x<3\)", [r"\(1<x<3\)", r"\(1<x\le3\)", r"\(-1\le x<1\)"], r"\(R=1\) about 2. At \(x=3\): \(\sum\frac1n\) diverges. At \(x=1\): \(\sum\frac{(-1)^n}n\) converges.")),
 ("f1q92", 1, q(r"Which function is analytic for every \(z\)?", r"\(e^z\)", [r"\(\bar z\)", r"\(|z|^2\)", r"\(\operatorname{Re}z\)"], r"\(e^z\) has \(u=e^x\cos y,\ v=e^x\sin y\), which satisfy \(u_x=v_y\) and \(u_y=-v_x\) everywhere. The others fail them.")),
 ("f1q9", 5, q(r"Find the particular solution of \(y[n]-0.6y[n-1]=2\).", r"\(5\)", [r"\(2\)", r"\(\tfrac54\)", r"\(3.33\)"], r"Try a constant \(K\): \(K-0.6K=2\Rightarrow K=5\), the steady-state value.")),
 ("f1q33", 5, q(r"Solve \(y[n]-\tfrac13y[n-1]=u[n]\), initially at rest.", r"\(\tfrac32-\tfrac12\left(\tfrac13\right)^n\)", [r"\(\tfrac32-\left(\tfrac13\right)^n\)", r"\(\tfrac12-\tfrac12\left(\tfrac13\right)^n\)", r"\(\tfrac32+\tfrac12\left(\tfrac13\right)^n\)"], r"\(\dfrac Yz=\dfrac{z}{(z-1)(z-1/3)}=\dfrac{3/2}{z-1}-\dfrac{1/2}{z-1/3}\). Check: \(y[0]=\tfrac32-\tfrac12=1\).")),
 ("f1q59", 5, q(r"The one-sided z-transform of the advance \(y[n+1]\) is:", r"\(zY(z)-zy[0]\)", [r"\(zY(z)-y[0]\)", r"\(z^{-1}Y(z)+y[-1]\)", r"\(zY(z)+zy[0]\)"], r"\(\sum_{n=0}^{\infty}y[n+1]z^{-n}=z\sum_{m=1}^{\infty}y[m]z^{-m}=z\left(Y(z)-y[0]\right)\).")),
 ("f1q99", 5, q(r"Find \(X[1]\) of the 4-point DFT of \(x=[1,2,0,1]\).", r"\(1-j\)", [r"\(1+j\)", r"\(4\)", r"\(1-3j\)"], r"\(X[1]=1+2(-j)+0+1(j)=1-j\).")),
 ("f1q21", 2, q(r"Find the eigenvalues of \(\begin{bmatrix}2&0\\5&-3\end{bmatrix}\).", r"\(2,\ -3\)", [r"\(5,\ -6\)", r"\(-2,\ 3\)", r"\(2,\ 5\)"], r"The matrix is triangular, so its eigenvalues are the diagonal entries.")),
 ("f1q38", 2, q(r"In Gauss elimination on \(x+2y+z=4,\ 3x+y-z=2\), which operation removes \(x\) from the second equation?", r"\(R_2-3R_1\)", [r"\(R_2+3R_1\)", r"\(3R_2-R_1\)", r"\(R_1-3R_2\)"], r"\((3-3)x+(1-6)y+(-1-3)z=2-12\), giving \(-5y-4z=-10\).")),
 ("f1q53", 3, q(r"Find \(\mathcal L^{-1}\left\{\dfrac{e^{-2s}}{s^2}\right\}\).", r"\((t-2)u(t-2)\)", [r"\(t\,u(t-2)\)", r"\(te^{-2t}\)", r"\((t+2)u(t)\)"], r"\(1/s^2\to t\); the factor \(e^{-2s}\) delays it by 2, so every \(t\) becomes \(t-2\).")),
 ("f1q32", 4, q(r"A half-wave rectified sine has a 10 V peak. Find its DC term \(a_0\).", r"\(3.183\ \text{V}\)", [r"\(6.366\ \text{V}\)", r"\(5\ \text{V}\)", r"\(7.071\ \text{V}\)"], r"\(a_0=A/\pi=10/\pi=3.183\) V. (Full-wave would give \(2A/\pi=6.366\) V.)")),
 ("f1q46", 6, q(r"Use the second-order Taylor method on \(y'=x^2+y,\ y(0)=1\) with \(h=0.2\) to estimate \(y(0.2)\).", r"\(1.22\)", [r"\(1.2\)", r"\(1.24\)", r"\(1.21\)"], r"\(y'=1\); \(y''=2x+y'=1\); \(y_1=1+0.2(1)+\tfrac{0.04}2(1)=1.22\).")),
 ("f1q78", 8, q(r"Simpson's 3/8 rule gives the exact integral for polynomials up to degree:", r"\(3\)", [r"\(1\)", r"\(2\)", r"\(4\)"], r"It fits a cubic through four points, so any cubic is integrated exactly.")),
],
"B": [
 ("f2q59", 1, q(r"Find the sum of \(\sum_{n=1}^{\infty}4\left(\tfrac13\right)^n\).", r"\(2\)", [r"\(6\)", r"\(3\)", r"\(\tfrac43\)"], r"The sum starts at \(n=1\), so the first term is \(\tfrac43\): \(S=\dfrac{4/3}{1-1/3}=2\). Using 4 gives 6, the sum from \(n=0\).")),
 ("f2q60", 1, q(r"The sum of \(\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}}{n^2}\) is approximated by its first 4 terms. The error is at most:", r"\(0.04\)", [r"\(0.0625\)", r"\(0.2\)", r"\(0.0278\)"], r"Alternating series: the error is no larger than the first omitted term, \(a_5=1/25=0.04\).")),
 ("f2q69", 1, q(r"Apply the root test to \(\sum\left(\dfrac{n}{n+1}\right)^{n^2}\).", r"\(L=1/e\): converges", [r"\(L=1\): no conclusion", r"\(L=e\): diverges", r"\(L=0\): converges"], r"\(\sqrt[n]{a_n}=\left(\dfrac n{n+1}\right)^n\to\dfrac1e<1\).")),
 ("f2q3", 1, q(r"If \(\lim_{n\to\infty}a_n=0\), then \(\sum a_n\):", "may converge or diverge", ["must converge", "must diverge", "converges to 0"], r"The nth-term test only proves divergence. \(\sum1/n^2\) converges and \(\sum1/n\) diverges, yet both have terms that go to 0.")),
 ("f2q27", 1, q(r"Find the radius of convergence of \(\sum_{n=0}^{\infty}n!\,z^n\).", r"\(R=0\)", [r"\(R=1\)", r"\(R=\infty\)", r"\(R=e\)"], r"\(R=\lim\dfrac{n!}{(n+1)!}=\lim\dfrac1{n+1}=0\): it converges only at \(z=0\).")),
 ("f2q34", 5, q(r"Find the general solution of \(y[n]+y[n-2]=0\).", r"\(C_1\cos\frac{n\pi}2+C_2\sin\frac{n\pi}2\)", [r"\(C_1+C_2(-1)^n\)", r"\(C_1e^{n}+C_2e^{-n}\)", r"\((C_1+C_2n)(-1)^n\)"], r"\(r^2+1=0\Rightarrow r=\pm j=1\angle{\pm90^\circ}\): magnitude 1, angle \(\pi/2\), so a sustained oscillation of period 4.")),
 ("f2q58", 5, q(r"\(y[n]=y[n-1]+y[n-2]\) with \(y[0]=y[1]=1\). Find \(y[6]\).", r"\(13\)", [r"\(8\)", r"\(21\)", r"\(12\)"], r"1, 1, 2, 3, 5, 8, 13: the Fibonacci numbers.")),
 ("f2q21", 5, q(r"An account earns 1% per month and ₱500 is added each month: \(y[n]=1.01y[n-1]+500,\ y[0]=0\). Find \(y[3]\).", r"\(1515.05\)", [r"\(1500.00\)", r"\(1515.00\)", r"\(1530.20\)"], r"\(y[1]=500\); \(y[2]=1005\); \(y[3]=1.01(1005)+500=1515.05\).")),
 ("f2q30", 5, q(r"Which filter has an infinitely long impulse response (IIR)?", r"\(y[n]=0.9y[n-1]+x[n]\)", [r"\(y[n]=x[n]-0.9x[n-1]\)", r"\(y[n]=\tfrac13(x[n]+x[n-1]+x[n-2])\)", r"\(y[n]=x[n-5]\)"], r"Its output feeds back, so \(h[n]=(0.9)^nu[n]\) never reaches zero. The others use only inputs: they are FIR.")),
 ("f2q48", 2, q(r"Find the eigenvalues of \(\begin{bmatrix}0&1\\-6&-5\end{bmatrix}\).", r"\(-2,\ -3\)", [r"\(2,\ 3\)", r"\(-6,\ 1\)", r"\(0,\ -5\)"], r"\(\lambda^2+5\lambda+6=(\lambda+2)(\lambda+3)=0\). This is the state matrix of \(y''+5y'+6y=0\).")),
 ("f2q74", 2, q(r"For what \(k\) does \(x+2y=3,\ 2x+4y=k\) have infinitely many solutions?", r"\(6\)", [r"\(3\)", r"\(0\)", "No such value exists"], r"The left side of the second equation is twice the first, so \(k=2(3)=6\). Any other \(k\) gives parallel lines and no solution.")),
 ("f2q53", 3, q(r"Solve \(y''+5y'+6y=0,\ y(0)=1,\ y'(0)=0\).", r"\(3e^{-2t}-2e^{-3t}\)", [r"\(2e^{-2t}-e^{-3t}\)", r"\(3e^{-3t}-2e^{-2t}\)", r"\(e^{-2t}+e^{-3t}\)"], r"\(Y=\dfrac{s+5}{(s+2)(s+3)}=\dfrac3{s+2}-\dfrac2{s+3}\). Check: \(y'(0)=-6+6=0\).")),
 ("f2q73", 4, q(r"An even triangle wave has amplitude 9 V. Find the amplitude of its third harmonic.", r"\(0.8106\ \text{V}\)", [r"\(2.432\ \text{V}\)", r"\(7.295\ \text{V}\)", r"\(3.820\ \text{V}\)"], r"\(\dfrac{8A}{\pi^2n^2}=\dfrac{8(9)}{\pi^2(9)}=\dfrac8{\pi^2}=0.8106\) V.")),
 ("f2q77", 6, q(r"How many evaluations of \(f\) does RK4 need to go from \(x=0\) to \(x=1\) with \(h=0.1\)?", r"\(40\)", [r"\(10\)", r"\(20\)", r"\(4\)"], r"10 steps × 4 slopes per step = 40.")),
 ("f2q18", 8, q(r"\(\pi\) is approximated by 3.14. The percent relative error is about:", r"\(0.0507\%\)", [r"\(0.159\%\)", r"\(0.00159\%\)", r"\(5.07\%\)"], r"\(\dfrac{|3.14159-3.14|}{3.14159}\times100=0.0507\%\).")),
],
"C": [
 ("f3q7", 1, q(r"Find the sum of \(\sum_{n=0}^{\infty}\left(-\tfrac12\right)^n\).", r"\(\tfrac23\)", [r"\(2\)", r"\(\tfrac32\)", "It diverges"], r"\(a=1,\ r=-\tfrac12\): \(S=\dfrac1{1+1/2}=\tfrac23\).")),
 ("f3q47", 1, q(r"Does \(\sum\dfrac{1}{\sqrt{n^2+1}}\) converge?", r"No: it behaves like \(\sum\dfrac1n\)", [r"Yes: it behaves like \(\sum\dfrac1{n^2}\)", r"Yes: its terms go to 0", r"No: its terms do not go to 0"], r"Limit comparison with \(1/n\): \(\dfrac{n}{\sqrt{n^2+1}}\to1\), and the harmonic series diverges.")),
 ("f3q59", 1, q(r"The series \(\sum_{n=1}^{\infty}(-1)^n\dfrac{n}{n+1}\):", "diverges by the nth-term test", ["converges by the alternating series test", "converges conditionally", "converges absolutely"], r"\(\dfrac n{n+1}\to1\), so the terms do not go to zero. The alternating test needs \(a_n\to0\).")),
 ("f3q60", 1, q(r"The series \(\sum_{n=1}^{\infty}\dfrac{(-1)^n}{n^3}\) is:", "absolutely convergent", ["conditionally convergent", "divergent", "neither: every test is inconclusive"], r"\(\sum\left|a_n\right|=\sum1/n^3\) is a p-series with \(p=3>1\), so it converges even without the signs.")),
 ("f3q70", 1, q(r"For which series is the ratio test inconclusive?", r"\(\sum\dfrac1{n^2}\)", [r"\(\sum\dfrac{2^n}{n!}\)", r"\(\sum\dfrac n{3^n}\)", r"\(\sum\dfrac{4^n}{n}\)"], r"For any p-series \(\left(\dfrac n{n+1}\right)^p\to1\), so \(L=1\). The others give \(L=0\), \(\tfrac13\) and 4.")),
 ("f3q53", 5, q(r"Solve \(y[n]-y[n-1]-2y[n-2]=0,\ y[0]=3,\ y[1]=0\).", r"\(2^n+2(-1)^n\)", [r"\(2(2)^n+(-1)^n\)", r"\(2^n+2\)", r"\(3(2)^n-6n\)"], r"Roots 2 and −1. \(C_1+C_2=3\) and \(2C_1-C_2=0\) give \(C_1=1,\ C_2=2\).")),
 ("f3q54", 5, q(r"Is \(y[n]-1.2y[n-1]+0.32y[n-2]=x[n]\) stable?", "Yes: poles at 0.8 and 0.4", ["No: poles at 1.2 and 0.32", "No: poles at −0.8 and −0.4", "Yes: poles at 0.6 and 0.6"], r"\(z^2-1.2z+0.32=(z-0.8)(z-0.4)\). Both poles are inside the unit circle.")),
 ("f3q66", 5, q(r"\(\dfrac{dv}{dt}=-v\) is sampled with a forward difference, \(T=0.1\) s. The resulting difference equation is:", r"\(v[n]=0.9v[n-1]\)", [r"\(v[n]=1.1v[n-1]\)", r"\(v[n]=-0.1v[n-1]\)", r"\(v[n]=0.1v[n-1]\)"], r"\(\dfrac{v[n]-v[n-1]}{0.1}=-v[n-1]\Rightarrow v[n]=(1-0.1)v[n-1]\).")),
 ("f3q88", 5, q(r"The FFT of 1024 samples needs about \(N\log_2N\) operations. That is:", r"\(10\,240\)", [r"\(1\,048\,576\)", r"\(1024\)", r"\(102\,400\)"], r"\(1024\times10=10\,240\), about 100 times fewer than the direct DFT's \(N^2\approx1.05\) million.")),
 ("f3q34", 2, q(r"A \(3\times3\) matrix has eigenvalues 2, −1 and 5. Find its determinant.", r"\(-10\)", [r"\(6\)", r"\(10\)", r"\(-6\)"], r"The product of the eigenvalues is the determinant: \(2(-1)(5)=-10\). Their sum, 6, is the trace.")),
 ("f3q50", 2, q(r"If \(A\) is orthogonal, then \(A^{-1}\) equals:", r"\(A^T\)", [r"\(A\)", r"\(-A\)", r"\(\operatorname{adj}A\)"], r"Orthogonal means \(A^TA=I\), so the transpose is the inverse. Rotation matrices are an example.")),
 ("f3q35", 3, q(r"Find \(\mathcal L^{-1}\left\{\dfrac1{(s+1)(s+2)}\right\}\) (use convolution or partial fractions).", r"\(e^{-t}-e^{-2t}\)", [r"\(e^{-t}+e^{-2t}\)", r"\(e^{-3t}\)", r"\(e^{-2t}-e^{-t}\)"], r"\(\dfrac1{s+1}-\dfrac1{s+2}\). By convolution: \(\int_0^te^{-\tau}e^{-2(t-\tau)}d\tau=e^{-2t}(e^t-1)\).")),
 ("f3q16", 4, q(r"A sawtooth \(f=At/T\) on \((-T/2,T/2)\) has \(A=10\). Find the amplitude of its second harmonic.", r"\(1.592\)", [r"\(3.183\)", r"\(6.366\)", r"\(0.796\)"], r"\(\dfrac{A}{\pi n}=\dfrac{10}{2\pi}=1.592\).")),
 ("f3q63", 6, q(r"The power series solution of \(y'=2xy,\ y(0)=1\) has \(x^4\) coefficient:", r"\(\tfrac12\)", [r"\(1\)", r"\(\tfrac1{24}\)", r"\(\tfrac14\)"], r"\((n+2)a_{n+2}=2a_n\): \(a_2=1\), \(a_4=2a_2/4=\tfrac12\). The solution is \(e^{x^2}\).")),
 ("f3q14", 8, q(r"Apply one step of regula falsi to \(f=x^2-3\) on \([1,2]\).", r"\(1.6667\)", [r"\(1.5\)", r"\(1.75\)", r"\(1.7321\)"], r"\(x=2-f(2)\dfrac{2-1}{f(2)-f(1)}=2-\dfrac1{1-(-2)}=1.6667\).")),
],
}

if __name__ == "__main__":                       # independent re-computation of the numerical answers
    import sympy as sp, numpy as np, math
    n, x, t, s, z = sp.symbols("n x t s z"); N = sp.symbols("N", integer=True, positive=True); R = sp.Rational; ok = lambda a, b, tol=6e-4: abs(float(a) - float(b)) <= tol * max(1, abs(float(b)))
    S = lambda f, a: sp.summation(f, (N, a, sp.oo))
    assert S(3 * R(2, 5) ** N, 0) == 5 and S(4 * R(1, 3) ** N, 1) == 2 and S(R(-1, 2) ** N, 0) == R(2, 3) and S(1 / (N * (N + 1)), 1) == 1
    assert sp.limit(3 / (N + 1), N, sp.oo) == 0 and sp.limit((N / (N + 1)) ** N, N, sp.oo) == sp.exp(-1) and sp.limit(N ** 2 * (2 * N + 1) / (N ** 3 + 4), N, sp.oo) == 2
    assert abs(sum((-1) ** (k + 1) / k ** 2 for k in range(1, 5)) - math.pi ** 2 / 12) <= .04
    M = sp.Matrix; ev = lambda m: sorted(M(m).eigenvals())
    assert ev([[5, 4], [1, 2]]) == [1, 6] and M([[5, 4], [1, 2]]) * M([4, 1]) == 6 * M([4, 1]) and ev([[2, 0], [5, -3]]) == [-3, 2] and ev([[0, 1], [-6, -5]]) == [-3, -2] and M([[1, 2, 3], [2, 4, 6], [1, 0, 1]]).rank() == 2
    tp = sp.symbols("t", positive=True); LT = lambda f: sp.laplace_transform(f, tp, s, noconds=True)
    assert all(sp.simplify(LT(a) - b) == 0 for a, b in [(R(3, 2) * tp ** 2 * sp.exp(tp), 3 / (s - 1) ** 3), (tp * sp.sin(2 * tp), 4 * s / (s ** 2 + 4) ** 2), (sp.exp(-tp) - sp.exp(-2 * tp), 1 / ((s + 1) * (s + 2)))])
    for y, r, i in [(sp.cos(2 * t) + sp.sin(2 * t), lambda y: y.diff(t, 2) + 4 * y, (1, 2)), (3 * sp.exp(-2 * t) - 2 * sp.exp(-3 * t), lambda y: y.diff(t, 2) + 5 * y.diff(t) + 6 * y, (1, 0))]: assert sp.simplify(r(y)) == 0 and (y.subs(t, 0), y.diff(t).subs(t, 0)) == i
    def rec(a, b, y0, k, start):                   # y[n] = sum a_i y[n-i] + b(n)
        y = dict(enumerate(y0, start - len(y0)))
        for m in range(start, k + 1): y[m] = sum(c * y[m - i - 1] for i, c in enumerate(a)) + b(m)
        return y
    assert rec([2], lambda m: 1, [1], 4, 1)[4] == 31 and rec([1, 1], lambda m: 0, [1, 1], 6, 2)[6] == 13 and ok(rec([1.01], lambda m: 500, [0], 3, 1)[3], 1515.05, 1e-9)
    for a, b, y0, st, f in [([.5], lambda m: 0, [4], 0, lambda m: 2 * .5 ** m), ([5, -6], lambda m: 0, [0, 1], 2, lambda m: 3 ** m - 2 ** m), ([1 / 3], lambda m: 1, [0], 0, lambda m: 1.5 - .5 * (1 / 3) ** m), ([1, 2], lambda m: 0, [3, 0], 2, lambda m: 2 ** m + 2 * (-1) ** m),
                            ([.6], lambda m: 2, [2], 1, lambda m: 5 - 3 * .6 ** m), ([.5], lambda m: 1, [4], 0, lambda m: 2 + .5 ** m), ([.8], lambda m: 1, [0], 0, lambda m: 5 - 4 * .8 ** m)]:
        y = rec(a, b, y0, 9, st); assert all(ok(y[m], f(m), 1e-9) for m in range(st, 10))
    assert np.allclose(np.fft.fft([1, 2, 3, 4])[1], -2 + 2j) and np.allclose(np.fft.fft([1, 2, 0, 1])[1], 1 - 1j) and np.allclose(sorted(np.roots([1, -1.2, .32])), [.4, .8])
    assert ok(3 / 8 * (1 + 1.5 + 1 + .25), 1.40625) and ok((math.log(2.1) - 2 * math.log(2) + math.log(1.9)) / .01, -.2503) and ok((math.pi - 3.14) / math.pi * 100, .0507, 5e-5) and ok(8 / math.pi ** 2, .8106) and ok(5 / math.pi, 1.592) and ok(10 / math.pi, 3.183)
    allq = [i for v in QUIZ.values() for i in v] + [i for v in FINAL.values() for _, _, i in v]
    assert all(len({i[1], *i[2]}) == 4 for i in allq) and len({i[0] for i in allq}) == len(allq); print(len(allq), "new items; all checks pass")
