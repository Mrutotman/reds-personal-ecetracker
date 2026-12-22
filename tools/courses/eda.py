r"""Build content/eda/course.js — Engineering Data Analysis (STAT 012).
  python3 tools/courses/eda.py
References: Montgomery & Runger, Applied Statistics and Probability for Engineers; Walpole et al., Probability & Statistics for Engineers & Scientists.
Answers use scipy.stats (exact quantiles), so values may differ from table lookups in the 3rd–4th digit.
"""
import math, sys
from pathlib import Path
from statistics import mean, stdev, median
from scipy import stats as st
sys.path.insert(0, str(Path(__file__).parent))
from common import box, fgrid, assemble, sig

M, C, T = {}, {}, {n: [] for n in range(1, 11)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def num(q, right, wrong, unit, sol): return ("num", q, right, wrong, unit, sol)
A = lambda v: f"<span class='ans'>{sig(v)}</span>"
Phi, z_ = st.norm.cdf, st.norm.ppf
lst = lambda xs: ", ".join(sig(x) for x in xs)

# ═══ M1 ═══
M[1] = dict(title="Obtaining data: surveys, sampling methods, experiments", short="Data collection, descriptive stats", ref="Montgomery & Runger Ch. 1, 6",
  goals=["Tell apart retrospective, observational and designed studies.", "Choose a sampling method: simple random, stratified, systematic, cluster.", "Compute mean, median, mode, variance, standard deviation and percentiles."],
  lesson=r"""
<h3>1. Getting data</h3><p>Three ways: a <b>retrospective study</b> (use historical records), an <b>observational study</b> (watch without interfering), a <b>designed experiment</b> (deliberately change factors; the only way to show cause). A <b>population</b> is everything of interest; a <b>sample</b> is the part measured. Parameters (μ, σ) describe populations; statistics (x̄, s) describe samples.</p>
<h3>2. Sampling methods</h3><ul><li><b>Simple random</b>: every sample of size n is equally likely.</li><li><b>Stratified</b>: split into groups (strata) and sample each.</li><li><b>Systematic</b>: every k-th item after a random start.</li><li><b>Cluster</b>: randomly pick whole groups and measure everything in them.</li><li><b>Convenience</b>: whoever is handy (biased).</li></ul>
<p>Slovin's formula for sample size: \(n=\dfrac{N}{1+Ne^2}\).</p>
<h3>3. Describing data</h3>
\[\bar x=\frac{\sum x_i}{n},\qquad s^2=\frac{\sum(x_i-\bar x)^2}{n-1},\qquad CV=\frac{s}{\bar x}\times100\%\]
<p>Median: middle value of sorted data. Mode: most frequent. Range = max − min. IQR = Q3 − Q1; outliers lie beyond 1.5·IQR from the quartiles. Skewed right: mean &gt; median.</p>
""" + box("example", "Worked example", r"""<p>Data 4, 7, 7, 9, 13: \(\bar x=8\), median 7, mode 7, \(s^2=\frac{16+1+1+1+25}{4}=11\), \(s=\)<span class="ans">3.317</span>.</p>"""),
  formulas=fgrid([("Mean", r"\bar x=\frac{\sum x}{n}"), ("Sample variance", r"s^2=\frac{\sum(x-\bar x)^2}{n-1}"), ("CV", r"\frac s{\bar x}\times100\%"), ("IQR", r"Q_3-Q_1"), ("Slovin", r"n=\frac N{1+Ne^2}")]))
C[1] = [
 (r"The only study type that can establish cause and effect is a", ["designed experiment", "observational study", "retrospective study", "survey"], r"Factors are controlled."),
 (r"Dividing a population into groups and sampling from each group is", ["stratified sampling", "cluster sampling", "systematic sampling", "convenience sampling"], r"Every stratum represented."),
 (r"Selecting every 10th unit off a production line is", ["systematic sampling", "simple random sampling", "cluster sampling", "stratified sampling"], r"Fixed interval."),
 (r"Randomly picking whole boxes and testing every part in them is", ["cluster sampling", "stratified sampling", "systematic sampling", "quota sampling"], r"Groups are the units."),
 (r"A numerical summary of a population is called a", ["parameter", "statistic", "sample", "variable"], r"μ, σ, p."),
 (r"The sample variance divides by n − 1 because", ["it makes s² an unbiased estimator of σ²", "it is easier", "it makes s² larger always", "the mean is known"], r"Degrees of freedom."),
 (r"For data skewed to the right, usually", ["mean > median", "mean < median", "mean = median", "mode > mean"], r"Tail pulls the mean."),
 (r"The measure of center least affected by outliers is the", ["median", "mean", "range", "standard deviation"], r"Resistant."),
 (r"The interquartile range is", [r"\(Q_3-Q_1\)", r"max − min", r"\(Q_2-Q_1\)", r"\(\bar x-Q_1\)"], r"Middle 50%."),
 (r"A box plot displays", ["the five-number summary", "the mean and SD only", "a frequency polygon", "a regression line"], r"Min, Q1, median, Q3, max."),
 (r"Gender of respondents is a", ["qualitative (categorical) variable", "continuous variable", "discrete numeric variable", "ratio variable"], r"Categories."),
 (r"The coefficient of variation is useful for comparing", ["variability of data with different units or means", "means only", "medians", "sample sizes"], r"Relative spread."),
]
def dataset(r, n=None):
    n = n or r.choice([5, 6, 7, 8])
    return [r.choice(range(2, 40)) for _ in range(n)]
@tpl(1)
def t_mean(r):
    xs = dataset(r); m = mean(xs)
    return num(f"Mean of the data {lst(xs)}:", m, [median(xs) if median(xs) != m else m + 1, sum(xs) / (len(xs) - 1), m * 1.1 + 0.5], None, f"\\(\\bar x=\\sum x/n={sum(xs)}/{len(xs)}=\\){A(m)}.")
@tpl(1)
def t_sd(r):
    xs = dataset(r); s = stdev(xs); sp = math.sqrt(sum((x - mean(xs)) ** 2 for x in xs) / len(xs))
    if abs(s - sp) < 1e-9: xs[0] += 3; s = stdev(xs); sp = math.sqrt(sum((x - mean(xs)) ** 2 for x in xs) / len(xs))
    return num(f"Sample standard deviation of {lst(xs)}:", s, [sp, s * s, s / math.sqrt(len(xs))], None, f"\\(s=\\sqrt{{\\sum(x-\\bar x)^2/(n-1)}}=\\){A(s)} (population formula would give {sig(sp)}).")
@tpl(1)
def t_median(r):
    xs = dataset(r, r.choice([6, 8])); md = median(xs)
    return num(f"Median of {lst(xs)}:", md, [mean(xs) if mean(xs) != md else md + 1, sorted(xs)[len(xs) // 2 - 1] if sorted(xs)[len(xs) // 2 - 1] != md else md + 2, xs[len(xs) // 2] + 0.5], None,
               f"Sort: {lst(sorted(xs))}; even n, average the middle two: {A(md)}.")
@tpl(1)
def t_cv(r):
    m, s = r.choice([50, 80, 120, 250]), r.choice([4, 6, 9, 15]); cv = s / m * 100
    return num(f"A sample has mean {m} and standard deviation {s}. Coefficient of variation (%):", cv, [m / s, s * s / m * 100, cv / 10], None, f"\\(CV=s/\\bar x\\times100=\\){A(cv)}%.")
@tpl(1)
def t_slovin(r):
    N, e = r.choice([500, 1000, 2500, 10000]), r.choice([0.05, 0.03, 0.1]); n = N / (1 + N * e * e)
    return num(f"Using Slovin's formula, the sample size for a population of {N} at {int(e * 100)}% margin of error is", math.ceil(n), [math.ceil(N * e * e), math.ceil(N / (1 + e)), math.ceil(n / 2)], None, f"\\(n=N/(1+Ne^2)={sig(n)}\\), round up to {A(math.ceil(n))}.")
@tpl(1)
def t_iqr(r):
    q1, q3 = r.choice([20, 25, 30]), r.choice([40, 45, 50]); up = q3 + 1.5 * (q3 - q1)
    return num(f"Data have Q1 = {q1} and Q3 = {q3}. The upper fence for outliers is", up, [q3 + (q3 - q1), q3 + 3 * (q3 - q1), q3 - q1], None, f"\\(Q_3+1.5\\,IQR={q3}+1.5({q3 - q1})=\\){A(up)}.")

# ═══ M2 ═══
M[2] = dict(title="Probability: rules, counting, Bayes", short="Probability, counting, Bayes", ref="Montgomery & Runger Ch. 2",
  goals=["Count outcomes with the multiplication rule, permutations and combinations.", "Apply addition, multiplication and complement rules; independence.", "Use total probability and Bayes' theorem."],
  lesson=r"""
<h3>1. Counting</h3>\[{}_nP_r=\frac{n!}{(n-r)!},\qquad {}_nC_r=\binom nr=\frac{n!}{r!(n-r)!}\]<p>Order matters → permutation; order doesn't → combination. Circular arrangements \((n-1)!\). Repeated letters: \(\frac{n!}{n_1!n_2!\cdots}\).</p>
<h3>2. Rules</h3><p>\(P(A\cup B)=P(A)+P(B)-P(A\cap B)\). Complement \(P(A')=1-P(A)\). Conditional \(P(A|B)=\frac{P(A\cap B)}{P(B)}\). Independent: \(P(A\cap B)=P(A)P(B)\). Mutually exclusive: \(P(A\cap B)=0\).</p>
<h3>3. Bayes</h3>\[P(B_i|A)=\frac{P(A|B_i)P(B_i)}{\sum_j P(A|B_j)P(B_j)}\]
""" + box("example", "Worked example", r"""<p>Machines A and B make 60% and 40% of parts, with 2% and 5% defective. A part is defective: \(P(B|D)=\frac{0.4(0.05)}{0.6(0.02)+0.4(0.05)}=\frac{0.02}{0.032}=\)<span class="ans">0.625</span>.</p>"""),
  formulas=fgrid([("Permutation", r"{}_nP_r=\frac{n!}{(n-r)!}"), ("Combination", r"\binom nr=\frac{n!}{r!(n-r)!}"), ("Addition", r"P(A\cup B)=P(A)+P(B)-P(A\cap B)"), ("Conditional", r"P(A|B)=\frac{P(A\cap B)}{P(B)}"), ("Bayes", r"P(B|A)=\frac{P(A|B)P(B)}{P(A)}")]))
C[2] = [
 (r"Two events are mutually exclusive if", [r"\(P(A\cap B)=0\)", r"\(P(A\cap B)=P(A)P(B)\)", r"\(P(A)=P(B)\)", r"\(P(A\cup B)=1\)"], r"Can't both happen."),
 (r"Two events are independent if", [r"\(P(A\cap B)=P(A)P(B)\)", r"\(P(A\cap B)=0\)", r"\(P(A|B)=P(B)\)", r"\(P(A)+P(B)=1\)"], r"Knowing one tells nothing about the other."),
 (r"Choosing a committee where order does not matter uses", ["combinations", "permutations", "the multiplication rule only", "Bayes' theorem"], r"\(\binom nr\)."),
 (r"The number of ways to seat n people around a round table is", [r"\((n-1)!\)", r"\(n!\)", r"\(n^2\)", r"\(n!/2\) always"], r"Rotations are the same."),
 (r"A probability must lie between", ["0 and 1 inclusive", "−1 and 1", "0 and 100", "1 and ∞"], r"Axiom."),
 (r"\(P(A')\) equals", [r"\(1-P(A)\)", r"\(P(A)\)", r"\(1+P(A)\)", "0"], r"Complement rule."),
 (r"Bayes' theorem is used to", ["update probabilities given new evidence", "count arrangements", "find the mean", "test hypotheses only"], r"Reverse conditioning."),
 (r"The sample space of tossing two coins has", ["4 outcomes", "2 outcomes", "3 outcomes", "8 outcomes"], r"HH, HT, TH, TT."),
 (r"\(\binom n0\) equals", ["1", "0", "n", "n!"], r"One way to choose none."),
 (r"\(\binom nr\) equals", [r"\(\binom n{n-r}\)", r"\(\binom rn\)", r"\({}_nP_r\)", r"\(n^r\)"], r"Symmetry."),
 (r"If P(A) = 0.3 and P(B) = 0.4 and they are independent, \(P(A\cap B)\) is", ["0.12", "0.7", "0.58", "0"], r"Multiply."),
 (r"The law of total probability requires the conditioning events to", ["partition the sample space", "be independent", "be equal", "be complements of A"], r"Mutually exclusive and exhaustive."),
]
@tpl(2)
def t_perm(r):
    n, k = r.choice([5, 6, 7, 8, 10]), r.choice([2, 3, 4]); p = math.perm(n, k)
    return num(f"In how many ways can {k} officers (president, VP, …) be chosen from {n} members?", p, [math.comb(n, k), n ** k, math.factorial(n)], None, f"Order matters: \\({{}}_{{{n}}}P_{{{k}}}=\\){A(p)}.")
@tpl(2)
def t_comb(r):
    n, k = r.choice([6, 8, 10, 12, 15]), r.choice([2, 3, 4, 5]); c = math.comb(n, k)
    return num(f"How many {k}-member committees can be formed from {n} people?", c, [math.perm(n, k), math.comb(n, k - 1), n * k], None, f"\\(\\binom{{{n}}}{{{k}}}=\\){A(c)}.")
@tpl(2)
def t_bayes(r):
    pa, da, db = r.choice([0.5, 0.6, 0.7]), r.choice([0.01, 0.02, 0.03]), r.choice([0.04, 0.05, 0.06]); pb = 1 - pa
    pB = pb * db / (pa * da + pb * db)
    return num(f"Machine A makes {int(pa * 100)}% of parts ({sig(da * 100)}% defective); machine B makes the rest ({sig(db * 100)}% defective). Given a defective part, P(it came from B):", pB, [pb * db, db, 1 - pB], None,
               f"\\(P(B|D)=\\dfrac{{{sig(pb)}({db})}}{{{pa}({da})+{sig(pb)}({db})}}=\\){A(pB)}.")
@tpl(2)
def t_union(r):
    a, b, ab = r.choice([0.4, 0.5, 0.6]), r.choice([0.3, 0.35, 0.45]), r.choice([0.1, 0.15, 0.2]); u = a + b - ab
    return num(f"P(A) = {a}, P(B) = {b}, P(A∩B) = {ab}. Find P(A∪B).", u, [a + b, a * b, 1 - u], None, f"\\(P(A\\cup B)={a}+{b}-{ab}=\\){A(u)}.")
@tpl(2)
def t_cond(r):
    ab, b = r.choice([0.1, 0.12, 0.2]), r.choice([0.3, 0.4, 0.5]); c = ab / b
    return num(f"P(A∩B) = {ab} and P(B) = {b}. Find P(A|B).", c, [ab * b, b / ab / 10, ab], None, f"\\(P(A|B)=P(A\\cap B)/P(B)=\\){A(c)}.")
@tpl(2)
def t_atleast(r):
    p, n = r.choice([0.1, 0.2, 0.05, 0.3]), r.choice([3, 4, 5]); q = 1 - (1 - p) ** n
    return num(f"Each of {n} independent components fails with probability {p}. P(at least one fails):", q, [n * p, p ** n, (1 - p) ** n], None, f"\\(1-(1-p)^n=\\){A(q)}.")

# ═══ M3 ═══
M[3] = dict(title="Discrete distributions: binomial, Poisson, hypergeometric", short="Discrete distributions", ref="Montgomery & Runger Ch. 3",
  goals=["Compute mean and variance of a discrete random variable.", "Use the binomial, Poisson, geometric and hypergeometric distributions.", "Approximate binomial with Poisson when n is large and p small."],
  lesson=r"""
<p>Discrete r.v.: \(E(X)=\sum xf(x)\), \(V(X)=\sum x^2f(x)-\mu^2\).</p>
<table><tr><th>Distribution</th><th>f(x)</th><th>Mean</th><th>Variance</th></tr>
<tr><td>Binomial(n, p)</td><td>\(\binom nx p^x(1-p)^{n-x}\)</td><td>np</td><td>np(1−p)</td></tr>
<tr><td>Poisson(λ)</td><td>\(\dfrac{e^{-\lambda}\lambda^x}{x!}\)</td><td>λ</td><td>λ</td></tr>
<tr><td>Geometric(p)</td><td>\((1-p)^{x-1}p\)</td><td>1/p</td><td>(1−p)/p²</td></tr>
<tr><td>Hypergeometric(N, K, n)</td><td>\(\dfrac{\binom Kx\binom{N-K}{n-x}}{\binom Nn}\)</td><td>nK/N</td><td>—</td></tr></table>
<p>Binomial: fixed n independent trials, same p. Hypergeometric: sampling <i>without</i> replacement from a finite lot. Poisson: counts per interval; λ scales with interval length.</p>
""" + box("example", "Worked example", r"""<p>Defects average 2 per board. P(no defects) \(=e^{-2}=\)<span class="ans">0.1353</span>.</p>"""),
  formulas=fgrid([("Binomial", r"\binom nx p^x q^{n-x}"), ("Poisson", r"\frac{e^{-\lambda}\lambda^x}{x!}"), ("Geometric", r"q^{x-1}p"), ("Hypergeometric", r"\frac{\binom Kx\binom{N-K}{n-x}}{\binom Nn}"), ("Binomial mean/var", r"np,\ npq")]))
C[3] = [
 (r"For a Poisson distribution, the mean and variance are", ["equal", "mean > variance", "variance = mean²", "unrelated"], r"Both λ."),
 (r"Sampling without replacement from a small lot uses the", ["hypergeometric distribution", "binomial distribution", "Poisson distribution", "normal distribution"], r"Probabilities change each draw."),
 (r"The number of trials until the first success follows a", ["geometric distribution", "binomial distribution", "Poisson distribution", "uniform distribution"], r"Waiting for success."),
 (r"The binomial variance is", [r"\(np(1-p)\)", r"\(np\)", r"\(\sqrt{np}\)", r"\(n^2p\)"], r"Standard."),
 (r"Poisson approximates binomial well when", ["n is large and p small", "n is small", "p = 0.5", "p is large"], r"λ = np."),
 (r"A binomial experiment requires", ["a fixed number of independent trials with the same p", "sampling without replacement", "continuous outcomes", "varying p"], r"Bernoulli trials."),
 (r"Calls arriving at a switchboard per minute are often modeled as", ["Poisson", "binomial", "normal", "exponential"], r"Counts in time."),
 (r"The mean of a geometric distribution is", [r"\(1/p\)", r"\(p\)", r"\((1-p)/p\)", r"\(np\)"], r"Expected trials."),
 (r"The sum of all probabilities of a discrete distribution is", ["1", "0", "the mean", "n"], r"Normalization."),
 (r"If λ is 3 per hour, the mean count in 2 hours is", ["6", "3", "1.5", "9"], r"Scale with time."),
 (r"The binomial distribution is symmetric when", ["p = 0.5", "p = 0.1", "n is odd", "never"], r"Equal chances."),
 (r"The expected value of a fair die roll is", ["3.5", "3", "4", "6"], r"(1+…+6)/6."),
]
@tpl(3)
def t_binom(r):
    n, p, x = r.choice([5, 8, 10, 12]), r.choice([0.1, 0.2, 0.3, 0.5]), r.choice([1, 2, 3]); v = st.binom.pmf(x, n, p)
    return num(f"A process has {sig(p * 100)}% defectives. In a sample of {n}, P(exactly {x} defective):", v, [st.binom.cdf(x, n, p), p ** x, math.comb(n, x) * p ** x], None, f"\\(\\binom{{{n}}}{{{x}}}{p}^{{{x}}}({sig(1 - p)})^{{{n - x}}}=\\){A(v)}.")
@tpl(3)
def t_pois(r):
    lam, x = r.choice([1, 2, 3, 4, 2.5]), r.choice([0, 1, 2, 3]); v = st.poisson.pmf(x, lam)
    return num(f"Flaws occur at an average of {lam} per sheet (Poisson). P(exactly {x} flaws on a sheet):", v, [st.poisson.cdf(x, lam) if x else 1 - v, lam ** x / math.factorial(x), math.exp(-lam) * lam], None, f"\\(e^{{-{lam}}}{lam}^{{{x}}}/{x}!=\\){A(v)}.")
@tpl(3)
def t_poisscale(r):
    lam, t_ = r.choice([2, 3, 4]), r.choice([0.5, 2, 3]); L = lam * t_; v = 1 - st.poisson.pmf(0, L)
    return num(f"Messages arrive at {lam} per minute (Poisson). P(at least one in {t_} min):", v, [1 - math.exp(-lam), math.exp(-L), L / 10], None, f"\\(\\lambda={sig(L)}\\); \\(1-e^{{-\\lambda}}=\\){A(v)}.")
@tpl(3)
def t_hyper(r):
    N, K, n, x = r.choice([20, 25, 30]), r.choice([3, 4, 5]), r.choice([4, 5]), r.choice([0, 1]); v = st.hypergeom.pmf(x, N, K, n)
    return num(f"A lot of {N} parts has {K} defective. {n} are drawn without replacement. P(exactly {x} defective):", v, [st.binom.pmf(x, n, K / N), K / N, 1 - v], None,
               f"\\(\\binom{{{K}}}{{{x}}}\\binom{{{N - K}}}{{{n - x}}}/\\binom{{{N}}}{{{n}}}=\\){A(v)}.")
@tpl(3)
def t_geom(r):
    p, x = r.choice([0.1, 0.2, 0.25, 0.3]), r.choice([2, 3, 4, 5]); v = (1 - p) ** (x - 1) * p
    return num(f"Each test passes with probability {p}. P(the first pass is on trial {x}):", v, [(1 - p) ** x * p, p ** x, 1 - (1 - p) ** x], None, f"\\((1-p)^{{x-1}}p=\\){A(v)}.")
@tpl(3)
def t_binvar(r):
    n, p = r.choice([20, 50, 100, 400]), r.choice([0.1, 0.2, 0.5]); s = math.sqrt(n * p * (1 - p))
    return num(f"For a binomial with n = {n} and p = {p}, the standard deviation is", s, [n * p * (1 - p), math.sqrt(n * p), n * p], None, f"\\(\\sqrt{{np(1-p)}}=\\){A(s)}.")

# ═══ M4 ═══
M[4] = dict(title="Continuous distributions: normal, exponential", short="Normal, exponential", ref="Montgomery & Runger Ch. 4",
  goals=["Use pdfs and cdfs of continuous random variables.", "Standardize and find normal probabilities and percentiles.", "Use the exponential and uniform distributions; normal approximation to binomial."],
  lesson=r"""
<p>Continuous: \(P(a\le X\le b)=\int_a^bf(x)dx\); \(P(X=a)=0\). Uniform(a, b): mean \((a+b)/2\), variance \((b-a)^2/12\).</p>
<p>Normal: standardize \(Z=\dfrac{X-\mu}{\sigma}\) and use \(\Phi(z)\). Empirical rule: 68–95–99.7% within 1, 2, 3 σ. Percentile: \(x=\mu+z\sigma\).</p>
<p>Exponential (time between Poisson events): \(f(x)=\lambda e^{-\lambda x}\), \(P(X>x)=e^{-\lambda x}\), mean \(1/\lambda\); memoryless.</p>
<p>Normal approximation to binomial (np ≥ 5, n(1−p) ≥ 5): \(\mu=np\), \(\sigma=\sqrt{np(1-p)}\), use a ±0.5 continuity correction.</p>
""" + box("example", "Worked example", r"""<p>Resistances are N(100, 2²) Ω. \(P(X>103)=1-\Phi(1.5)=\)<span class="ans">0.0668</span>.</p>"""),
  formulas=fgrid([("Standardize", r"Z=\frac{X-\mu}\sigma"), ("Percentile", r"x=\mu+z\sigma"), ("Exponential tail", r"P(X>x)=e^{-\lambda x}"), ("Uniform", r"\mu=\frac{a+b}2,\ \sigma^2=\frac{(b-a)^2}{12}")]))
C[4] = [
 (r"For a continuous random variable, P(X = a) is", ["0", "f(a)", "1", "undefined"], r"No area at a point."),
 (r"About what percent of normal data lie within ±2σ of the mean?", ["95%", "68%", "99.7%", "50%"], r"Empirical rule."),
 (r"The standard normal distribution has", ["mean 0 and SD 1", "mean 1 and SD 0", "mean 0 and SD 0", "mean 1 and SD 1"], r"Z."),
 (r"The exponential distribution is", ["memoryless", "symmetric", "bounded", "discrete"], r"\(P(X>s+t|X>s)=P(X>t)\)."),
 (r"The mean of an exponential distribution with rate λ is", [r"\(1/\lambda\)", r"\(\lambda\)", r"\(\lambda^2\)", r"\(e^{-\lambda}\)"], r"Mean time between events."),
 (r"The total area under any pdf is", ["1", "0", "the mean", "∞"], r"Normalization."),
 (r"A continuity correction is used when", ["approximating a discrete distribution with a continuous one", "data are skewed", "σ is unknown", "n is small"], r"±0.5."),
 (r"The normal curve is symmetric about its", ["mean", "standard deviation", "variance", "first quartile"], r"Bell shape."),
 (r"\(\Phi(0)\) equals", ["0.5", "0", "1", "0.3989"], r"Half the area."),
 (r"The variance of Uniform(a, b) is", [r"\((b-a)^2/12\)", r"\((b-a)/2\)", r"\((a+b)/2\)", r"\((b-a)^2\)"], r"Standard."),
 (r"Lifetimes of electronic parts with a constant failure rate follow the", ["exponential distribution", "normal distribution", "uniform distribution", "binomial distribution"], r"Constant hazard."),
 (r"The cdf F(x) of a continuous variable is obtained from the pdf by", ["integrating", "differentiating", "squaring", "summing over integers"], r"Area to the left."),
]
@tpl(4)
def t_normgt(r):
    mu, s, x = r.choice([50, 100, 200]), r.choice([2, 5, 10]), None; z = r.choice([-1.5, -1, 0.5, 1, 1.25, 1.5, 2]); x = mu + z * s; v = 1 - Phi(z)
    return num(f"X is normal with μ = {mu} and σ = {s}. P(X > {sig(x)}):", v, [Phi(z), 1 - Phi(abs(z)) if z < 0 else v / 2, abs(z) / 10], None, f"\\(z={sig(z)}\\); \\(1-\\Phi(z)=\\){A(v)}.")
@tpl(4)
def t_normbetween(r):
    mu, s = r.choice([100, 500]), r.choice([5, 10, 20]); z1, z2 = r.choice([(-1, 1), (-1, 2), (-2, 1), (0, 1.5), (-0.5, 1.5)]); v = Phi(z2) - Phi(z1)
    return num(f"X ~ N(μ = {mu}, σ = {s}). P({sig(mu + z1 * s)} < X < {sig(mu + z2 * s)}):", v, [Phi(z2), 1 - v, Phi(z2) + Phi(z1) - 0.5], None, f"\\(\\Phi({sig(z2)})-\\Phi({sig(z1)})=\\){A(v)}.")
@tpl(4)
def t_pct(r):
    mu, s, pct = r.choice([70, 100, 500]), r.choice([5, 8, 15]), r.choice([0.9, 0.95, 0.99, 0.8]); x = mu + z_(pct) * s
    return num(f"Scores are N({mu}, {s}²). The {int(pct * 100)}th percentile is", x, [mu + pct * s, mu - z_(pct) * s, mu + z_(pct) * s * s / 10], None, f"\\(x=\\mu+z\\sigma={mu}+{sig(z_(pct))}({s})=\\){A(x)}.")
@tpl(4)
def t_expo(r):
    m, t_ = r.choice([100, 500, 1000, 2000]), r.choice([50, 200, 500, 1000]); v = math.exp(-t_ / m)
    return num(f"A component's life is exponential with mean {m} h. P(it lasts more than {t_} h):", v, [1 - v, t_ / m, math.exp(-m / t_)], None, f"\\(e^{{-t/\\mu}}=e^{{-{sig(t_ / m)}}}=\\){A(v)}.")
@tpl(4)
def t_normapprox(r):
    n, p, x = r.choice([100, 200]), r.choice([0.1, 0.2, 0.3]), None; mu = n * p; s = math.sqrt(n * p * (1 - p)); x = int(mu + r.choice([3, 5, 8])); v = 1 - Phi((x - 0.5 - mu) / s)
    return num(f"With n = {n} and p = {p}, use the normal approximation (with continuity correction) for P(X ≥ {x}):", v, [1 - Phi((x - mu) / s), 1 - Phi((x + 0.5 - mu) / s), Phi((x - 0.5 - mu) / s)], None,
               f"\\(\\mu={sig(mu)}\\), \\(\\sigma={sig(s)}\\); \\(z=({x}-0.5-{sig(mu)})/{sig(s)}\\); \\(P=\\){A(v)}.")
@tpl(4)
def t_unif(r):
    a, b, c = r.choice([0, 2, 5]), r.choice([10, 12, 20]), None; c = r.choice([a + 2, (a + b) / 2, b - 3]); v = (b - c) / (b - a)
    return num(f"X is uniform on [{a}, {b}]. P(X > {sig(c)}):", v, [(c - a) / (b - a), 1 / (b - a), v / 2], None, f"\\(({b}-{sig(c)})/({b}-{a})=\\){A(v)}.")

# ═══ M5 ═══
M[5] = dict(title="Joint probability distributions", short="Joint distributions", ref="Montgomery & Runger Ch. 5",
  goals=["Read joint, marginal and conditional distributions from a table.", "Check independence; compute covariance and correlation.", "Find the mean and variance of linear combinations."],
  lesson=r"""
<p>Joint pmf \(f(x,y)\). Marginal \(f_X(x)=\sum_yf(x,y)\). Conditional \(f(y|x)=f(x,y)/f_X(x)\). Independent iff \(f(x,y)=f_X(x)f_Y(y)\) for all cells.</p>
<p>\(\mathrm{Cov}(X,Y)=E(XY)-\mu_X\mu_Y\); \(\rho=\dfrac{\mathrm{Cov}}{\sigma_X\sigma_Y}\in[-1,1]\). Independent ⇒ Cov = 0 (not the reverse).</p>
<p>Linear combination \(Y=aX_1+bX_2\): \(E(Y)=a\mu_1+b\mu_2\); \(V(Y)=a^2\sigma_1^2+b^2\sigma_2^2+2ab\,\mathrm{Cov}\). Independent: drop the covariance. Sum of independent normals is normal. Mean of n i.i.d.: \(V(\bar X)=\sigma^2/n\).</p>
""" + box("example", "Worked example", r"""<p>Two independent resistors in series, 100 ± 2 Ω and 220 ± 3 Ω (σ values): total σ \(=\sqrt{4+9}=\)<span class="ans">3.606 Ω</span>.</p>"""),
  formulas=fgrid([("Marginal", r"f_X(x)=\sum_y f(x,y)"), ("Covariance", r"E(XY)-\mu_X\mu_Y"), ("Correlation", r"\rho=\frac{\sigma_{XY}}{\sigma_X\sigma_Y}"), ("Linear comb.", r"V(aX+bY)=a^2\sigma_X^2+b^2\sigma_Y^2+2ab\sigma_{XY}")]))
C[5] = [
 (r"If X and Y are independent, Cov(X, Y) is", ["0", "1", r"\(\sigma_X\sigma_Y\)", "undefined"], r"E(XY) = E(X)E(Y)."),
 (r"Zero covariance implies independence", ["not necessarily", "always", "only for discrete variables", "only if ρ = 1"], r"Nonlinear dependence possible."),
 (r"The correlation coefficient lies between", ["−1 and 1", "0 and 1", "0 and ∞", "−∞ and ∞"], r"Normalized."),
 (r"A marginal distribution is obtained by", ["summing (or integrating) the joint over the other variable", "multiplying marginals", "dividing by the joint", "taking the maximum"], r"Collapse a dimension."),
 (r"For independent X and Y, V(X − Y) equals", [r"\(V(X)+V(Y)\)", r"\(V(X)-V(Y)\)", "0", r"\(V(X)V(Y)\)"], r"Variances add."),
 (r"V(3X) equals", [r"\(9V(X)\)", r"\(3V(X)\)", r"\(V(X)\)", r"\(\sqrt3V(X)\)"], r"Square the constant."),
 (r"The sum of independent normal variables is", ["normal", "uniform", "exponential", "binomial"], r"Reproductive property."),
 (r"The variance of the mean of n independent observations is", [r"\(\sigma^2/n\)", r"\(\sigma^2\)", r"\(n\sigma^2\)", r"\(\sigma/n\)"], r"Averaging reduces spread."),
 (r"A correlation of −0.95 indicates", ["a strong negative linear relationship", "no relationship", "a weak positive relationship", "a calculation error"], r"Near −1."),
 (r"E(X + Y) equals E(X) + E(Y)", ["always", "only if independent", "never", "only if normal"], r"Linearity of expectation."),
 (r"A conditional distribution f(y|x) is", [r"\(f(x,y)/f_X(x)\)", r"\(f(x,y)f_X(x)\)", r"\(f_X(x)/f(x,y)\)", r"\(f(x,y)-f_X(x)\)"], r"Definition."),
 (r"Cov(X, X) equals", ["V(X)", "0", "1", "E(X)"], r"Self-covariance."),
]
@tpl(5)
def t_lin(r):
    a, b, s1, s2 = r.choice([1, 2, 3]), r.choice([1, -1, 2, -2]), r.choice([1, 2, 3]), r.choice([2, 4, 5]); v = a * a * s1 ** 2 + b * b * s2 ** 2
    return num(f"X and Y are independent with σ_X = {s1} and σ_Y = {s2}. The variance of {'' if a == 1 else a}X {'+' if b > 0 else '−'} {'' if abs(b) == 1 else abs(b)}Y is", v, [a * s1 ** 2 + abs(b) * s2 ** 2, (a * s1 + abs(b) * s2) ** 2, a * a * s1 ** 2 - b * b * s2 ** 2 if a * a * s1 ** 2 != b * b * s2 ** 2 else v + 4], None,
               f"\\(a^2\\sigma_X^2+b^2\\sigma_Y^2=\\){A(v)}.")
@tpl(5)
def t_series(r):
    s1, s2, s3 = r.choice([1, 2]), r.choice([2, 3]), r.choice([3, 4, 6]); s = math.sqrt(s1 ** 2 + s2 ** 2 + s3 ** 2)
    return num(f"Three independent lengths with standard deviations {s1}, {s2} and {s3} mm are stacked. SD (mm) of the total:", s, [s1 + s2 + s3, s1 ** 2 + s2 ** 2 + s3 ** 2, s / 3], None, f"\\(\\sqrt{{\\sum\\sigma_i^2}}=\\){A(s)} mm.")
@tpl(5)
def t_corr(r):
    sx, sy, rho = r.choice([2, 3, 4]), r.choice([5, 6, 10]), r.choice([0.3, 0.5, -0.4, 0.8]); cov = rho * sx * sy
    return num(f"σ_X = {sx}, σ_Y = {sy}, correlation ρ = {rho}. Covariance:", cov, [rho / (sx * sy), rho * sx * sy * sx, rho * (sx + sy)], None, f"\\(\\sigma_{{XY}}=\\rho\\sigma_X\\sigma_Y=\\){A(cov)}.")
@tpl(5)
def t_joint(r):
    p = [[r.choice([1, 2, 3]) for _ in range(2)] for _ in range(2)]; tot = sum(map(sum, p)); P = [[c / tot for c in row] for row in p]
    m = P[0][0] + P[0][1]; c = P[0][0] / m
    tbl = f"P(X=0,Y=0) = {sig(P[0][0])}, P(X=0,Y=1) = {sig(P[0][1])}, P(X=1,Y=0) = {sig(P[1][0])}, P(X=1,Y=1) = {sig(P[1][1])}"
    return num(f"Joint pmf: {tbl}. Find P(Y = 0 | X = 0).", c, [P[0][0], P[0][0] + P[1][0], m], None, f"\\(P(X=0)={sig(m)}\\); \\(P(Y=0|X=0)={sig(P[0][0])}/{sig(m)}=\\){A(c)}.")
@tpl(5)
def t_mean_lin(r):
    m1, m2, a, b = r.choice([10, 20]), r.choice([5, 8, 15]), r.choice([2, 3]), r.choice([1, -1, 4]); E = a * m1 + b * m2
    return num(f"E(X) = {m1}, E(Y) = {m2}. Find E({a}X {'+' if b > 0 else '−'} {'' if abs(b) == 1 else abs(b)}Y).", E, [a * m1 + abs(b) * m2 if b < 0 else a * m1 - b * m2, m1 + m2, a * b * m1 * m2 / 10], None, f"Linearity: {A(E)}.")
@tpl(5)
def t_meanvar(r):
    s, n = r.choice([4, 6, 10, 12]), r.choice([4, 9, 16, 25, 36]); se = s / math.sqrt(n)
    return num(f"Measurements have σ = {s}. The standard deviation of the mean of {n} independent readings is", se, [s / n, s * s / n, s], None, f"\\(\\sigma/\\sqrt n=\\){A(se)}.")

# ═══ M6 ═══
M[6] = dict(title="Sampling distributions and point estimation", short="Sampling distributions", ref="Montgomery & Runger Ch. 7",
  goals=["Apply the central limit theorem to sample means.", "Find standard error and probabilities for x̄ and p̂.", "Describe unbiasedness, efficiency and MSE of estimators."],
  lesson=r"""
<p>CLT: for large n (≥ 30 rule of thumb), \(\bar X\approx N\!\left(\mu,\frac{\sigma^2}{n}\right)\) whatever the population shape. Standard error \(SE=\sigma/\sqrt n\). \(Z=\dfrac{\bar X-\mu}{\sigma/\sqrt n}\).</p>
<p>Difference of means: \(\bar X_1-\bar X_2\) has variance \(\sigma_1^2/n_1+\sigma_2^2/n_2\). Proportion: \(\hat p\approx N(p,\,p(1-p)/n)\).</p>
<p>Estimators: unbiased if \(E(\hat\Theta)=\theta\) (x̄, s², p̂ are unbiased). Among unbiased estimators, the one with smallest variance is most efficient (MVUE). \(MSE=V+\text{bias}^2\). Finite population correction \(\sqrt{(N-n)/(N-1)}\).</p>
""" + box("example", "Worked example", r"""<p>Battery life μ = 500 h, σ = 40 h, n = 16: \(P(\bar X<480)=\Phi\!\left(\frac{-20}{10}\right)=\)<span class="ans">0.0228</span>.</p>"""),
  formulas=fgrid([("Standard error", r"\sigma_{\bar X}=\frac\sigma{\sqrt n}"), ("CLT z", r"Z=\frac{\bar X-\mu}{\sigma/\sqrt n}"), ("Proportion SE", r"\sqrt{\frac{p(1-p)}n}"), ("MSE", r"V(\hat\Theta)+\mathrm{bias}^2")]))
C[6] = [
 (r"The central limit theorem says the sampling distribution of x̄ is approximately", ["normal for large n", "uniform", "the same as the population", "exponential"], r"Regardless of population shape."),
 (r"Quadrupling the sample size makes the standard error", ["half", "one quarter", "double", "unchanged"], r"\(1/\sqrt n\)."),
 (r"An estimator is unbiased if", ["its expected value equals the parameter", "its variance is zero", "it is always correct", "it uses n − 1"], r"Definition."),
 (r"The sample mean is an unbiased estimator of", ["μ", "σ", "the median always", "p"], r"E(x̄) = μ."),
 (r"Mean squared error equals", ["variance plus bias squared", "variance only", "bias only", "variance minus bias"], r"Decomposition."),
 (r"The standard deviation of a sampling distribution is called the", ["standard error", "standard score", "margin of error", "variance"], r"SE."),
 (r"A common rule of thumb for the CLT is n ≥", ["30", "5", "100", "1000"], r"Heuristic."),
 (r"If the population is normal, x̄ is normal for", ["any sample size", "n ≥ 30 only", "n ≥ 100 only", "no n"], r"Exactly normal."),
 (r"The most efficient unbiased estimator has the", ["smallest variance", "largest variance", "largest bias", "largest n"], r"MVUE."),
 (r"A point estimate is", ["a single value estimating a parameter", "an interval", "a hypothesis", "a population"], r"e.g. x̄."),
 (r"The finite population correction is needed when", ["n is a large fraction of N", "N is infinite", "n is small relative to N", "σ is known"], r"Sampling without replacement."),
 (r"The standard error of p̂ is", [r"\(\sqrt{p(1-p)/n}\)", r"\(p(1-p)/n\)", r"\(\sqrt{np}\)", r"\(p/\sqrt n\)"], r"Binomial proportion."),
]
@tpl(6)
def t_clt(r):
    mu, s, n, d = r.choice([500, 100, 50]), r.choice([40, 10, 5]), r.choice([16, 25, 36, 64]), r.choice([-1, -1.5, -2]); se = s / math.sqrt(n); x = mu + d * se * r.choice([1]); v = Phi(d)
    return num(f"A population has μ = {mu}, σ = {s}. For samples of n = {n}, P(x̄ < {sig(x)}):", v, [Phi((x - mu) / s), 1 - v, Phi(d / 2)], None, f"\\(SE={sig(se)}\\), \\(z={sig(d)}\\): {A(v)}.")
@tpl(6)
def t_se(r):
    s, n = r.choice([8, 12, 15, 20]), r.choice([16, 25, 36, 100]); se = s / math.sqrt(n)
    return num(f"Standard error of the mean for σ = {s} and n = {n}:", se, [s / n, s * s / n, s * math.sqrt(n) / 10], None, f"\\(\\sigma/\\sqrt n=\\){A(se)}.")
@tpl(6)
def t_phat(r):
    p, n, ph = r.choice([0.1, 0.2, 0.3]), r.choice([100, 200, 400]), None; se = math.sqrt(p * (1 - p) / n); ph = p + r.choice([1, 1.5, 2]) * se; v = 1 - Phi((ph - p) / se)
    return num(f"The true defect rate is {p}. In a sample of {n}, P(p̂ > {sig(ph)}):", v, [Phi((ph - p) / se), 1 - Phi((ph - p) / math.sqrt(p * (1 - p))), v * 2], None, f"\\(SE=\\sqrt{{p(1-p)/n}}={sig(se)}\\); {A(v)}.")
@tpl(6)
def t_diff(r):
    s1, s2, n1, n2 = r.choice([4, 6]), r.choice([5, 8]), r.choice([16, 25]), r.choice([20, 36]); se = math.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    return num(f"Standard error of x̄₁ − x̄₂ with σ₁ = {s1}, n₁ = {n1}, σ₂ = {s2}, n₂ = {n2}:", se, [s1 / math.sqrt(n1) + s2 / math.sqrt(n2), se ** 2, math.sqrt((s1 ** 2 + s2 ** 2) / (n1 + n2))], None, f"\\(\\sqrt{{\\sigma_1^2/n_1+\\sigma_2^2/n_2}}=\\){A(se)}.")
@tpl(6)
def t_mse(r):
    v, b = r.choice([2, 4, 9]), r.choice([1, 2, 3]); m = v + b * b
    return num(f"An estimator has variance {v} and bias {b}. Its mean squared error is", m, [v + b, v, v * b], None, f"\\(V+b^2=\\){A(m)}.")
@tpl(6)
def t_nneed(r):
    s, se = r.choice([10, 12, 20]), r.choice([1, 2, 2.5]); n = (s / se) ** 2
    return num(f"σ = {s}. What sample size makes the standard error of x̄ equal to {se}?", n, [s / se, (s / se) ** 2 / 2, s * se], None, f"\\(n=(\\sigma/SE)^2=\\){A(n)}.")

# ═══ M7 ═══
M[7] = dict(title="Confidence intervals", short="Confidence intervals", ref="Montgomery & Runger Ch. 8",
  goals=["Build CIs for a mean with σ known (z) and unknown (t).", "Build CIs for a proportion and a variance.", "Find the sample size for a given margin of error."],
  lesson=r"""
<p>Mean, σ known: \(\bar x\pm z_{\alpha/2}\dfrac{\sigma}{\sqrt n}\). σ unknown: \(\bar x\pm t_{\alpha/2,\,n-1}\dfrac{s}{\sqrt n}\). Common z: 1.645 (90%), 1.960 (95%), 2.576 (99%).</p>
<p>Proportion: \(\hat p\pm z_{\alpha/2}\sqrt{\hat p(1-\hat p)/n}\). Variance: \(\dfrac{(n-1)s^2}{\chi^2_{\alpha/2}}\le\sigma^2\le\dfrac{(n-1)s^2}{\chi^2_{1-\alpha/2}}\).</p>
<p>Sample size for margin E: \(n=\left(\dfrac{z_{\alpha/2}\sigma}{E}\right)^2\); for a proportion \(n=\dfrac{z^2p(1-p)}{E^2}\) (use p = 0.5 if unknown). Round up.</p>
<p>Meaning: 95% of intervals built this way contain μ. Higher confidence → wider interval; larger n → narrower.</p>
""" + box("example", "Worked example", r"""<p>n = 25, x̄ = 50, s = 5, 95%: \(t_{0.025,24}=2.064\); \(50\pm2.064(1)=\)<span class="ans">(47.94, 52.06)</span>.</p>"""),
  formulas=fgrid([("z interval", r"\bar x\pm z\frac\sigma{\sqrt n}"), ("t interval", r"\bar x\pm t_{n-1}\frac s{\sqrt n}"), ("Proportion", r"\hat p\pm z\sqrt{\frac{\hat p\hat q}n}"), ("Sample size", r"n=\Big(\frac{z\sigma}E\Big)^2"), ("Sample size, p", r"n=\frac{z^2pq}{E^2}")]))
C[7] = [
 (r"Raising the confidence level (same data) makes the interval", ["wider", "narrower", "unchanged", "shift right"], r"Larger z."),
 (r"Increasing the sample size makes the interval", ["narrower", "wider", "unchanged", "invalid"], r"\(1/\sqrt n\)."),
 (r"When σ is unknown and n is small (normal population), use the", ["t distribution with n − 1 df", "z distribution", "chi-square distribution", "F distribution"], r"Estimate σ with s."),
 (r"The z value for a 95% two-sided interval is", ["1.960", "1.645", "2.576", "1.282"], r"Standard."),
 (r"The z value for a 99% two-sided interval is", ["2.576", "1.960", "2.326", "3.000"], r"Standard."),
 (r"A 95% confidence interval means", ["95% of such intervals contain the true parameter", "μ has a 95% chance of being in this interval after computing", "95% of data lie in it", "the sample mean is 95% correct"], r"Long-run coverage."),
 (r"The t distribution compared with z has", ["heavier tails", "lighter tails", "a different mean", "no symmetry"], r"Extra uncertainty."),
 (r"As df increases, the t distribution approaches", ["the standard normal", "chi-square", "uniform", "F"], r"Limit."),
 (r"For a proportion with no prior estimate, the conservative choice is p =", ["0.5", "0.1", "1", "0"], r"Maximizes p(1−p)."),
 (r"A CI for σ² uses the", ["chi-square distribution", "t distribution", "normal distribution", "Poisson"], r"\((n-1)s^2/\sigma^2\)."),
 (r"Halving the margin of error requires the sample size to be", ["quadrupled", "doubled", "halved", "unchanged"], r"\(n\propto1/E^2\)."),
 (r"The margin of error is", ["half the width of the interval", "the whole width", "the standard deviation", "the sample mean"], r"± part."),
]
@tpl(7)
def t_zci(r):
    xb, s, n, cl = r.choice([50, 75, 120]), r.choice([4, 6, 10]), r.choice([25, 36, 64]), r.choice([0.9, 0.95, 0.99]); z = z_(1 - (1 - cl) / 2); up = xb + z * s / math.sqrt(n)
    return num(f"x̄ = {xb}, σ = {s} (known), n = {n}. Upper limit of the {int(cl * 100)}% CI for μ:", up, [xb + z * s / n, xb + z * s, xb + z_(cl) * s / math.sqrt(n)], None, f"\\(\\bar x+z\\sigma/\\sqrt n={xb}+{sig(z)}({sig(s / math.sqrt(n))})=\\){A(up)}.")
@tpl(7)
def t_tci(r):
    xb, s, n = r.choice([50, 20, 100]), r.choice([3, 5, 8]), r.choice([9, 16, 25]); t_ = st.t.ppf(0.975, n - 1); lo = xb - t_ * s / math.sqrt(n)
    return num(f"x̄ = {xb}, s = {s}, n = {n} (normal population). Lower limit of the 95% CI for μ:", lo, [xb - 1.96 * s / math.sqrt(n), xb - t_ * s / n, xb - t_ * s], None, f"\\(t_{{0.025,{n - 1}}}={sig(t_)}\\); \\(\\bar x-ts/\\sqrt n=\\){A(lo)}.")
@tpl(7)
def t_pci(r):
    x, n = r.choice([40, 60, 120]), r.choice([200, 300, 400]); ph = x / n; E = 1.96 * math.sqrt(ph * (1 - ph) / n)
    return num(f"{x} of {n} sampled units fail. Margin of error of a 95% CI for the failure proportion:", E, [1.96 * ph * (1 - ph) / n, 1.645 * math.sqrt(ph * (1 - ph) / n), 1.96 * math.sqrt(0.25 / n)], None, f"\\(\\hat p={sig(ph)}\\); \\(1.96\\sqrt{{\\hat p\\hat q/n}}=\\){A(E)}.")
@tpl(7)
def t_nmean(r):
    s, E, cl = r.choice([5, 10, 15]), r.choice([1, 2, 3]), r.choice([0.95, 0.99]); z = z_(1 - (1 - cl) / 2); n = math.ceil((z * s / E) ** 2)
    return num(f"Sample size for a {int(cl * 100)}% CI on μ with margin {E} when σ = {s}:", n, [math.ceil(z * s / E), math.ceil((1.645 * s / E) ** 2), math.ceil((z * s / E) ** 2 / 2)], None, f"\\(n=(z\\sigma/E)^2={sig((z * s / E) ** 2)}\\) → {A(n)}.")
@tpl(7)
def t_np(r):
    E = r.choice([0.02, 0.03, 0.05]); n = math.ceil(1.96 ** 2 * 0.25 / E ** 2)
    return num(f"Sample size for a 95% CI on a proportion with margin {E} (no prior estimate):", n, [math.ceil(1.96 * 0.5 / E), math.ceil(1.645 ** 2 * 0.25 / E ** 2), math.ceil(1.96 ** 2 * 0.25 / E)], None, f"\\(n=1.96^2(0.25)/E^2\\) → {A(n)}.")
@tpl(7)
def t_varci(r):
    n, s = r.choice([10, 15, 20]), r.choice([2, 3, 4]); hi = (n - 1) * s * s / st.chi2.ppf(0.025, n - 1)
    return num(f"n = {n}, s = {s} (normal data). Upper limit of the 95% CI for σ²:", hi, [(n - 1) * s * s / st.chi2.ppf(0.975, n - 1), n * s * s / st.chi2.ppf(0.025, n - 1), s * s], None,
               f"\\((n-1)s^2/\\chi^2_{{0.975,{n - 1}}}={(n - 1) * s * s}/{sig(st.chi2.ppf(0.025, n - 1))}=\\){A(hi)}.")

# ═══ M8 ═══
M[8] = dict(title="Test of hypothesis", short="Hypothesis tests", ref="Montgomery & Runger Ch. 9–10",
  goals=["State H₀, H₁, α, type I and II errors.", "Run z and t tests on one or two means and z tests on proportions.", "Decide using critical values or P-values."],
  lesson=r"""
<p>H₀ (status quo) vs H₁ (claim to show). Type I error: reject a true H₀ (probability α). Type II: fail to reject a false H₀ (β). Power = 1 − β.</p>
<p>Statistics: \(z_0=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}\); \(t_0=\dfrac{\bar x-\mu_0}{s/\sqrt n}\) (n − 1 df); proportion \(z_0=\dfrac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}}\); two means \(z_0=\dfrac{\bar x_1-\bar x_2}{\sqrt{\sigma_1^2/n_1+\sigma_2^2/n_2}}\).</p>
<p>Reject H₀ if the statistic falls in the critical region, or if P-value &lt; α. Two-sided P = 2(1 − Φ(|z₀|)). Critical z (α = 0.05): 1.645 one-sided, 1.96 two-sided.</p>
""" + box("example", "Worked example", r"""<p>Claim μ ≠ 50; n = 36, x̄ = 52, σ = 6. \(z_0=2/1=2\); P = 2(1 − Φ(2)) = <span class="ans">0.0455</span> &lt; 0.05 → reject H₀.</p>"""),
  formulas=fgrid([("z test", r"z_0=\frac{\bar x-\mu_0}{\sigma/\sqrt n}"), ("t test", r"t_0=\frac{\bar x-\mu_0}{s/\sqrt n}"), ("Proportion", r"z_0=\frac{\hat p-p_0}{\sqrt{p_0q_0/n}}"), ("Two-sided P", r"2[1-\Phi(|z_0|)]"), ("Power", r"1-\beta")]))
C[8] = [
 (r"A type I error is", ["rejecting a true H₀", "failing to reject a false H₀", "accepting H₁ when true", "a calculation error"], r"False alarm."),
 (r"A type II error is", ["failing to reject a false H₀", "rejecting a true H₀", "rejecting a false H₀", "using the wrong test"], r"Missed detection."),
 (r"The significance level α is the probability of a", ["type I error", "type II error", "correct decision", "power"], r"Set in advance."),
 (r"Power of a test is", [r"\(1-\beta\)", r"\(\alpha\)", r"\(1-\alpha\)", r"\(\beta\)"], r"Detects a false H₀."),
 (r"If the P-value is less than α, you", ["reject H₀", "fail to reject H₀", "accept H₀", "increase α"], r"Decision rule."),
 (r"The null hypothesis usually contains", ["an equality", "the claim to be proven only", "a strict inequality", "the sample mean"], r"Status quo."),
 (r"Reducing α (same n) makes β", ["larger", "smaller", "unchanged", "zero"], r"Trade-off."),
 (r"Increasing the sample size (same α) makes power", ["larger", "smaller", "unchanged", "zero"], r"Smaller SE."),
 (r"The critical z for a one-sided test at α = 0.05 is", ["1.645", "1.960", "2.326", "2.576"], r"Upper 5%."),
 (r"A t test for one mean uses", ["n − 1 degrees of freedom", "n degrees of freedom", "n − 2", "n + 1"], r"One estimate (x̄)."),
 (r"The P-value is", ["the probability of a result at least as extreme as observed, assuming H₀", "the probability H₀ is true", "α", "1 − power"], r"Definition."),
 (r"Failing to reject H₀ means", ["the data do not give enough evidence against it", "H₀ is proven true", "H₁ is false", "α was too high"], r"Not proof."),
]
@tpl(8)
def t_z0(r):
    mu0, s, n, xb = r.choice([50, 100, 500]), r.choice([4, 6, 12]), r.choice([16, 25, 36]), None; xb = mu0 + r.choice([1, 1.5, 2, -1.2]) * s / math.sqrt(n) * r.choice([1, 1.3]); z0 = (xb - mu0) / (s / math.sqrt(n))
    return num(f"H₀: μ = {mu0}. σ = {s}, n = {n}, x̄ = {sig(xb)}. The test statistic z₀ is", z0, [(xb - mu0) / s, (xb - mu0) / (s / n), z0 / 2], None, f"\\(z_0=\\dfrac{{\\bar x-\\mu_0}}{{\\sigma/\\sqrt n}}=\\){A(z0)}.")
@tpl(8)
def t_p2(r):
    z0 = r.choice([1.5, 1.8, 2.0, 2.3, 2.6, -2.1]); p = 2 * (1 - Phi(abs(z0)))
    return num(f"A two-sided z test gives z₀ = {z0}. The P-value is", p, [1 - Phi(abs(z0)), Phi(abs(z0)), p / 4], None, f"\\(2[1-\\Phi(|z_0|)]=\\){A(p)}.")
@tpl(8)
def t_t0(r):
    mu0, n, s, d = r.choice([10, 25, 80]), r.choice([9, 16, 25]), r.choice([2, 3, 4]), r.choice([1, 1.5, -2]); xb = mu0 + d; t0 = d / (s / math.sqrt(n))
    return num(f"H₀: μ = {mu0}. A sample of n = {n} has x̄ = {sig(xb)} and s = {s}. The t statistic is", t0, [d / s, d / (s / n), t0 * math.sqrt(n)], None, f"\\(t_0=\\dfrac{{\\bar x-\\mu_0}}{{s/\\sqrt n}}=\\){A(t0)} with {n - 1} df.")
@tpl(8)
def t_prop(r):
    p0, n, x = r.choice([0.1, 0.05, 0.2]), r.choice([200, 400]), None; x = int(n * p0 + r.choice([8, 10, 15])); ph = x / n; z0 = (ph - p0) / math.sqrt(p0 * (1 - p0) / n)
    return num(f"H₀: p = {p0}. A sample of {n} has {x} defectives. The z statistic is", z0, [(ph - p0) / math.sqrt(ph * (1 - ph) / n), (ph - p0) / math.sqrt(p0 * (1 - p0)), z0 / 2], None, f"\\(\\hat p={sig(ph)}\\); \\(z_0=\\dfrac{{\\hat p-p_0}}{{\\sqrt{{p_0q_0/n}}}}=\\){A(z0)}.")
@tpl(8)
def t_twomeans(r):
    x1, x2, s1, s2, n1, n2 = r.choice([82, 85]), r.choice([78, 80]), r.choice([5, 6]), r.choice([4, 7]), r.choice([25, 36]), r.choice([30, 40]); z0 = (x1 - x2) / math.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    return num(f"Two processes: x̄₁ = {x1} (σ₁ = {s1}, n₁ = {n1}), x̄₂ = {x2} (σ₂ = {s2}, n₂ = {n2}). z₀ for H₀: μ₁ = μ₂ is", z0, [(x1 - x2) / (s1 / math.sqrt(n1) + s2 / math.sqrt(n2)), (x1 - x2) / math.sqrt(s1 ** 2 + s2 ** 2), z0 * 2], None,
               f"\\(z_0=\\dfrac{{\\bar x_1-\\bar x_2}}{{\\sqrt{{\\sigma_1^2/n_1+\\sigma_2^2/n_2}}}}=\\){A(z0)}.")
@tpl(8)
def t_decide(r):
    z0, alpha, side = r.choice([1.7, 1.9, 2.2, 2.5, 1.5]), r.choice([0.05, 0.01]), r.choice(["one-sided (upper)", "two-sided"])
    crit = z_(1 - alpha) if "one" in side else z_(1 - alpha / 2); rej = z0 > crit
    return ("mcq", f"A {side} z test at α = {alpha} gives z₀ = {z0}. The decision is", ["reject H₀" if rej else "fail to reject H₀", "fail to reject H₀" if rej else "reject H₀", "accept H₁ and H₀", "cannot decide without n"],
            f"Critical value {sig(crit)}; z₀ = {z0} {'>' if rej else '≤'} {sig(crit)} → {'reject' if rej else 'fail to reject'} H₀.")

# ═══ M9 ═══
M[9] = dict(title="Simple linear regression and correlation", short="Regression, correlation", ref="Montgomery & Runger Ch. 11",
  goals=["Fit a least-squares line and predict.", "Compute and interpret r and R².", "Test the slope and read residuals."],
  lesson=r"""
<p>Model \(Y=\beta_0+\beta_1x+\varepsilon\). Least squares:
\[S_{xx}=\sum x^2-\frac{(\sum x)^2}n,\quad S_{xy}=\sum xy-\frac{\sum x\sum y}n,\quad \hat\beta_1=\frac{S_{xy}}{S_{xx}},\quad \hat\beta_0=\bar y-\hat\beta_1\bar x\]</p>
<p>Correlation \(r=\dfrac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}\); \(R^2=r^2\) = fraction of variation in y explained. Error variance \(\hat\sigma^2=SS_E/(n-2)\). Slope test \(t_0=\hat\beta_1/se(\hat\beta_1)\), \(se=\sqrt{\hat\sigma^2/S_{xx}}\), n − 2 df.</p>
<p>Residual \(e_i=y_i-\hat y_i\); a good fit shows random residuals with no pattern. Correlation is not causation; don't extrapolate far beyond the data.</p>
""" + box("example", "Worked example", r"""<p>x = 1, 2, 3, 4; y = 2, 4, 5, 8: \(S_{xx}=5\), \(S_{xy}=9.5\), \(\hat\beta_1=1.9\), \(\hat\beta_0=4.75-1.9(2.5)=0\). Line: \(\hat y=\)<span class="ans">1.9x</span>.</p>"""),
  formulas=fgrid([("Slope", r"\hat\beta_1=\frac{S_{xy}}{S_{xx}}"), ("Intercept", r"\hat\beta_0=\bar y-\hat\beta_1\bar x"), ("Correlation", r"r=\frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}"), ("R²", r"R^2=1-\frac{SS_E}{SS_T}"), ("Error var.", r"\hat\sigma^2=\frac{SS_E}{n-2}")]))
C[9] = [
 (r"The least-squares line minimizes", ["the sum of squared residuals", "the sum of residuals", "the largest residual", "the slope"], r"Definition."),
 (r"R² = 0.81 means", ["81% of the variation in y is explained by the model", "r = 0.81", "81% of points lie on the line", "the slope is 0.81"], r"Coefficient of determination."),
 (r"If r = −0.9, R² is", ["0.81", "−0.81", "0.9", "−0.9"], r"Square it."),
 (r"The least-squares line always passes through", [r"\((\bar x,\bar y)\)", "the origin", "the first data point", "the maximum y"], r"From the intercept formula."),
 (r"The slope test in simple regression uses", ["n − 2 degrees of freedom", "n − 1", "n", "1"], r"Two parameters estimated."),
 (r"A residual is", [r"\(y_i-\hat y_i\)", r"\(\hat y_i-\bar y\)", r"\(x_i-\bar x\)", r"\(y_i-\bar y\)"], r"Observed minus fitted."),
 (r"A curved pattern in a residual plot suggests", ["the linear model is inadequate", "a perfect fit", "equal variance", "independence"], r"Missing curvature."),
 (r"Strong correlation between two variables proves", ["nothing about causation by itself", "causation", "independence", "a slope of 1"], r"Lurking variables."),
 (r"Predicting far outside the range of the data is called", ["extrapolation", "interpolation", "regression", "randomization"], r"Risky."),
 (r"If the slope is zero, the correlation is", ["zero", "one", "negative one", "undefined"], r"No linear relation."),
 (r"The sign of r is the same as the sign of", ["the slope", "the intercept", "R²", "SSE"], r"Both use \(S_{xy}\)."),
 (r"Correlation is unchanged if you", ["change the units of x or y", "swap a point", "add an outlier", "remove half the data"], r"Scale-free."),
]
def xy(r):
    n = r.choice([5, 6]); xs = list(range(1, n + 1)); b1, b0 = r.choice([1.5, 2, 2.5, -1.2, 3]), r.choice([0, 1, 4, 10])
    ys = [round(b0 + b1 * x + r.choice([-1, -0.5, 0, 0.5, 1]), 1) for x in xs]; return xs, ys
def fit(xs, ys):
    n = len(xs); Sxx = sum(x * x for x in xs) - sum(xs) ** 2 / n; Sxy = sum(x * y for x, y in zip(xs, ys)) - sum(xs) * sum(ys) / n; Syy = sum(y * y for y in ys) - sum(ys) ** 2 / n
    b1 = Sxy / Sxx; b0 = mean(ys) - b1 * mean(xs); return Sxx, Sxy, Syy, b1, b0
@tpl(9)
def t_slope(r):
    xs, ys = xy(r); Sxx, Sxy, Syy, b1, b0 = fit(xs, ys)
    return num(f"x = {lst(xs)}; y = {lst(ys)}. The least-squares slope is", b1, [Sxy / Syy, b1 + 0.5, mean(ys) / mean(xs)], None, f"\\(S_{{xx}}={sig(Sxx)}\\), \\(S_{{xy}}={sig(Sxy)}\\); \\(\\hat\\beta_1=\\){A(b1)}.")
@tpl(9)
def t_icpt(r):
    xs, ys = xy(r); Sxx, Sxy, Syy, b1, b0 = fit(xs, ys)
    return num(f"x = {lst(xs)}; y = {lst(ys)}. The least-squares intercept is", b0, [mean(ys) + b1 * mean(xs), ys[0], b0 + b1], None, f"\\(\\hat\\beta_1={sig(b1)}\\); \\(\\hat\\beta_0=\\bar y-\\hat\\beta_1\\bar x=\\){A(b0)}.")
@tpl(9)
def t_r(r):
    xs, ys = xy(r); Sxx, Sxy, Syy, b1, b0 = fit(xs, ys); rr = Sxy / math.sqrt(Sxx * Syy)
    return num(f"x = {lst(xs)}; y = {lst(ys)}. The correlation coefficient r is", rr, [rr * rr, Sxy / (Sxx * Syy), -rr], None, f"\\(r=S_{{xy}}/\\sqrt{{S_{{xx}}S_{{yy}}}}=\\){A(rr)}.")
@tpl(9)
def t_pred(r):
    b0, b1, x = r.choice([2, 5, 12.5]), r.choice([0.8, 1.6, 3.2, -0.5]), r.choice([4, 6, 10]); y = b0 + b1 * x
    return num(f"The fitted line is \\(\\hat y={b0}+{b1}x\\). Predicted y at x = {x}:", y, [b0 * x + b1, b1 * x, y + b0], None, f"\\({b0}+{b1}({x})=\\){A(y)}.")
@tpl(9)
def t_r2(r):
    sst, sse = r.choice([200, 500, 1000]), r.choice([20, 50, 120]); R2 = 1 - sse / sst
    return num(f"In a regression, SS_T = {sst} and SS_E = {sse}. R² is", R2, [sse / sst, math.sqrt(R2), 1 - sse / sst / 2], None, f"\\(1-SS_E/SS_T=\\){A(R2)}.")
@tpl(9)
def t_sig2(r):
    sse, n = r.choice([12, 30, 48]), r.choice([8, 12, 14]); s2 = sse / (n - 2)
    return num(f"A simple regression on n = {n} points has SS_E = {sse}. The estimate of σ² is", s2, [sse / n, sse / (n - 1), math.sqrt(s2)], None, f"\\(SS_E/(n-2)=\\){A(s2)}.")

# ═══ M10 ═══
M[10] = dict(title="Design of experiments and ANOVA", short="DOE, ANOVA", ref="Montgomery & Runger Ch. 13–14",
  goals=["Explain randomization, replication and blocking.", "Run one-way ANOVA: sums of squares, mean squares, F.", "Count runs and estimate effects in 2ᵏ factorial designs."],
  lesson=r"""
<p>Principles: <b>randomization</b> (protects against hidden bias), <b>replication</b> (estimates error), <b>blocking</b> (removes a known nuisance source).</p>
<p>One-way ANOVA with a treatments, n each (N = an): \(SS_T=SS_{Tr}+SS_E\). df: a − 1, N − a, N − 1. \(MS=SS/df\); \(F_0=MS_{Tr}/MS_E\), compare with \(F_{\alpha,a-1,N-a}\).</p>
<p>2ᵏ factorial: k factors at two levels, 2ᵏ runs per replicate. Main effect = (average at high) − (average at low). Interaction AB: does A's effect depend on B? Fractional factorial \(2^{k-p}\) cuts runs when higher interactions are negligible.</p>
""" + box("example", "Worked example", r"""<p>a = 4 treatments, n = 5: df 3 and 16. If \(SS_{Tr}=60\), \(SS_E=80\): \(F_0=\frac{20}{5}=\)<span class="ans">4.0</span> &gt; \(F_{0.05,3,16}=3.24\) → means differ.</p>"""),
  formulas=fgrid([("Partition", r"SS_T=SS_{Tr}+SS_E"), ("Mean squares", r"MS_{Tr}=\frac{SS_{Tr}}{a-1},\ MS_E=\frac{SS_E}{N-a}"), ("F", r"F_0=\frac{MS_{Tr}}{MS_E}"), ("Runs", r"2^k\ \text{per replicate}"), ("Effect", r"\bar y_+-\bar y_-")]))
C[10] = [
 (r"Randomization in an experiment protects against", ["unknown sources of bias", "all variability", "the need for replication", "type II errors only"], r"Averages out lurking effects."),
 (r"Replication allows you to", ["estimate experimental error", "remove a nuisance factor", "avoid randomizing", "reduce factors"], r"Repeat runs."),
 (r"Blocking is used to", ["remove the effect of a known nuisance factor", "add factors", "increase error", "randomize treatments"], r"Compare within blocks."),
 (r"One-way ANOVA tests whether", ["several treatment means are equal", "variances are equal only", "a regression slope is zero", "two proportions are equal"], r"H₀: all μ equal."),
 (r"In one-way ANOVA, the treatment df is", ["a − 1", "N − a", "N − 1", "a"], r"Number of treatments minus 1."),
 (r"The ANOVA F statistic is", [r"\(MS_{Tr}/MS_E\)", r"\(SS_{Tr}/SS_E\)", r"\(MS_E/MS_{Tr}\)", r"\(SS_T/SS_E\)"], r"Ratio of mean squares."),
 (r"A large F value suggests", ["the treatment means differ", "the means are equal", "no error", "too few runs"], r"Between ≫ within."),
 (r"A full 2⁴ factorial has how many runs per replicate?", ["16", "8", "4", "24"], r"2⁴."),
 (r"An interaction between A and B means", ["the effect of A depends on the level of B", "A and B are independent", "A has no effect", "B is a block"], r"Non-parallel lines."),
 (r"A fractional factorial design is used to", ["reduce the number of runs", "add replicates", "remove randomization", "increase factors' levels"], r"Screening."),
 (r"ANOVA assumes the errors are", ["normal, independent, equal variance", "uniform", "correlated", "skewed"], r"Standard assumptions."),
 (r"In ANOVA, \(SS_T\) equals", [r"\(SS_{Tr}+SS_E\)", r"\(SS_{Tr}-SS_E\)", r"\(SS_{Tr}SS_E\)", r"\(MS_{Tr}+MS_E\)"], r"Partition of variability."),
]
@tpl(10)
def t_F(r):
    a, n, sstr, sse = r.choice([3, 4, 5]), r.choice([4, 5, 6]), r.choice([40, 60, 90]), r.choice([60, 80, 120]); N = a * n; F = (sstr / (a - 1)) / (sse / (N - a))
    return num(f"One-way ANOVA: {a} treatments, {n} runs each, SS_Tr = {sstr}, SS_E = {sse}. F₀ =", F, [sstr / sse, (sstr / a) / (sse / N), (sse / (N - a)) / (sstr / (a - 1))], None,
               f"\\(MS_{{Tr}}={sig(sstr / (a - 1))}\\), \\(MS_E={sig(sse / (N - a))}\\); \\(F_0=\\){A(F)}.")
@tpl(10)
def t_dfE(r):
    a, n = r.choice([3, 4, 5, 6]), r.choice([3, 4, 5, 8]); d = a * n - a
    return num(f"One-way ANOVA with {a} treatments and {n} replicates each: error degrees of freedom =", d, [a * n - 1, a - 1, a * n], None, f"\\(N-a={a * n}-{a}=\\){A(d)}.")
@tpl(10)
def t_runs(r):
    k, rep = r.choice([3, 4, 5]), r.choice([1, 2, 3]); n = 2 ** k * rep
    return num(f"A 2^{k} factorial is run with {rep} replicate(s). Total runs:", n, [2 * k * rep, k ** 2 * rep, 2 ** k], None, f"\\(2^{k}\\times{rep}=\\){A(n)}.")
@tpl(10)
def t_effect(r):
    y = [r.choice(range(20, 60)) for _ in range(4)]; eA = (y[1] + y[3]) / 2 - (y[0] + y[2]) / 2
    if eA == 0: y[3] += 4; eA = (y[1] + y[3]) / 2 - (y[0] + y[2]) / 2
    return num(f"A 2² design gives responses: (1) = {y[0]}, a = {y[1]}, b = {y[2]}, ab = {y[3]}. The main effect of A is", eA, [(y[1] + y[3]) - (y[0] + y[2]), (y[2] + y[3]) / 2 - (y[0] + y[1]) / 2 if (y[2] + y[3]) - (y[0] + y[1]) != 2 * eA else eA + 3, (y[0] + y[3]) / 2 - (y[1] + y[2]) / 2 if (y[0] + y[3]) != (y[1] + y[2]) else eA - 2], None,
               f"\\(\\dfrac{{a+ab}}2-\\dfrac{{(1)+b}}2=\\){A(eA)}.")
@tpl(10)
def t_fcrit(r):
    a, n = r.choice([3, 4, 5]), r.choice([4, 5, 6]); N = a * n; Fc = st.f.ppf(0.95, a - 1, N - a); F0 = round(Fc * r.choice([0.6, 1.4, 2]), 2); rej = F0 > Fc
    return ("mcq", f"ANOVA with {a} treatments × {n} runs gives F₀ = {F0}. At α = 0.05 (critical F = {sig(Fc)}), the conclusion is", ["the treatment means differ" if rej else "no significant difference in means", "no significant difference in means" if rej else "the treatment means differ", "the variances differ", "more replicates are required to decide"],
            f"F₀ {'>' if rej else '<'} {sig(Fc)} → {'reject' if rej else 'fail to reject'} H₀.")
@tpl(10)
def t_frac(r):
    k, p = r.choice([(5, 1), (6, 2), (7, 3), (4, 1)]); n = 2 ** (k - p)
    return num(f"A \\(2^{{{k}-{p}}}\\) fractional factorial needs how many runs?", n, [2 ** k, 2 ** p, k * p], None, f"\\(2^{{{k - p}}}=\\){A(n)}.")


if __name__ == "__main__":
    from eda_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from common import add_figs
    add_figs("eda", M, T)
    assemble("eda", "STAT 012", "Engineering Data Analysis", "Montgomery & Runger; Walpole et al.", M, C, T, seed=12, prefix="EDA",
             blurb="data collection and descriptive statistics, probability, discrete and continuous distributions, joint distributions, sampling distributions, confidence intervals, hypothesis tests, regression and ANOVA")
