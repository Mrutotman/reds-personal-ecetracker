r"""Engineering Data Analysis (STAT 012) — full lesson text, one entry per module.
Every formula on a module's formula sheet is explained here, in the same notation."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson, FIGS

L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"Engineering decisions rest on data: yield of a process, lifetime of a component, noise on a measurement. This module covers how data are "
  r"collected — because a biased sample cannot be fixed by later analysis — and the numbers that summarise a data set."),
sec("1. How data are obtained",
  ul(r"<b>Retrospective study</b>: uses historical records. Cheap, but the variables you need may not have been recorded.",
     r"<b>Observational study</b>: watches the process without changing it. Shows association, not cause.",
     r"<b>Designed experiment</b>: deliberately changes the inputs (factors) and observes the output. The only way to establish cause and effect."),
  p(r"A <b>population</b> is every unit of interest; a <b>sample</b> is the part you measure. A number describing a population is a <b>parameter</b> "
    r"(\(\mu\), \(\sigma\)); one computed from a sample is a <b>statistic</b> (\(\bar x\), \(s\)).")),
sec("2. Sampling methods",
  tbl(["Method", "How", "Use when"],
      ["simple random", "every subset of size \\(n\\) equally likely", "population is homogeneous and listed"],
      ["stratified", "random sample from each subgroup (stratum)", "subgroups differ (shifts, product lines)"],
      ["systematic", "every \\(k\\)-th unit after a random start", "units come in sequence (production line)"],
      ["cluster", "randomly choose whole groups, measure all in them", "units are naturally grouped (boxes, barangays)"]),
  p(r"A quick sample size for surveys is Slovin's formula, with \(N\) the population size and \(e\) the margin of error:"),
  eq(r"n = \frac{N}{1 + Ne^2}"),
  p(r"For \(N = 2000\) and \(e = 0.05\): \(n = 2000/(1 + 5) = 333\).")),
FIGS,
sec("3. Measures of centre",
  eq(r"\bar x = \frac{\sum x}{n}"),
  p(r"The <b>median</b> is the middle value of the sorted data (the average of the two middle values when \(n\) is even); the <b>mode</b> is the most frequent. "
    r"The median resists outliers; the mean does not.")),
sec("4. Measures of spread",
  p(r"The sample variance divides by \(n - 1\) (not \(n\)) so that it is an unbiased estimate of the population variance:"),
  eq(r"s^2 = \frac{\sum(x - \bar x)^2}{n - 1},\qquad s = \sqrt{s^2}"),
  p(r"The coefficient of variation compares spread to size, so it can compare data in different units:"),
  eq(r"CV = \frac{s}{\bar x}\times100\%"),
  p(r"Quartiles split the sorted data into four parts; the interquartile range measures the spread of the middle half and drives the box plot:"),
  eq(r"IQR = Q_3 - Q_1"),
  p(r"Points beyond \(Q_1 - 1.5\,IQR\) or \(Q_3 + 1.5\,IQR\) are flagged as outliers.")),
tip("Key ideas", "Designed experiments show cause; observational studies show association.", "Sample variance divides by \\(n - 1\\).", "CV compares spread across units; IQR resists outliers."),
trap("Using the population formula (÷ n) on a sample.", "Reading a cluster sample as if it were stratified."),
ex("summary statistics", r"Data: 4, 7, 7, 9, 13. Find \(\bar x\), \(s\) and CV.",
   [r"\bar x &= \frac{40}{5} = 8", r"s^2 &= \frac{16 + 1 + 1 + 1 + 25}{4} = 11,\qquad s = 3.32", r"CV &= \frac{3.32}{8}\times100\% = 41.5\%"], r"\(\bar x = 8\), \(s = 3.32\), CV = 41.5%."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"Probability measures how likely an event is, on a scale from 0 (impossible) to 1 (certain). Counting rules find the number of equally likely "
  r"outcomes; the probability rules combine events."),
sec("1. Counting",
  p(r"<b>Multiplication rule</b>: if one step can be done in \(n_1\) ways and the next in \(n_2\), together they can be done in \(n_1n_2\) ways. "
    r"Choosing \(r\) of \(n\) distinct items:"),
  eq(r"{}_nP_r = \frac{n!}{(n - r)!}\ \ \text{(order matters)},\qquad \binom nr = \frac{n!}{r!\,(n - r)!}\ \ \text{(order does not)}"),
  p(r"Ask: does swapping two chosen items give a different outcome? Yes — permutation (a ranking, a code). No — combination (a committee, a sample).")),
sec("2. Probability rules",
  p(r"For equally likely outcomes, \(P(A) = \dfrac{\text{outcomes in }A}{\text{total outcomes}}\). Complement: \(P(A') = 1 - P(A)\). For 'A or B':"),
  eq(r"P(A\cup B) = P(A) + P(B) - P(A\cap B)"),
  p(r"The overlap is subtracted because it was counted twice; for mutually exclusive events it is zero. The probability of \(A\) given that \(B\) happened:"),
  eq(r"P(A|B) = \frac{P(A\cap B)}{P(B)}"),
  p(r"Rearranged, \(P(A\cap B) = P(A|B)P(B)\) — the multiplication rule. \(A\) and \(B\) are <b>independent</b> if \(P(A|B) = P(A)\), i.e. \(P(A\cap B) = P(A)P(B)\).")),
FIGS,
sec("3. Total probability and Bayes' theorem",
  p(r"If \(B_1, B_2, \dots\) split the sample space (for example, machines that make a part), then \(P(A) = \sum P(A|B_i)P(B_i)\). "
    r"Bayes' theorem reverses the conditioning — from 'defect given machine' to 'machine given defect':"),
  eq(r"P(B|A) = \frac{P(A|B)\,P(B)}{P(A)}"),
  p(r"A tree diagram makes both steps easy: multiply along branches, add the branches that end in \(A\).")),
tip("Key ideas", "Order matters ⇒ permutation; otherwise combination.", "Or: add, then subtract the overlap.", "Bayes = (one branch) ÷ (all branches leading to the evidence)."),
trap("Confusing \\(P(A|B)\\) with \\(P(B|A)\\).", "Treating mutually exclusive events as independent — they are dependent."),
ex("Bayes", r"Machine 1 makes 60% of parts with 2% defective; machine 2 makes 40% with 5% defective. A part is defective. Probability it came from machine 2?",
   [r"P(D) &= 0.60(0.02) + 0.40(0.05) = 0.032", r"P(M_2|D) &= \frac{0.40(0.05)}{0.032} = 0.625"], r"0.625."),
ex("counting", r"How many 5-card hands contain exactly 2 aces?", [r"\binom42\binom{48}{3} &= 6(17\,296) = 103\,776"], r"103 776."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"A random variable assigns a number to each outcome. When it can take only separate values (counts), it is discrete, and a "
  r"few standard distributions model most engineering counts: defects, arrivals, failures."),
sec("1. Mean and variance of a discrete variable",
  eq(r"\mu = E(X) = \sum x\,f(x),\qquad \sigma^2 = V(X) = \sum x^2f(x) - \mu^2"),
  p(r"\(f(x) = P(X = x)\) is the probability mass function; its values add to 1.")),
sec("2. Binomial",
  p(r"\(n\) independent trials, each a success with probability \(p\) (and \(q = 1 - p\)). The number of successes \(X\) has"),
  eq(r"P(X = x) = \binom nx p^x q^{n-x},\qquad \mu = np,\qquad \sigma^2 = npq"),
  p(r"Example uses: defective items in a sample of \(n\), bits in error in a packet.")),
sec("3. Geometric",
  p(r"The number of trials until the first success:"),
  eq(r"P(X = x) = q^{x-1}p,\qquad \mu = \frac1p")),
FIGS,
sec("4. Poisson",
  p(r"Counts of events in an interval of time or space when events occur independently at an average rate \(\lambda\):"),
  eq(r"P(X = x) = \frac{e^{-\lambda}\lambda^x}{x!},\qquad \mu = \sigma^2 = \lambda"),
  p(r"Scale \(\lambda\) to the interval asked: 3 calls per hour is \(\lambda = 1.5\) per half hour. A binomial with large \(n\) and small \(p\) "
    r"(say \(n \ge 20\), \(p \le 0.05\)) is approximated by a Poisson with \(\lambda = np\).")),
sec("5. Hypergeometric",
  p(r"Sampling <i>without replacement</i> from a lot of \(N\) items containing \(K\) defectives, choosing \(n\):"),
  eq(r"P(X = x) = \frac{\binom Kx\binom{N-K}{n-x}}{\binom Nn}"),
  p(r"When \(n\) is small compared with \(N\) (under about 10%), the binomial with \(p = K/N\) is a good approximation.")),
tip("Key ideas", "Fixed \\(n\\) trials ⇒ binomial; trials to first success ⇒ geometric.", "Rate over an interval ⇒ Poisson.", "Without replacement from a small lot ⇒ hypergeometric."),
trap("Forgetting to rescale \\(\\lambda\\) to the interval.", "Using binomial for draws without replacement from a small lot."),
ex("binomial", r"5% of chips are defective. In a sample of 10, find \(P(X \le 1)\).",
   [r"P(0) &= 0.95^{10} = 0.5987", r"P(1) &= 10(0.05)(0.95)^9 = 0.3151", r"P(X \le 1) &= 0.9139"], r"0.914."),
ex("Poisson", r"A link has on average 2 errors per minute. Probability of no error in 30 s?", [r"\lambda &= 1,\qquad P(0) = e^{-1} = 0.368"], r"0.368."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"Measurements such as voltage, length and lifetime can take any value in a range, so they are continuous. Probabilities become "
  r"areas under a density curve, and the normal curve is the most important of all."),
sec("1. Density and cumulative functions",
  p(r"For a continuous \(X\) with density \(f(x)\), \(P(a \le X \le b) = \int_a^b f(x)\,dx\); any single value has probability 0. "
    r"The cdf is \(F(x) = P(X \le x)\), with mean \(\mu = \int xf(x)\,dx\) and variance \(\sigma^2 = \int x^2f(x)\,dx - \mu^2\).")),
sec("2. The normal distribution",
  p(r"The bell curve with mean \(\mu\) and standard deviation \(\sigma\). Every normal is converted to the standard normal \(Z\) (mean 0, sd 1) by"),
  eq(r"Z = \frac{X - \mu}{\sigma}"),
  p(r"Then read \(\Phi(z) = P(Z \le z)\) from the table. Going backwards, the value at a given percentile is"),
  eq(r"x = \mu + z\sigma"),
  p(r"Rule of thumb: 68%, 95% and 99.7% of values lie within 1, 2 and 3 standard deviations. A binomial with \(np \ge 5\) and \(nq \ge 5\) "
    r"is approximately normal with \(\mu = np\), \(\sigma = \sqrt{npq}\); add or subtract 0.5 (continuity correction).")),
FIGS,
sec("3. The exponential distribution",
  p(r"Time between Poisson events, or lifetime with a constant failure rate \(\lambda\): \(f(x) = \lambda e^{-\lambda x}\), mean \(1/\lambda\). The tail is"),
  eq(r"P(X > x) = e^{-\lambda x}"),
  p(r"It is <b>memoryless</b>: a component that has survived 100 h is no more likely to fail in the next hour than a new one.")),
sec("4. The uniform distribution",
  p(r"Every value in \([a, b]\) equally likely, \(f(x) = 1/(b - a)\):"),
  eq(r"\mu = \frac{a + b}{2},\qquad \sigma^2 = \frac{(b - a)^2}{12}"),
  p(r"Quantisation error in an ADC is uniform over one step \(\Delta\), so its rms value is \(\Delta/\sqrt{12}\).")),
tip("Key ideas", "Standardize with \\(Z = (X - \\mu)/\\sigma\\).", "Percentile: \\(x = \\mu + z\\sigma\\).", "Exponential tail \\(e^{-\\lambda x}\\); uniform variance \\((b - a)^2/12\\)."),
trap("Using \\(\\sigma^2\\) instead of \\(\\sigma\\) in the denominator of \\(Z\\).", "Using \\(\\lambda\\) as the mean of the exponential — the mean is \\(1/\\lambda\\)."),
ex("normal", r"Resistors are \(N(100, 2^2)\) Ω. What fraction exceed 103 Ω?",
   [r"z &= \frac{103 - 100}{2} = 1.5", r"P &= 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668"], r"6.7%."),
ex("exponential", r"A component's mean life is 500 h. Probability it lasts beyond 800 h?", [r"\lambda &= \frac{1}{500},\qquad P = e^{-800/500} = 0.202"], r"0.202."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"Many engineering problems involve two or more random quantities at once — current and voltage, width and length of a part. "
  r"A joint distribution describes them together and tells us whether, and how strongly, they are related."),
sec("1. Joint, marginal and conditional",
  p(r"For discrete \(X, Y\), \(f(x, y) = P(X = x, Y = y)\). Summing out one variable gives the other's own distribution — the marginal:"),
  eq(r"f_X(x) = \sum_y f(x, y),\qquad f_Y(y) = \sum_x f(x, y)"),
  p(r"In a table, the marginals are the row and column totals. The conditional distribution is \(f_{Y|x}(y) = f(x, y)/f_X(x)\). "
    r"\(X\) and \(Y\) are <b>independent</b> when \(f(x, y) = f_X(x)f_Y(y)\) for every cell.")),
sec("2. Covariance and correlation",
  eq(r"\sigma_{XY} = \mathrm{Cov}(X, Y) = E(XY) - \mu_X\mu_Y,\qquad E(XY) = \sum\sum xy\,f(x, y)"),
  p(r"Covariance has awkward units, so it is scaled to the correlation coefficient:"),
  eq(r"\rho = \frac{\sigma_{XY}}{\sigma_X\sigma_Y},\qquad -1 \le \rho \le 1"),
  p(r"\(\rho\) measures <i>linear</i> association only. Independent variables have \(\rho = 0\), but \(\rho = 0\) does not prove independence.")),
FIGS,
sec("3. Linear combinations",
  p(r"For \(W = aX + bY\), the mean is \(a\mu_X + b\mu_Y\) and"),
  eq(r"V(aX + bY) = a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\,\sigma_{XY}"),
  p(r"For independent variables the covariance term drops. Variances always add, even for a difference: \(V(X - Y) = \sigma_X^2 + \sigma_Y^2\). "
    r"This is how tolerances stack: the gap between two parts varies more than either part.")),
tip("Key ideas", "Marginals are the row and column totals.", "\\(\\rho = \\sigma_{XY}/(\\sigma_X\\sigma_Y)\\).", "\\(V(aX + bY)\\) has \\(a^2\\), \\(b^2\\) and \\(2ab\\sigma_{XY}\\)."),
trap("Subtracting variances for \\(X - Y\\).", "Concluding independence from \\(\\rho = 0\\)."),
ex("tolerance stack", r"Shaft diameter has sd 0.03 mm, bore has sd 0.04 mm, independent. Find the sd of the clearance (bore − shaft).",
   [r"V &= 0.04^2 + 0.03^2 = 0.0025", r"\sigma &= 0.05\ \mathrm{mm}"], r"0.05 mm."),
ex("correlation", r"\(\sigma_{XY} = 6\), \(\sigma_X = 3\), \(\sigma_Y = 4\). Find \(\rho\).", [r"\rho &= \frac{6}{3(4)} = 0.5"], r"0.5 — moderate positive linear relation."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"A statistic computed from a sample changes from sample to sample. Its distribution — the sampling distribution — tells us how "
  r"far it is likely to be from the parameter, which is the foundation of every interval and test that follows."),
sec("1. The distribution of the sample mean",
  p(r"For random samples of size \(n\) from a population with mean \(\mu\) and sd \(\sigma\), \(\bar X\) has mean \(\mu\) and standard deviation"),
  eq(r"\sigma_{\bar X} = \frac{\sigma}{\sqrt n}"),
  p(r"called the <b>standard error</b>. Quadrupling \(n\) halves it. The <b>central limit theorem</b> says that for \(n\) large (about 30 or more), "
    r"\(\bar X\) is approximately normal whatever the population's shape, so"),
  eq(r"Z = \frac{\bar X - \mu}{\sigma/\sqrt n}")),
sec("2. The sample proportion",
  p(r"For \(\hat p = X/n\), the mean is \(p\) and the standard error is"),
  eq(r"\sigma_{\hat p} = \sqrt{\frac{p(1 - p)}{n}}"),
  p(r"It is approximately normal when \(np \ge 5\) and \(n(1 - p) \ge 5\).")),
FIGS,
sec("3. Point estimators",
  p(r"An estimator \(\hat\Theta\) of a parameter \(\theta\) is <b>unbiased</b> if \(E(\hat\Theta) = \theta\) (\(\bar X\) for \(\mu\), \(S^2\) for \(\sigma^2\)). "
    r"Among unbiased estimators, the one with the smallest variance is most efficient. Bias and variance are combined in the mean square error:"),
  eq(r"MSE(\hat\Theta) = V(\hat\Theta) + \mathrm{bias}^2,\qquad \mathrm{bias} = E(\hat\Theta) - \theta"),
  p(r"A slightly biased estimator with much smaller variance can have the lower MSE.")),
tip("Key ideas", "Standard error \\(\\sigma/\\sqrt n\\).", "CLT: \\(\\bar X\\) is normal for large \\(n\\).", "MSE = variance + bias²."),
trap("Using \\(\\sigma\\) instead of \\(\\sigma/\\sqrt n\\) for a question about the mean.", "Applying the CLT to a single observation."),
ex("CLT", r"Bulb life has \(\mu = 800\) h, \(\sigma = 40\) h. For \(n = 16\), find \(P(\bar X < 780)\).",
   [r"\sigma_{\bar X} &= \frac{40}{4} = 10", r"z &= \frac{780 - 800}{10} = -2,\qquad P = 0.0228"], r"0.0228."),
ex("proportion", r"\(p = 0.10\), \(n = 100\). Find the standard error of \(\hat p\).", [r"\sqrt{\frac{0.1(0.9)}{100}} &= 0.03"], r"0.03."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"A point estimate gives one number; a confidence interval gives a range likely to contain the parameter, with a stated confidence level. "
  r"Every interval here has the same shape: estimate ± (critical value) × (standard error)."),
sec("1. Mean, σ known",
  eq(r"\bar x \pm z_{\alpha/2}\frac{\sigma}{\sqrt n}"),
  tbl(["Confidence", "90%", "95%", "99%"], [r"\(z_{\alpha/2}\)", "1.645", "1.960", "2.576"]),
  p(r"'95% confidence' means that 95% of intervals built this way contain \(\mu\) — not that \(\mu\) has a 95% chance of being in this one.")),
sec("2. Mean, σ unknown",
  p(r"Replace \(\sigma\) by \(s\) and \(z\) by Student's \(t\) with \(n - 1\) degrees of freedom (wider tails for small samples):"),
  eq(r"\bar x \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt n}")),
FIGS,
sec("3. Proportion",
  eq(r"\hat p \pm z_{\alpha/2}\sqrt{\frac{\hat p\hat q}{n}},\qquad \hat q = 1 - \hat p")),
sec("4. Choosing the sample size",
  p(r"Set the margin of error \(E\) equal to the ± part and solve for \(n\) (always round up):"),
  eq(r"n = \left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2,\qquad n = \frac{z_{\alpha/2}^2\,pq}{E^2}"),
  p(r"For a proportion with no prior estimate use \(p = 0.5\), which gives the largest \(n\). A variance interval uses the \(\chi^2\) distribution: "
    r"\(\dfrac{(n - 1)s^2}{\chi^2_{\alpha/2}} \le \sigma^2 \le \dfrac{(n - 1)s^2}{\chi^2_{1-\alpha/2}}\).")),
tip("Key ideas", "Estimate ± critical value × standard error.", "σ unknown ⇒ \\(t\\) with \\(n - 1\\) df.", "Sample size: round up; \\(p = 0.5\\) if unknown."),
trap("Rounding \\(n\\) down.", "Using \\(z\\) with \\(s\\) for small samples."),
ex("t interval", r"\(n = 16\), \(\bar x = 52.0\), \(s = 4.0\). Find a 95% CI for \(\mu\) (\(t_{0.025,15} = 2.131\)).",
   [r"E &= 2.131\cdot\frac{4.0}{4} = 2.13", r"52.0 &\pm 2.13 \;\Rightarrow\; (49.87,\ 54.13)"], r"(49.9, 54.1)."),
ex("sample size", r"Estimate a defect rate within ±3% at 95% confidence, no prior estimate.", [r"n &= \frac{1.96^2(0.5)(0.5)}{0.03^2} = 1067.1"], r"1068 units."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
p(r"A hypothesis test decides whether data give enough evidence against a claim. It is how a new process, supplier or design is accepted "
  r"or rejected on data rather than opinion."),
sec("1. The framework",
  ul(r"<b>Null hypothesis</b> \(H_0\): the status quo, with an equals sign (\(\mu = 50\)).",
     r"<b>Alternative</b> \(H_1\): what you want evidence for (\(\mu \ne 50\), \(\mu > 50\) or \(\mu < 50\)).",
     r"<b>Type I error</b>: rejecting a true \(H_0\); its probability is the significance level \(\alpha\).",
     r"<b>Type II error</b>: failing to reject a false \(H_0\); probability \(\beta\). The <b>power</b> \(1 - \beta\) is the chance of detecting a real effect."),
  p(r"Power rises with sample size, with \(\alpha\), and with the size of the true difference.")),
sec("2. Test statistics",
  tbl(["Case", "Statistic"],
      [r"mean, \(\sigma\) known", r"\(z_0 = \dfrac{\bar x - \mu_0}{\sigma/\sqrt n}\)"],
      [r"mean, \(\sigma\) unknown", r"\(t_0 = \dfrac{\bar x - \mu_0}{s/\sqrt n}\), \(n - 1\) df"],
      ["proportion", r"\(z_0 = \dfrac{\hat p - p_0}{\sqrt{p_0q_0/n}}\)"]),
  p(r"Note that the proportion test uses \(p_0\) (the null value) in the standard error, not \(\hat p\). Two-sample versions replace the numerator by "
    r"\(\bar x_1 - \bar x_2\) and the standard error by \(\sqrt{\sigma_1^2/n_1 + \sigma_2^2/n_2}\).")),
FIGS,
sec("3. Deciding",
  p(r"<b>Critical-value method</b>: reject \(H_0\) if the statistic falls in the rejection region (two-sided at α = 0.05: \(|z_0| > 1.96\)). "
    r"<b>P-value method</b>: the P-value is the probability, if \(H_0\) were true, of a statistic at least as extreme as observed. For a two-sided z test"),
  eq(r"P = 2\left[1 - \Phi(|z_0|)\right]"),
  p(r"(one-sided: \(1 - \Phi(z_0)\) or \(\Phi(z_0)\)). Reject \(H_0\) when \(P \le \alpha\). A small P-value is strong evidence against \(H_0\); "
    r"failing to reject does not prove \(H_0\) true.")),
tip("Key ideas", "\\(H_0\\) has the equals sign.", "Reject when \\(P \\le \\alpha\\).", "Power \\(= 1 - \\beta\\); larger \\(n\\) ⇒ more power."),
trap("Writing 'accept \\(H_0\\)' — say 'fail to reject'.", "Doubling the P-value for a one-sided test."),
ex("z test", r"Claim \(\mu = 50\); \(n = 36\), \(\bar x = 51.5\), \(\sigma = 4.5\). Test two-sided at α = 0.05.",
   [r"z_0 &= \frac{51.5 - 50}{4.5/6} = 2.0", r"P &= 2[1 - \Phi(2.0)] = 2(0.0228) = 0.0456 \lt 0.05"], r"reject \(H_0\)."),
ex("proportion test", r"Claim \(p_0 = 0.10\); 18 defectives in 120. Test \(H_1: p > 0.10\) at α = 0.05.",
   [r"\hat p &= 0.15,\qquad z_0 = \frac{0.15 - 0.10}{\sqrt{0.1(0.9)/120}} = 1.83 \gt 1.645"], r"reject \(H_0\): the defect rate has risen."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"Regression fits a straight line through paired data so that one variable can be predicted from the other — calibration curves, "
  r"temperature coefficients, load lines. Correlation measures how well the line fits."),
sec("1. The least-squares line",
  p(r"The line \(\hat y = \hat\beta_0 + \hat\beta_1x\) minimises the sum of squared vertical errors. With the sums"),
  eq(r"S_{xx} = \sum x^2 - \frac{(\sum x)^2}{n},\qquad S_{xy} = \sum xy - \frac{\sum x\sum y}{n},\qquad S_{yy} = \sum y^2 - \frac{(\sum y)^2}{n}"),
  p(r"the slope and intercept are"),
  eq(r"\hat\beta_1 = \frac{S_{xy}}{S_{xx}},\qquad \hat\beta_0 = \bar y - \hat\beta_1\bar x"),
  p(r"The line always passes through \((\bar x, \bar y)\). The slope is the change in \(y\) per unit change in \(x\). Do not extrapolate far beyond the data.")),
FIGS,
sec("2. Correlation and goodness of fit",
  eq(r"r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}},\qquad R^2 = 1 - \frac{SS_E}{SS_T}"),
  where(("SS_T", "\\(S_{yy}\\), total variation of \\(y\\)"), ("SS_E", "\\(\\sum(y - \\hat y)^2\\), variation left unexplained by the line")),
  p(r"\(R^2\) is the fraction of the variation in \(y\) explained by the line; for simple regression \(R^2 = r^2\). The sign of \(r\) matches the slope.")),
sec("3. Error variance and testing the slope",
  p(r"The scatter of points about the line estimates the error variance (two parameters were fitted, so divide by \(n - 2\)):"),
  eq(r"\hat\sigma^2 = \frac{SS_E}{n - 2},\qquad SS_E = SS_T - \hat\beta_1S_{xy}"),
  p(r"To test whether \(y\) really depends on \(x\) (\(H_0: \beta_1 = 0\)), use \(t_0 = \hat\beta_1\big/\sqrt{\hat\sigma^2/S_{xx}}\) with \(n - 2\) df. "
    r"Residual plots should show no pattern; a curve means the straight-line model is wrong.")),
tip("Key ideas", "\\(\\hat\\beta_1 = S_{xy}/S_{xx}\\), line through \\((\\bar x, \\bar y)\\).", "\\(R^2 = r^2\\) = fraction explained.", "\\(\\hat\\sigma^2\\) divides by \\(n - 2\\)."),
trap("Reading correlation as causation.", "Swapping \\(x\\) and \\(y\\) — the regression of \\(x\\) on \\(y\\) is a different line."),
ex("fit a line", r"\(n = 5\), \(\sum x = 15\), \(\sum y = 40\), \(\sum xy = 140\), \(\sum x^2 = 55\). Find the line.",
   [r"S_{xx} &= 55 - \frac{225}{5} = 10,\qquad S_{xy} = 140 - \frac{15(40)}{5} = 20", r"\hat\beta_1 &= 2,\qquad \hat\beta_0 = 8 - 2(3) = 2"], r"\(\hat y = 2 + 2x\)."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
p(r"A designed experiment changes inputs on purpose to see their effect on an output. Analysis of variance (ANOVA) then decides whether "
  r"differences between treatment means are real or just noise."),
sec("1. Principles of design",
  ul(r"<b>Randomization</b>: assign runs in random order so unknown effects (drift, warm-up) average out.",
     r"<b>Replication</b>: repeat each treatment to estimate the experimental error.",
     r"<b>Blocking</b>: group runs that share a nuisance factor (same batch, same day) and compare treatments within blocks.")),
sec("2. One-way ANOVA",
  p(r"With \(a\) treatments and \(N\) observations in total, the total variation splits into variation between treatments and within them:"),
  eq(r"SS_T = SS_{Tr} + SS_E"),
  p(r"Divide each by its degrees of freedom to get mean squares, then compare them:"),
  eq(r"MS_{Tr} = \frac{SS_{Tr}}{a - 1},\qquad MS_E = \frac{SS_E}{N - a},\qquad F_0 = \frac{MS_{Tr}}{MS_E}"),
  p(r"If all treatment means are equal, \(F_0\) is near 1. Reject equality when \(F_0 > F_{\alpha,\,a-1,\,N-a}\). Computing: "
    r"\(SS_T = \sum y^2 - \dfrac{y_{..}^2}{N}\), \(SS_{Tr} = \sum\dfrac{y_{i.}^2}{n} - \dfrac{y_{..}^2}{N}\).")),
FIGS,
sec("3. 2ᵏ factorial designs",
  p(r"Each of \(k\) factors is run at a low (−) and a high (+) level, in every combination:"),
  eq(r"\text{runs per replicate} = 2^k"),
  p(r"A main effect is the average change in response when the factor goes from low to high:"),
  eq(r"\text{effect} = \bar y_+ - \bar y_-"),
  p(r"An <b>interaction</b> exists when the effect of one factor depends on the level of another. Factorials find interactions that "
    r"one-factor-at-a-time testing misses, with fewer runs.")),
tip("Key ideas", "Randomize, replicate, block.", "\\(F_0 = MS_{Tr}/MS_E\\); large ⇒ means differ.", "\\(2^k\\) runs; effect = mean at + minus mean at −."),
trap("Dividing sums of squares by \\(a\\) and \\(N\\) instead of \\(a - 1\\) and \\(N - a\\).", "Calling a significant F proof that every pair of means differs."),
ex("ANOVA", r"\(a = 3\) treatments, \(N = 15\), \(SS_{Tr} = 60\), \(SS_E = 48\). Test at α = 0.05 (\(F_{0.05,2,12} = 3.89\)).",
   [r"MS_{Tr} &= 30,\qquad MS_E = \frac{48}{12} = 4", r"F_0 &= 7.5 \gt 3.89"], r"the treatment means differ."),
ex("factorial effect", r"In a 2² design the responses at A low are 20 and 24, at A high 30 and 34. Find the effect of A.", [r"\bar y_+ - \bar y_- &= 32 - 22 = 10"], r"10 units."),
)
