// Formula sheet for AEM (ECEN 203): module number → [name, LaTeX].
(window.FORMULAS = window.FORMULAS || {})["aem"] = {
  1: [
    ["Rectangular ↔ polar", String.raw`z = x + jy = r\angle\theta,\quad r = \sqrt{x^2+y^2},\quad \theta = \tan^{-1}\frac{y}{x}`],
    ["Euler's formula", String.raw`e^{j\theta} = \cos\theta + j\sin\theta`],
    ["Product and quotient (polar)", String.raw`z_1 z_2 = r_1r_2\angle(\theta_1+\theta_2),\qquad \frac{z_1}{z_2} = \frac{r_1}{r_2}\angle(\theta_1-\theta_2)`],
    ["De Moivre's theorem", String.raw`z^n = r^n\left(\cos n\theta + j\sin n\theta\right)`],
    ["n-th roots", String.raw`z^{1/n} = r^{1/n}\angle\frac{\theta + 2\pi k}{n},\quad k = 0,1,\dots,n-1`],
    ["Complex logarithm", String.raw`\ln z = \ln r + j(\theta + 2\pi k)`],
    ["Cauchy–Riemann equations", String.raw`u_x = v_y,\qquad u_y = -v_x`],
    ["Geometric series", String.raw`\sum_{n=0}^{\infty} z^n = \frac{1}{1-z},\quad |z|<1`]
  ],
  2: [
    ["Matrix product entry", String.raw`(AB)_{ij} = \sum_k a_{ik}b_{kj}`],
    ["2×2 determinant", String.raw`\begin{vmatrix} a & b\\ c & d\end{vmatrix} = ad - bc`],
    ["2×2 inverse", String.raw`A^{-1} = \frac{1}{ad-bc}\begin{bmatrix} d & -b\\ -c & a\end{bmatrix}`],
    ["Inverse by adjoint", String.raw`A^{-1} = \frac{\operatorname{adj}A}{\det A}`],
    ["Cramer's rule", String.raw`x_i = \frac{\det A_i}{\det A}`],
    ["Eigenvalues", String.raw`\det(A - \lambda I) = 0`],
    ["Trace and determinant", String.raw`\sum\lambda_i = \operatorname{tr}A,\qquad \prod\lambda_i = \det A`],
    ["Transpose of a product", String.raw`(AB)^T = B^TA^T,\qquad (AB)^{-1} = B^{-1}A^{-1}`]
  ],
  3: [
    ["Definition", String.raw`\mathcal{L}\{f(t)\} = F(s) = \int_0^\infty f(t)e^{-st}\,dt`],
    ["Basic pairs", String.raw`\mathcal{L}\{1\} = \frac1s,\quad \mathcal{L}\{t^n\} = \frac{n!}{s^{n+1}},\quad \mathcal{L}\{e^{at}\} = \frac{1}{s-a}`],
    ["Sine and cosine", String.raw`\mathcal{L}\{\sin\omega t\} = \frac{\omega}{s^2+\omega^2},\qquad \mathcal{L}\{\cos\omega t\} = \frac{s}{s^2+\omega^2}`],
    ["First shift (s-shift)", String.raw`\mathcal{L}\{e^{at}f(t)\} = F(s-a)`],
    ["Second shift (t-shift)", String.raw`\mathcal{L}\{f(t-a)u(t-a)\} = e^{-as}F(s)`],
    ["Derivatives", String.raw`\mathcal{L}\{f'\} = sF - f(0),\qquad \mathcal{L}\{f''\} = s^2F - sf(0) - f'(0)`],
    ["Multiplication by t", String.raw`\mathcal{L}\{t f(t)\} = -F'(s)`],
    ["Convolution", String.raw`\mathcal{L}\{f*g\} = F(s)\,G(s)`],
    ["Final value theorem", String.raw`\lim_{t\to\infty} f(t) = \lim_{s\to0} sF(s)`]
  ],
  4: [
    ["Fourier series", String.raw`f(t) = a_0 + \sum_{n=1}^{\infty}\left(a_n\cos n\omega_0t + b_n\sin n\omega_0t\right),\quad \omega_0 = \frac{2\pi}{T}`],
    ["Coefficients", String.raw`a_0 = \frac1T\int_T f\,dt,\quad a_n = \frac2T\int_T f\cos n\omega_0t\,dt,\quad b_n = \frac2T\int_T f\sin n\omega_0t\,dt`],
    ["Symmetry", String.raw`\text{even } f \Rightarrow b_n = 0,\qquad \text{odd } f \Rightarrow a_0 = a_n = 0`],
    ["Exponential form", String.raw`f(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0t},\quad c_n = \frac1T\int_T f(t)e^{-jn\omega_0t}\,dt`],
    ["Parseval (series)", String.raw`\frac1T\int_T |f|^2\,dt = \sum_{n=-\infty}^{\infty}|c_n|^2`],
    ["Fourier transform pair", String.raw`F(\omega) = \int_{-\infty}^{\infty} f(t)e^{-j\omega t}dt,\qquad f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}F(\omega)e^{j\omega t}d\omega`],
    ["Rectangular pulse", String.raw`\operatorname{rect}\!\left(\tfrac{t}{\tau}\right) \leftrightarrow \tau\,\operatorname{sinc}\!\left(\tfrac{\omega\tau}{2}\right)`],
    ["Time shift and modulation", String.raw`f(t-t_0)\leftrightarrow e^{-j\omega t_0}F(\omega),\qquad e^{j\omega_0t}f(t)\leftrightarrow F(\omega-\omega_0)`]
  ],
  5: [
    ["z-transform", String.raw`X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n}`],
    ["Basic pairs", String.raw`\delta[n]\leftrightarrow 1,\qquad u[n]\leftrightarrow \frac{z}{z-1},\qquad a^nu[n]\leftrightarrow\frac{z}{z-a},\ |z|>|a|`],
    ["Time shift", String.raw`x[n-k]\leftrightarrow z^{-k}X(z)`],
    ["Convolution", String.raw`x[n]*h[n]\leftrightarrow X(z)H(z)`],
    ["Transfer function", String.raw`H(z) = \frac{Y(z)}{X(z)}`],
    ["Stability (causal system)", String.raw`\text{all poles inside } |z| = 1`],
    ["DTFT", String.raw`X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]e^{-j\omega n} = X(z)\big|_{z=e^{j\omega}}`],
    ["DFT", String.raw`X[k] = \sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N}`]
  ],
  6: [
    ["Euler's method", String.raw`y_{n+1} = y_n + h\,f(x_n, y_n)`],
    ["Improved Euler (Heun)", String.raw`y^*_{n+1} = y_n + hf(x_n,y_n),\qquad y_{n+1} = y_n + \frac h2\left[f(x_n,y_n) + f(x_{n+1},y^*_{n+1})\right]`],
    ["RK4 slopes", String.raw`k_1 = f(x_n,y_n),\ k_2 = f\!\left(x_n+\tfrac h2, y_n+\tfrac h2k_1\right),\ k_3 = f\!\left(x_n+\tfrac h2, y_n+\tfrac h2k_2\right),\ k_4 = f(x_n+h, y_n+hk_3)`],
    ["RK4 update", String.raw`y_{n+1} = y_n + \frac h6\left(k_1 + 2k_2 + 2k_3 + k_4\right)`],
    ["Global error order", String.raw`\text{Euler } O(h),\quad \text{Heun } O(h^2),\quad \text{RK4 } O(h^4)`],
    ["Taylor series method", String.raw`y_{n+1} = y_n + hy'_n + \frac{h^2}{2}y''_n + \dots`]
  ],
  7: [
    ["Central difference, 2nd derivative", String.raw`u_{xx}\approx \frac{u_{i+1,j} - 2u_{i,j} + u_{i-1,j}}{h^2}`],
    ["Forward difference in time", String.raw`u_t \approx \frac{u_{i,j+1} - u_{i,j}}{k}`],
    ["Laplace equation (5-point)", String.raw`u_{i,j} = \tfrac14\left(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}\right)`],
    ["Heat equation, explicit", String.raw`u_{i,j+1} = r\,u_{i-1,j} + (1-2r)u_{i,j} + r\,u_{i+1,j},\quad r = \frac{c^2k}{h^2}\le\tfrac12`],
    ["Wave equation, explicit", String.raw`u_{i,j+1} = r^2(u_{i+1,j}+u_{i-1,j}) + 2(1-r^2)u_{i,j} - u_{i,j-1},\quad r = \frac{ck}{h}\le1`],
    ["PDE types", String.raw`Au_{xx}+2Bu_{xy}+Cu_{yy}:\ B^2-AC<0\ \text{elliptic},\ =0\ \text{parabolic},\ >0\ \text{hyperbolic}`]
  ],
  8: [
    ["Bisection", String.raw`c = \frac{a+b}{2},\qquad \text{keep the half where } f \text{ changes sign}`],
    ["Newton–Raphson", String.raw`x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}`],
    ["Secant method", String.raw`x_{n+1} = x_n - f(x_n)\frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}`],
    ["Lagrange interpolation", String.raw`P(x) = \sum_i y_i\prod_{j\ne i}\frac{x - x_j}{x_i - x_j}`],
    ["Central difference derivative", String.raw`f'(x)\approx\frac{f(x+h) - f(x-h)}{2h}`],
    ["Trapezoidal rule", String.raw`\int_a^b f\,dx \approx \frac h2\left[y_0 + 2(y_1+\dots+y_{n-1}) + y_n\right]`],
    ["Simpson's 1/3 rule (n even)", String.raw`\int_a^b f\,dx \approx \frac h3\left[y_0 + 4(y_1+y_3+\dots) + 2(y_2+y_4+\dots) + y_n\right]`],
    ["Simpson's 3/8 rule", String.raw`\int_{x_0}^{x_3} f\,dx \approx \frac{3h}{8}\left[y_0 + 3y_1 + 3y_2 + y_3\right]`]
  ]
};
