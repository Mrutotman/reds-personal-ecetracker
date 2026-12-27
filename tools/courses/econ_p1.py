from econ_core import *

c.module(1, "Introduction and terms", "Intro & terms", "Open engineering-economy course notes", r"""
Explain what engineering economy decides
Use the words of cost, market and value
Draw a cash-flow diagram
Compute profit, unit cost and price elasticity
""", r"""
Total cost :: TC=FC+VC=FC+v\,Q
Unit cost :: c=\frac{TC}{Q}
Profit :: \text{Profit}=\text{Revenue}-\text{Total cost}
Marginal cost :: MC=\frac{\Delta TC}{\Delta Q}
Price elasticity of demand :: E=\frac{\%\,\Delta Q}{\%\,\Delta p}
Linear demand :: p=a-b\,D
Demand for the largest revenue :: \hat D=\frac{a}{2b}
Demand for the largest profit :: D^*=\frac{a-v}{2b}
Return on investment :: ROI=\frac{\text{net profit per year}}{\text{investment}}\times100
""", r"""
**Engineering economy** compares the costs and benefits of technical choices **in money over time**. A design is good only if it works **and** is worth its cost.

# 1.1 Steps of a decision
1. Say what the problem is.
2. List the possible alternatives, also "do nothing".
3. Estimate the cash flows of each one.
4. Choose a measure (present worth, rate of return …).
5. Compare them on the same basis.
6. Decide, and later check the result.
Only the **differences** between alternatives matter. Money that is spent already (**sunk cost**) does not count.

# 1.2 Words for cost
| Term | Meaning
| **First cost** | price, delivery, installation, training at the start
| **Fixed cost** | does not change with output: rent, insurance
| **Variable cost** | grows with output: material, direct labor
| **Marginal (incremental) cost** | cost of one unit more
| **Sunk cost** | already spent; can't be changed
| **Opportunity cost** | the best chance that you give up
| Direct, indirect cost | goes to one product; shared by all (overhead)
| Life-cycle cost | all costs from idea to disposal
@Total cost
where: FC = fixed cost ; v = variable cost of one unit ; Q = number of units
@Unit cost
@Marginal cost
@Profit
!costs | Fixed, variable and total cost, and revenue. | 480

# 1.3 Words for value
| Term | Meaning
| **Market value** | what a willing buyer pays a willing seller
| **Book value** | first cost minus depreciation so far
| **Salvage value** | what it brings at the end of its life
| Scrap value | value as material only
| Fair value | set by a third person who takes no side
| Goodwill | value of a good name
Goods can be **consumer goods** or **producer goods** (machines). **Necessities** sell even when prices rise; **luxuries** do not.

# 1.4 Markets
| Market | Sellers | Buyers
| **Perfect competition** | many | many
| **Monopoly** | one | many
| **Oligopoly** | few | many
| Duopoly | two | many
| **Monopsony** | many | one
| Oligopsony | many | few
**Law of demand:** when the price rises, people buy less. **Law of supply:** when the price rises, makers offer more. Both meet at the **equilibrium**.
**Law of diminishing returns:** if one input stays fixed and another grows, the extra output gets smaller after some point.
@Price elasticity of demand
If the size of E is above 1, the demand is **elastic**: people react strongly. Below 1 it is **inelastic**.
@Linear demand
where: p = price ; D = demand ; a, b = constants
@Demand for the largest revenue
@Demand for the largest profit
ex: price and demand
p = 500 − 0.02D, variable cost ₱100 for each unit.
$ D^*&=\frac{500-100}{2(0.02)}=10\,000
$ p&=500-0.02(10\,000)=300
ans: sell 10,000 units at ₱300

# 1.5 Cash-flow diagrams
A horizontal line shows time. **Arrows up** are receipts, **arrows down** are payments. By the **end-of-period** rule, all money of a year is drawn at the end of that year.
!cfd | A cash-flow diagram seen by the investor. | 520
Lender and borrower see the same loan with opposite arrows.
@Return on investment

tip: Key ideas
- Only differences between alternatives count.
- Forget sunk costs.
- Unit cost falls with more output, because fixed cost is shared.

trap:
- Fixed cost taken per unit as if it never changed.
- Sunk cost in a comparison.
- Mixing revenue and profit.
""", r"""
A cost that was paid in the past and can't be changed is a :: sunk cost :: marginal cost :: variable cost :: first cost of the next machine :: Leave it out of the comparison.
Which market has one seller and many buyers? :: Monopoly :: Monopsony :: Oligopoly :: Perfect competition :: One seller.
Which market has one buyer and many sellers? :: Monopsony :: Monopoly :: Duopoly :: Oligopoly :: One buyer.
What is book value? :: First cost minus depreciation so far :: The price of a manual :: The price at an auction :: Scrap value :: From the accounts.
Which cost does not change with the number of units? :: Fixed cost :: Variable cost :: Direct material :: Marginal cost :: Such as rent.
The chance that you give up by choosing something else is the :: opportunity cost :: sunk cost :: scrap value :: overhead :: The best other use.
The value of a machine at the end of its useful life is its :: salvage value :: book value at the start :: goodwill :: first cost :: What a buyer still pays.
In a cash-flow diagram, a receipt is drawn as :: an arrow up :: an arrow down :: a circle :: a dashed line :: For the person who gets it.
When the price rises and demand falls only a little, the demand is :: inelastic :: elastic :: unitary :: perfect :: Such as medicine.
The price that a willing buyer pays a willing seller is the :: market value :: book value :: scrap value :: replacement cost :: No one is forced.
Extra output that gets smaller while one input stays fixed shows the law of :: diminishing returns :: supply :: gravity :: large numbers :: After some point.
Which alternative should always be on the list? :: Do nothing :: The most expensive one :: The newest one :: The one of a friend :: It is the base for comparison.
Goods that people buy less when their income falls, and that are not needed for life, are :: luxuries :: necessities :: producer goods :: scrap :: Such as jewelry.
The cost of one unit more is the :: marginal cost :: average cost :: fixed cost :: sunk cost :: ΔTC/ΔQ.
Few sellers and many buyers form an :: oligopoly :: oligopsony :: monopoly :: open market :: Such as mobile networks.
""")
@c.t(1)
def tcq(r):
    F, v, Q = r.choice([50, 80, 120, 200, 300]) * 1000, r.choice([40, 75, 120, 180, 250]), r.choice([500, 1000, 2000, 4000, 5000]); k = r.random() < .5; return Pm(r"A factory has fixed costs of ₱‹cm(F)› a month and variable costs of ₱‹v› for each unit. Find the total cost of ‹cm(Q)› units.", F + v * Q, [v * Q, F + v, (F + v) * 2, F + v * Q * 2], r"\(‹gr(F)›+‹v›(‹gr(Q)›)\). The answer is ‹ANS›.") if k else Pm(r"A factory has fixed costs of ₱‹cm(F)› a month and variable costs of ₱‹v› for each unit. Find the unit cost at ‹cm(Q)› units a month.", F / Q + v, [v, F / Q, F / Q + 2 * v, (F / Q + v) * 1.3], r"\(\frac{‹gr(F)›}{‹gr(Q)›}+‹v›\). The answer is ‹ANS›.")
@c.t(1)
def prf(r):
    F, v, Q = r.choice([50, 80, 120, 200]) * 1000, r.choice([40, 75, 120, 180]), r.choice([1000, 2000, 4000, 5000]); p = v + r.choice([30, 50, 80, 120]); x = (p - v) * Q - F; return Pm(r"A product sells for ₱‹p›. Its variable cost is ₱‹v›, and the fixed costs are ₱‹cm(F)› a month. Find the monthly profit at ‹cm(Q)› units (a minus sign is a loss).", x, [p * Q - F, p * Q - v * Q, p * Q, (p - v) * Q + F], r"\((‹p›-‹v›)(‹gr(Q)›)-‹gr(F)›\). The answer is ‹ANS›.")
@c.t(1)
def mgc(r):
    a, d_, v = r.choice([1000, 2000, 5000]), r.choice([10, 50, 100, 200]), r.choice([35, 60, 90, 140]); A = r.choice([80, 150, 260]) * 1000 + a * v; B = A + d_ * v; return Pm(r"The total cost is ₱‹cm(A)› for ‹cm(a)› units and ₱‹cm(B)› for ‹cm(a+d_)› units. Find the marginal cost of one unit.", v, [B / (a + d_), A / a, (B - A) / 2 if d_ != 2 else 1, v * 1.4], r"\(\frac{‹gr(B)›-‹gr(A)›}{‹d_›}\). The answer is ‹ANS›.")
@c.t(1)
def els(r):
    p1, p2, q1, q2 = r.choice([(100, 110, 1000, 850), (50, 60, 800, 720), (200, 220, 500, 400), (20, 25, 4000, 3400), (80, 100, 600, 570), (40, 44, 900, 720), (500, 550, 300, 240)]); a, b = (q2 - q1) / q1 * 100, (p2 - p1) / p1 * 100; return N(r"The price of a product goes from ₱‹p1› to ₱‹p2›, and the demand from ‹q1› to ‹q2› units. Find the size of the price elasticity (from the first values).", abs(a / b), [abs(b / a), abs(a), abs(a / b) * 2, abs(a / b) / 2], "", r"\(\%\Delta Q=\frac{‹q2›-‹q1›}{‹q1›}=‹a›\%\) and \(\%\Delta p=\frac{‹p2›-‹p1›}{‹p1›}=‹b›\%\). \(\frac{‹-a›}{‹b›}=\)‹ANS›.")
@c.t(1)
def dmd(r):
    a, b, v = r.choice([(500, .02, 100), (300, .01, 80), (800, .05, 200), (1200, .1, 300), (250, .005, 50), (600, .04, 120)]); k = r.choice([0, 1, 2]); D, R = (a - v) / 2 / b, a / 2 / b; return [I(r"The price follows p = ‹a› − ‹b›D, and the variable cost is ₱‹v› for each unit. Which demand gives the largest profit?", round(D), [round(R), round((a + v) / 2 / b), round(2 * D)], "units", r"\(\frac{‹a›-‹v›}{2(‹b›)}\). The answer is ‹ANS›."), I(r"The price follows p = ‹a› − ‹b›D. Which demand gives the largest revenue?", round(R), [round(2 * R), round(R / 2), round(R * 1.5)], "units", r"\(\frac{‹a›}{2(‹b›)}\). The answer is ‹ANS›."), Pm(r"The price follows p = ‹a› − ‹b›D, and the variable cost is ₱‹v› for each unit. Which price gives the largest profit?", a - b * D, [a / 2, (a - v) / 2, a - v, a], r"\(D^*=\frac{‹a›-‹v›}{2(‹b›)}=‹gr(D)›\). \(p=‹a›-‹b›(‹gr(D)›)\). The answer is ‹ANS›.")][k]
@c.t(1)
def roi(r):
    I_, a, b = r.choice([200, 500, 800, 1000, 2500]), r.choice([.3, .4, .5, .6]), r.choice([.1, .15, .2, .25]); R, E = I_ * a, I_ * b; return N(r"An investment of ₱‹I_›,000 brings ₱‹round(R)›,000 a year, and the yearly costs are ₱‹round(E)›,000. Find the return on investment.", (R - E) / I_ * 100, [R / I_ * 100, E / I_ * 100, I_ / (R - E) * 10, (R - E) / R * 100], r"\%", r"\(\frac{‹round(R)›-‹round(E)›}{‹I_›}\times100=\)‹ANS›.")
@c.t(1)
def avc(r):
    F, v, a, b = r.choice([60, 100, 150, 240]) * 1000, r.choice([50, 80, 125, 200]), *r.choice([(1000, 2000), (2000, 5000), (1500, 3000), (4000, 10000)]); return Pm(r"Fixed costs are ₱‹cm(F)› and variable costs ₱‹v› for each unit. By how much does the unit cost fall when the output grows from ‹cm(a)› to ‹cm(b)› units?", F / a - F / b, [F / a, F / b, F / (b - a) if abs(F / (b - a) - F / a + F / b) > 1 else F / a * 1.5, v], r"Only the fixed part changes: \(\frac{‹gr(F)›}{‹gr(a)›}-\frac{‹gr(F)›}{‹gr(b)›}\). The answer is ‹ANS›.")
c.cases(1, "Which kind of cost is this: {}?", {"Fixed cost": "the monthly rent of the factory|the yearly insurance of the building", "Variable cost": "the copper in each printed board|the electricity of a press, for each part", "Sunk cost": "₱80,000 paid last year for a design that is not used|the price of a broken machine, bought in 2020", "Opportunity cost": "the rent that you could get for a building that you use yourself|the salary that you give up to study", "Marginal cost": "the extra cost to make the 1001st unit"}, "The answer is: {k}.")
c.cases(1, "Which market is this: {}?", {"Monopoly": "only one company sells water in the city", "Oligopoly": "three companies sell mobile service to millions of users", "Perfect competition": "thousands of farmers sell the same rice to thousands of buyers", "Monopsony": "many small makers sell their parts to a single car plant", "Duopoly": "two companies sell all the aircraft of this size"}, "The answer is: {k}.")
c.cases(1, "Which value is this: {}?", {"Book value": "first cost ₱100,000 minus ₱40,000 of depreciation in the accounts", "Salvage value": "a buyer pays ₱15,000 for the old but working machine at the end of its life", "Scrap value": "the old machine is sold as metal by the kilo", "Market value": "similar used machines are sold for ₱60,000 this month", "Goodwill": "a buyer pays extra for the good name of the shop"}, "It is the {k}.")

c.module(2, "Interest and money-time relationships", "Interest", "Open engineering-economy course notes", r"""
Compute simple, compound and continuous interest
Change nominal to effective rates
Use discount, inflation and present value
Solve for time or rate
""", r"""
Simple interest :: I=P\,i\,n
Future amount with simple interest :: F=P(1+i\,n)
Compound interest :: F=P(1+i)^n
Present value :: P=F(1+i)^{-n}
Rate for each period :: i=\frac{r}{m}
Effective rate :: i_e=\left(1+\frac rm\right)^m-1
Continuous compounding :: F=P\,e^{rn},\qquad i_e=e^r-1
Discount rate and interest rate :: d=\frac{i}{1+i},\qquad i=\frac{d}{1-d}
Time to reach an amount :: n=\frac{\ln(F/P)}{\ln(1+i)}
Rate from two amounts :: i=\left(\frac FP\right)^{1/n}-1
Rule of 72 :: n_2\approx\frac{72}{i(\%)}
Inflation :: i_{market}=i_{real}+f+i_{real}f
""", r"""
₱100 today is worth more than ₱100 next year, because today's money can earn **interest**. This is the **time value of money**.

# 2.1 Simple interest
Interest is paid on the first amount only.
@Simple interest
@Future amount with simple interest
where: P = principal ; i = rate for each period ; n = number of periods
**Ordinary** simple interest uses a year of 360 days (12 months of 30 days). **Exact** simple interest uses 365 days, or 366 in a leap year.
ex: 90 days
₱50,000 at 12% for 90 days.
$ I_{ord}&=50\,000(0.12)\frac{90}{360}=1500
$ I_{exact}&=50\,000(0.12)\frac{90}{365}=1479.45
ans: ₱1,500 ordinary, ₱1,479.45 exact

# 2.2 Compound interest
Interest is added to the amount and then earns interest too.
@Compound interest
@Present value
!growth | Simple and compound growth of ₱1 at 10%. | 480
(1 + i)ⁿ is the **single payment compound amount factor** (F/P, i, n). Its inverse is the **present worth factor** (P/F, i, n).
@Time to reach an amount
@Rate from two amounts
@Rule of 72

# 2.3 Nominal and effective rates
"12% compounded monthly" is a **nominal** rate r with m = 12 periods in a year.
@Rate for each period
where: r = nominal yearly rate ; m = periods in one year
@Effective rate
where: i_e = true yearly rate, used to compare offers
| Compounded | m | Effective rate for 12%
| Yearly | 1 | 12%
| Half-yearly | 2 | 12.36%
| Quarterly | 4 | 12.55%
| Monthly | 12 | **12.68%**
| Daily | 365 | 12.75%
| Continuous | ∞ | 12.75%
@Continuous compounding

# 2.4 Discount
When interest is taken **at the start**, it is a discount. If you sign for ₱10,000 and get ₱9,000, the discount rate is 10%, but the interest rate is 1000/9000 = 11.1%.
@Discount rate and interest rate

# 2.5 Inflation
Prices rise, so money loses value.
@Inflation
where: f = inflation rate ; i_{real} = rate without inflation

tip: Key ideas
- Match i and n: monthly rate with months.
- Compare offers by the effective rate.
- 12% monthly = 1% each month = 12.68% a year.

trap:
- Nominal rate used with the number of months.
- Discount rate taken as interest rate.
- Percent not changed to a decimal.
- Simple and compound interest mixed.
""", r"""
What does "time value of money" mean? :: Money today is worth more than the same amount later :: Old coins are valuable :: Money never changes :: Time costs nothing :: It can earn interest.
Simple interest is computed on :: the principal only :: the principal and earlier interest :: the interest only :: the discount :: I = Pin.
In compound interest, interest is earned on :: principal and earlier interest :: principal only :: salvage value :: nothing :: (1 + i)ⁿ.
Which rate is best to compare two bank offers? :: Effective yearly rate :: Nominal rate :: Discount rate :: Tax rate :: It includes the compounding.
Ordinary simple interest uses a year of :: 360 days :: 365 days :: 366 days :: 350 days :: 12 × 30.
For the same nominal rate, more periods in a year make the effective rate :: higher :: lower :: equal :: zero :: Interest on interest.
By the rule of 72, money at 8% doubles in about :: 9 years :: 8 years :: 12 years :: 72 years :: 72/8.
A bank takes the interest at the start of the loan. This is a :: discount :: dividend :: salvage :: perpetuity :: The borrower gets less.
12% compounded monthly means a rate of :: 1% each month :: 12% each month :: 0.12% each month :: 3% each month :: r/m.
The largest effective rate for a given nominal rate comes with :: continuous compounding :: yearly compounding :: simple interest :: no compounding :: eʳ − 1.
Inflation makes the buying power of money :: smaller :: larger :: constant :: negative at once :: Prices rise.
The factor (1 + i)⁻ⁿ is the :: present worth factor :: compound amount factor :: capital recovery factor :: sinking fund factor :: From future to present.
Exact simple interest for a leap year uses :: 366 days :: 360 days :: 365 days :: 364 days :: One day more.
A nominal rate with yearly compounding is :: equal to the effective rate :: half the effective rate :: always larger :: useless :: m = 1.
If the market rate is 8% and inflation 5%, the real rate is about :: 2.9% :: 13% :: 40% :: 8% :: (1.08/1.05) − 1.
""")
Ps = [5000, 10000, 20000, 25000, 50000, 80000, 100000, 250000]
@c.t(2)
def smp(r):
    P, i, d_ = r.choice(Ps), r.choice([6, 8, 9, 10, 12, 15]), r.choice([45, 60, 90, 120, 150, 180, 270]); k = r.random() < .5; D = 360 if k else 365; return Pm(r"Find the ‹'ordinary' if k else 'exact'› simple interest of ₱‹cm(P)› at ‹i›% for ‹d_› days‹'' if k else ' (365-day year)'›.", P * i / 100 * d_ / D, [P * i / 100, P * i / 100 * d_ / 180, P * ((1 + i / 100) ** (d_ / 365) - 1) * 1.2, P * i / 100 * d_ / 300], r"\(‹gr(P)›(‹i/100›)\frac{‹d_›}{‹D›}\). The answer is ‹ANS›.")
@c.t(2)
def smf(r):
    P, i, n_ = r.choice(Ps), r.choice([5, 8, 10, 12]), r.choice([2, 3, 4, 5]); k = r.random() < .5; F_ = P * (1 + i * n_ / 100); return Pm(r"₱‹cm(P)› is lent at ‹i›% simple interest. Find the amount due after ‹n_› years.", F_, [P * i * n_ / 100, P * (1 + i / 100) ** n_, P * (1 + i / 100), F_ + P * i / 100], r"\(‹gr(P)›[1+‹i/100›(‹n_›)]\). The answer is ‹ANS›.", .004) if k else N(r"₱‹cm(P)› becomes ₱‹cm(F_)› in ‹n_› years with simple interest. Find the rate.", i, [((F_ / P) ** (1 / n_) - 1) * 80, i * n_, i / 2, i * 1.5], r"\%", r"\(I=‹gr(F_-P)›\). \(\frac{‹gr(F_-P)›}{‹gr(P)›(‹n_›)}\times100=\)‹ANS›.")
@c.t(2)
def cmp_(r):
    P, i, n_ = r.choice(Ps), r.choice([5, 6, 7, 8, 9, 10, 12]), r.choice([3, 4, 5, 6, 8, 10, 15]); k = r.random() < .5; return Pm(r"₱‹cm(P)› is put in a bank at ‹i›% compounded yearly. Find the amount after ‹n_› years.", P * (1 + i / 100) ** n_, [P * (1 + i * n_ / 100), P * (1 + i / 100) ** (n_ - 1), P * (1 + i / 100) ** (n_ + 1), P * ((1 + i / 100) ** n_ - 1)], r"\(‹gr(P)›(‹1+i/100›)^{‹n_›}\). The answer is ‹ANS›.") if k else Pm(r"You need ₱‹cm(P)› in ‹n_› years. The bank pays ‹i›% compounded yearly. How much must you put in today?", P * (1 + i / 100) ** -n_, [P / (1 + i * n_ / 100), P * (1 + i / 100) ** -(n_ - 1), P * (1 - i / 100 * n_) if i * n_ < 90 else P / 2, P * (1 + i / 100) ** n_], r"\(‹gr(P)›(‹1+i/100›)^{-‹n_›}\). The answer is ‹ANS›.")
@c.t(2)
def cpm(r):
    P, r_, (w, m), n_ = r.choice(Ps), r.choice([6, 8, 9, 12, 18, 24]), r.choice([("half-yearly", 2), ("quarterly", 4), ("monthly", 12)]), r.choice([1, 2, 3, 4, 5]); i = r_ / 100 / m; return Pm(r"₱‹cm(P)› earns ‹r_›% compounded ‹w›. Find the amount after ‹n_› ‹'year' if n_==1 else 'years'›.", P * (1 + i) ** (m * n_), [P * (1 + r_ / 100) ** n_, P * (1 + r_ / 100 * n_) * .985, P * (1 + i) ** n_, P * (1 + i) ** (m * n_) * 1.08], r"\(i=\frac{‹r_/100›}{‹m›}=‹i›\) and \(n=‹m›(‹n_›)=‹m*n_›\). \(‹gr(P)›(1+‹i›)^{‹m*n_›}\). The answer is ‹ANS›.", .002)
@c.t(2)
def eff(r):
    r_, (w, m) = r.choice([6, 8, 9, 10, 12, 15, 18, 24, 36]), r.choice([("half-yearly", 2), ("quarterly", 4), ("monthly", 12), ("every two months", 6), ("continuously", 0)]); v = (math.exp(r_ / 100) if m == 0 else (1 + r_ / 100 / m) ** m) - 1; ch = [v * 100, r_, ((1 + r_ / 100 / (m or 4)) ** ((m or 4) - 1) - 1) * 100, (v * 100 - r_) * 2 + r_, r_ / (m or 12), v * 130]; u = []; [u.append(f"{x:.2f}%") for x in ch if f"{x:.2f}%" not in u]; e = "e^{%s}-1" % sci(r_ / 100) if m == 0 else r"\left(1+\frac{%s}{%d}\right)^{%d}-1" % (sci(r_ / 100), m, m); return Mc(r"Find the effective yearly rate of ‹r_›% compounded ‹w›.", u[:4], r"\(i_e=‹e›=‹v›\). In percent, this is ‹u[0]›.")
@c.t(2)
def tme(r):
    k, i = r.choice([2, 3, 1.5, 4]), r.choice([5, 6, 7, 8, 9, 10, 12]); v = math.log(k) / math.log(1 + i / 100); nm = {2: "double", 3: "become three times as large", 1.5: "grow by one half", 4: "become four times as large"}[k]; return N(r"In how many years does money ‹nm› at ‹i›% compounded yearly?", v, [(k - 1) / i * 100, v / 2, k / i * 100 * 1.1, v * 1.4], "years", r"\(\frac{\ln‹k›}{\ln‹1+i/100›}=\)‹ANS›.")
@c.t(2)
def rte(r):
    P, i, n_ = r.choice(Ps), r.choice([4, 5, 6, 7.5, 8, 9, 10, 12]), r.choice([3, 5, 6, 8, 10]); F_ = round(P * (1 + i / 100) ** n_); return N(r"₱‹cm(P)› grew to ₱‹cm(F_)› in ‹n_› years. Find the yearly rate with compound interest.", ((F_ / P) ** (1 / n_) - 1) * 100, [(F_ / P - 1) / n_ * 100, (F_ / P - 1) * 100, i / 2, i * 1.6], r"\%", r"\(\left(\frac{‹gr(F_)›}{‹gr(P)›}\right)^{1/‹n_›}-1=‹(F_/P)**(1/n_)-1›\). In percent, this is ‹ANS›.")
@c.t(2)
def dsc(r):
    k = r.random() < .5; F_, d_ = r.choice([10000, 20000, 50000, 100000]), r.choice([5, 8, 10, 12, 15, 20]); return N(r"A bank gives a loan of ₱‹cm(F_)› for one year and takes ‹d_›% at the start. Find the true interest rate.", d_ / (100 - d_) * 100, [d_, d_ / (100 + d_) * 100, d_ * 2, 100 - d_], r"\%", r"You get ₱‹cm(round(F_*(1-d_/100)))› and pay back ₱‹cm(F_)›. \(\frac{‹d_/100›}{1-‹d_/100›}\times100=\)‹ANS›.") if k else N(r"The interest rate is ‹d_›%. Find the equal discount rate.", d_ / (100 + d_) * 100, [d_ / (100 - d_) * 100, d_, d_ / 2, d_ * 1.5], r"\%", r"\(\frac{‹d_/100›}{1+‹d_/100›}\times100=\)‹ANS›.")
@c.t(2)
def infl(r):
    a, f, P, n_ = r.choice([3, 4, 5, 6, 8]), r.choice([2, 3, 4, 5, 6]), r.choice([100, 500, 1500, 20000]), r.choice([3, 5, 10, 15]); k = r.random() < .5; v = (1 + a / 100) * (1 + f / 100) - 1; return Pm(r"A good costs ₱‹cm(P)› today. Prices rise ‹f›% a year. Find its price after ‹n_› years.", P * (1 + f / 100) ** n_, [P * (1 + f * n_ / 100) if n_ > 5 else P * (1 + f / 100) ** (n_ + 2), P * (1 + f / 100), P * (1 + f / 100) ** (n_ * 2), P * (1 - f / 100) ** n_], r"\(‹gr(P)›(‹1+f/100›)^{‹n_›}\). The answer is ‹ANS›.", .008) if k else Mc(r"You want a real return of ‹a›% a year, and prices rise ‹f›%. Which market rate do you need?", [f"{v*100:.2f}%", f"{a+f:.2f}%", f"{abs(a-f) or 1:.2f}%", f"{a*f:.2f}%" if abs(a * f - v * 100) > .01 and a * f != a + f else f"{v*50:.2f}%"], r"\((‹1+a/100›)(‹1+f/100›)-1=‹v›\). In percent, this is ‹f'{v*100:.2f}'›%.")
@c.t(2)
def offr(r):
    a, b = r.choice([12, 10, 8, 18]), None; A = ((1 + a / 1200) ** 12 - 1) * 100; x = r.choice([.1, .2, -.15, .4, -.3]); b = round(A + x, 2); w = "Bank A" if A > b else "Bank B"; return Mc(r"Bank A pays ‹a›% compounded monthly. Bank B pays ‹b›% compounded yearly. Which one pays more?", [f"{w}, because its effective rate is higher", f"{'Bank B' if w == 'Bank A' else 'Bank A'}, because its effective rate is higher", "Both pay the same", "It depends on the principal"], r"Bank A: \(\left(1+\frac{‹a/100›}{12}\right)^{12}-1=‹A/100›\). In percent, this is ‹f'{A:.2f}'›%. Bank B: ‹b›%.")

c.module(3, "Equivalence: present, annual and future worth, rate of return", "Equivalence & ROR", "Open engineering-economy course notes", r"""
Use the factors for uniform series and gradients
Solve loans, sinking funds, deferred annuities and perpetuities
Compute present, annual and future worth
Find the internal rate of return and the payback time
""", r"""
Future worth of a uniform series :: F=A\,\frac{(1+i)^n-1}{i}
Sinking fund :: A=F\,\frac{i}{(1+i)^n-1}
Present worth of a uniform series :: P=A\,\frac{1-(1+i)^{-n}}{i}
Capital recovery (loan payment) :: A=P\,\frac{i}{1-(1+i)^{-n}}
Annuity due :: P_{due}=P_{ord}(1+i)
Deferred annuity :: P=A\,\frac{1-(1+i)^{-n}}{i}(1+i)^{-m}
Perpetuity :: P=\frac Ai
Capitalized cost :: CC=FC+\frac{OM}{i}+\frac{RC-SV}{(1+i)^n-1}
Arithmetic gradient :: P=\frac Gi\left[\frac{1-(1+i)^{-n}}{i}-n(1+i)^{-n}\right]
Geometric gradient :: P=A_1\,\frac{1-\left(\frac{1+g}{1+i}\right)^n}{i-g}
Net present worth :: NPW=\sum\frac{CF_t}{(1+i)^t}
Annual worth :: AW=NPW\,\frac{i}{1-(1+i)^{-n}}
Internal rate of return :: \sum\frac{CF_t}{(1+IRR)^t}=0
Balance of a loan after k payments :: B_k=A\,\frac{1-(1+i)^{-(n-k)}}{i}
""", r"""
Two cash flows are **equivalent** if they have the same worth at the same time with the same interest rate.

# 3.1 Uniform series
A payment A at the **end** of each period (**ordinary annuity**).
!series | Uniform series with present and future worth. | 520
@Present worth of a uniform series
@Future worth of a uniform series
@Capital recovery (loan payment)
@Sinking fund
where: A = equal payment at the end of each of n periods ; i = rate for one period
Short names: (P/A, i, n), (F/A, i, n), (A/P, i, n), (A/F, i, n). Also (A/P) = (A/F) + i.
ex: a car loan
₱800,000 at 9% compounded monthly for 5 years.
$ i&=\frac{0.09}{12}=0.0075,\quad n=60
$ A&=800\,000\,\frac{0.0075}{1-(1.0075)^{-60}}=16\,606.68
ans: ₱16,606.68 a month
In each payment, the **interest part** is i × balance, and the rest pays back the principal.
@Balance of a loan after k payments

# 3.2 Other series
@Annuity due
The payments come at the **start** of each period, such as rent.
@Deferred annuity
where: m = periods to wait; the first payment comes at the end of period m + 1
@Perpetuity
The payments never end, as in a scholarship fund.
@Capitalized cost
where: FC = first cost ; OM = yearly cost ; RC = replacement cost every n years ; SV = salvage value
@Arithmetic gradient
where: G = yearly growth: the payments are 0, G, 2G … at the ends of years 1, 2, 3 …
@Geometric gradient
where: A_1 = first payment ; g = growth in each period, not equal to i

# 3.3 Worth of a project
The **MARR** (minimum attractive rate of return) is the lowest rate that the company accepts.
@Net present worth
where: CF_t = cash flow of year t, investment negative ; i = MARR
@Annual worth
| Measure | Accept if
| NPW, AW, FW | ≥ 0 at the MARR
| **IRR** | ≥ MARR
| Benefit-cost ratio | ≥ 1
| Payback | shorter than the limit (a rough check)
All worth methods give the same decision.

# 3.4 Rate of return
@Internal rate of return
Find it by trial: compute the NPW at two rates with different signs, then use a straight line between them.
ex: a small machine
Costs ₱100,000, saves ₱30,000 a year for 5 years.
$ NPW_{15\%}&=30\,000(3.3522)-100\,000=564.65
$ NPW_{16\%}&=30\,000(3.2743)-100\,000=-1771.19
$ IRR&\approx15+\frac{564.65}{564.65+1771.19}=15.24\%
ans: 15.24%. Accept if the MARR is lower
**Payback time** = investment / yearly saving. It leaves out interest and later years.

tip: Key ideas
- Draw the diagram first.
- P stands one period **before** the first A; F stands **at** the last A.
- Monthly payments need the monthly rate.
- MARR below IRR: accept.

trap:
- Annuity due solved as an ordinary annuity.
- Deferred by m or m + 1 periods.
- Yearly rate with monthly payments.
- The gradient starts in year 2, not in year 1.
""", r"""
Equal payments at the end of each period form :: an ordinary annuity :: an annuity due :: a perpetuity only :: a gradient :: End of period.
Rent that is paid at the start of each month is :: an annuity due :: an ordinary annuity :: a deferred annuity :: a sinking fund :: Start of period.
A series of payments that never ends is a :: perpetuity :: gradient :: deferred annuity :: bond :: P = A/i.
Money that is put aside each year to replace a machine later is a :: sinking fund :: perpetuity :: dividend :: discount :: A = F(A/F).
The factor (A/P, i, n) is also called the :: capital recovery factor :: sinking fund factor :: present worth factor :: gradient factor :: For loan payments.
The lowest rate that a company accepts for a project is the :: MARR :: IRR :: ROI of last year :: discount :: Minimum attractive rate of return.
The IRR is the rate where the net present worth is :: zero :: one :: the first cost :: the largest :: Definition.
A project should be accepted if its NPW at the MARR is :: zero or more :: below zero :: equal to the first cost :: below the IRR :: It earns at least the MARR.
In a loan with equal payments, the interest part of each payment :: gets smaller :: gets larger :: stays equal :: is zero :: The balance falls.
Where does the P of the P/A factor stand on the time line? :: One period before the first payment :: At the first payment :: At the last payment :: One period after the last payment :: Year 0.
Where does the F of the F/A factor stand? :: At the last payment :: One period after the last payment :: At the first payment :: In year 0 :: Same time as the last A.
In an arithmetic gradient, the first amount G comes at the end of year :: 2 :: 1 :: 0 :: 3 :: 0, G, 2G …
The cost of building and keeping something forever, in today's money, is the :: capitalized cost :: marginal cost :: sunk cost :: book value :: Perpetual service.
What does the simple payback time leave out? :: Interest and later cash flows :: The first cost :: The yearly saving :: The unit :: Only a rough check.
Two cash flows with the same worth at the same time and rate are :: equivalent :: equal in every payment :: sunk :: independent :: Basis of comparison.
If the interest rate rises, the present worth of future income :: falls :: rises :: stays equal :: doubles :: Division by (1 + i)ⁿ.
""")
As = [2000, 5000, 8000, 10000, 12000, 20000, 25000, 50000]
@c.t(3)
def ann(r):
    A, i, n_ = r.choice(As), r.choice([5, 6, 8, 10, 12, 15]), r.choice([4, 5, 6, 8, 10, 12, 15, 20]); i /= 100; k = r.random() < .5; return Pm(r"You put ₱‹cm(A)› into a fund at the end of each year for ‹n_› years at ‹round(i*100)›%. Find the amount at the end.", A * FA(i, n_), [A * n_, A * FA(i, n_) * (1 + i), A * PA(i, n_), A * FA(i, n_ - 1)], r"\(‹gr(A)›\frac{(‹1+i›)^{‹n_›}-1}{‹i›}\). The answer is ‹ANS›.") if k else Pm(r"A machine saves ₱‹cm(A)› at the end of each year for ‹n_› years. Find the present worth at ‹round(i*100)›%.", A * PA(i, n_), [A * n_, A * PA(i, n_) * (1 + i), A * FA(i, n_), A * PA(i, n_ - 1)], r"\(‹gr(A)›\frac{1-(‹1+i›)^{-‹n_›}}{‹i›}\). The answer is ‹ANS›.")
@c.t(3)
def loan(r):
    P, r_, y = r.choice([50000, 100000, 300000, 500000, 800000, 1500000, 3000000]), r.choice([6, 7.5, 8, 9, 12, 15, 18]), r.choice([2, 3, 5, 10, 15, 20]); i, n_ = r_ / 1200, 12 * y; v = P * AP(i, n_); return Pm(r"A loan of ₱‹cm(P)› at ‹r_›% compounded monthly is paid back in ‹y› years with equal monthly payments. Find the payment.", v, [P / n_, P * AP(r_ / 100, y) / 12 * 1.02, P * (1 + r_ / 100 * y) / n_, v * 1.12], r"\(i=\frac{‹r_/100›}{12}=‹i›\) and \(n=‹n_›\). \(‹gr(P)›\frac{‹i›}{1-(1+‹i›)^{-‹n_›}}\). The answer is ‹ANS›.")
@c.t(3)
def snk(r):
    F_, i, n_ = r.choice([50000, 100000, 200000, 500000, 1000000]), r.choice([4, 5, 6, 8, 10]) / 100, r.choice([4, 5, 8, 10, 15]); return Pm(r"A company needs ₱‹cm(F_)› in ‹n_› years to replace a machine. How much must it save at the end of each year at ‹round(i*100)›%?", F_ * AF(i, n_), [F_ / n_, F_ * AP(i, n_), F_ * AF(i, n_) / (1 + i), F_ * FP(i, -n_) / n_], r"\(‹gr(F_)›\frac{‹i›}{(‹1+i›)^{‹n_›}-1}\). The answer is ‹ANS›.")
@c.t(3)
def due(r):
    A, i, n_, m = r.choice(As), r.choice([5, 6, 8, 10, 12]) / 100, r.choice([4, 5, 6, 8, 10]), r.choice([2, 3, 4, 5]); k = r.random() < .5; return Pm(r"Rent of ₱‹cm(A)› is paid at the **start** of each year for ‹n_› years. Find the present worth at ‹round(i*100)›%.".replace("**start**", "<b>start</b>"), A * PA(i, n_) * (1 + i), [A * PA(i, n_), A * PA(i, n_) / (1 + i), A * n_, A * PA(i, n_ + 1)], r"\(‹gr(A)›\frac{1-(‹1+i›)^{-‹n_›}}{‹i›}(‹1+i›)\). The answer is ‹ANS›.") if k else Pm(r"A fund will pay ₱‹cm(A)› a year for ‹n_› years. The first payment comes at the end of year ‹m+1›. Find the present worth at ‹round(i*100)›%.", A * PA(i, n_) * FP(i, -m), [A * PA(i, n_), A * PA(i, n_) * FP(i, -(m + 1)), A * PA(i, n_) * FP(i, -(m - 1)), A * PA(i, n_ + m)], r"The first payment is ‹m› periods later than usual. \(‹gr(A)›\frac{1-(‹1+i›)^{-‹n_›}}{‹i›}(‹1+i›)^{-‹m›}\). The answer is ‹ANS›.")
@c.t(3)
def prp(r):
    A, i = r.choice(As), r.choice([4, 5, 6, 8, 10, 12]); k = r.random() < .5; F_, n_, R = r.choice([500000, 1000000, 2000000]), r.choice([5, 10, 15, 20]), r.choice([100000, 200000, 400000]); j = i / 100; cc = F_ + A / j + R / (FP(j, n_) - 1); return Pm(r"A scholarship pays ₱‹cm(A)› a year forever. Which amount must be put in the bank today at ‹i›%?", A / j, [A * i, A / j * (1 + j) if j > .02 else A, A / j / 2, A * 12], r"\(\frac{‹gr(A)›}{‹j›}\). The answer is ‹ANS›.") if k else Pm(r"A bridge costs ₱‹cm(F_)›. It needs ₱‹cm(A)› a year, and ₱‹cm(R)› every ‹n_› years, forever. Find its capitalized cost at ‹i›%.", cc, [F_ + A / j, F_ + A / j + R / j, F_ + A + R, F_ + A / j + R * FP(j, -n_)], r"\(‹gr(F_)›+\frac{‹gr(A)›}{‹j›}+\frac{‹gr(R)›}{(‹1+j›)^{‹n_›}-1}\). The answer is ‹ANS›.", .004)
@c.t(3)
def grd(r):
    A, G, i, n_ = r.choice([10000, 20000, 30000, 50000]), r.choice([1000, 2000, 3000, 5000]), r.choice([5, 6, 8, 10, 12]) / 100, r.choice([5, 6, 8, 10]); k = r.random() < .6; g = r.choice([.03, .04, .02]); return Pm(r"Upkeep costs ₱‹cm(A)› in year 1 and rises by ₱‹cm(G)› each year for ‹n_› years. Find the present worth at ‹round(i*100)›%.", A * PA(i, n_) + G * PG(i, n_), [A * PA(i, n_), A * PA(i, n_) + G * PG(i, n_ + 1) * 1.15, (A + G) * PA(i, n_), A * n_ + G * n_ * (n_ - 1) / 2], r"Uniform part: \(‹gr(A)›(P/A)=‹gr(A)›(‹PA(i,n_)›)\). Gradient part: \(\frac{‹gr(G)›}{‹i›}\left[‹PA(i,n_)›-‹n_›(‹1+i›)^{-‹n_›}\right]\). The answer is ‹ANS›.") if k else Pm(r"Income is ₱‹cm(A)› in year 1 and grows ‹round(g*100)›% a year for ‹n_› years. Find the present worth at ‹round(i*100)›%.", A * (1 - ((1 + g) / (1 + i)) ** n_) / (i - g), [A * PA(i, n_), A * n_, A * (1 - ((1 + g) / (1 + i)) ** n_) / i, A * PA(i, n_) * (1 + g) ** n_], r"\(‹gr(A)›\frac{1-\left(\frac{‹1+g›}{‹1+i›}\right)^{‹n_›}}{‹i›-‹g›}\). The answer is ‹ANS›.")
@c.t(3)
def npw(r):
    P, a, n_, i = r.choice([100000, 200000, 300000, 500000]), r.choice([.18, .22, .25, .3, .35]), r.choice([5, 6, 8, 10]), r.choice([8, 10, 12, 15]) / 100; S = r.choice([0, 0, .1, .2]) * P; A = P * a; v = A * PA(i, n_) + S * FP(i, -n_) - P; k = r.random() < .6; return Pm(r"A machine costs ₱‹cm(P)› and saves ₱‹cm(A)› a year for ‹n_› years‹'' if S==0 else f'. Its salvage value is ₱{cm(S)}'›. Find its net present worth at ‹round(i*100)›%.", v, [A * n_ + S - P, A * PA(i, n_) + S, A * PA(i, n_) - P if S else -v, v / 2, v - P * .2], r"\(‹gr(A)›(‹PA(i,n_)›)‹'' if S==0 else '+'+gr(S)+'('+sci(1+i)+')^{-'+str(n_)+'}'›-‹gr(P)›\). The answer is ‹ANS›.", .03) if k else Pm(r"A machine costs ₱‹cm(P)› and saves ₱‹cm(A)› a year for ‹n_› years‹'' if S==0 else f'. Its salvage value is ₱{cm(S)}'›. Find its annual worth at ‹round(i*100)›%.", A - P * AP(i, n_) + S * AF(i, n_), [A - P / n_ + S / n_, A - P * AP(i, n_) if S else A - P * i, v, A - P * AP(i, n_) + S], r"\(‹gr(A)›-‹gr(P)›(‹AP(i,n_)›)‹'' if S==0 else '+'+gr(S)+'('+sci(AF(i,n_))+')'›\). The answer is ‹ANS›.", .03)
@c.t(3)
def irq(r):
    P, n_, x = r.choice([50000, 100000, 200000, 400000]), r.choice([3, 4, 5, 6, 8, 10]), r.choice([.08, .1, .12, .14, .16, .18, .2, .25]); A = round(P * AP(x, n_), -1); v = irr([-P] + [A] * n_) * 100; return N(r"An investment of ₱‹cm(P)› brings ₱‹cm(A)› at the end of each year for ‹n_› years. Find the internal rate of return.", v, [A / P * 100, (A * n_ / P - 1) / n_ * 100, v * .7, v * 1.4], r"\%", r"Solve \(‹gr(P)›=‹gr(A)›\frac{1-(1+i)^{-‹n_›}}{i}\), so (P/A) = ‹sci(P/A)›. By trial, this is ‹ANS›.")
@c.t(3)
def pbk(r):
    P, A, n_ = r.choice([(120000, 30000, 8), (500000, 80000, 10), (90000, 25000, 6), (240000, 50000, 9), (60000, 16000, 5), (1000000, 150000, 12)]); k = r.random() < .5; i = r.choice([.08, .1, .12]); d_ = -math.log(1 - P * i / A) / math.log(1 + i); return N(r"A machine costs ₱‹cm(P)› and saves ₱‹cm(A)› a year. Find the simple payback time.", P / A, [A / P * 10, P / A / 2, P / A * 1.5, n_ * 1.6], "years", r"\(\frac{‹gr(P)›}{‹gr(A)›}=\)‹ANS›.") if k else N(r"A machine costs ₱‹cm(P)› and saves ₱‹cm(A)› a year. Find the payback time with interest at ‹round(i*100)›%.", d_, [P / A, d_ * 1.3, d_ / 2, d_ * 1.7], "years", r"Solve \(‹gr(P)›=‹gr(A)›\frac{1-(‹1+i›)^{-n}}{‹i›}\). \(n=\frac{-\ln\left(1-\frac{‹gr(P)›(‹i›)}{‹gr(A)›}\right)}{\ln‹1+i›}=\)‹ANS›.")
@c.t(3)
def bal(r):
    P, r_, y, k_ = r.choice([100000, 300000, 500000, 800000]), r.choice([9, 12, 15, 18]), r.choice([2, 3, 5]), r.choice([6, 10, 12, 18]); i, n_ = r_ / 1200, 12 * y; A = P * AP(i, n_); v = A * PA(i, n_ - k_); k = r.random() < .5; return Pm(r"A loan of ₱‹cm(P)› at ‹r_›% compounded monthly has ‹n_› equal payments of ₱‹f'{A:,.2f}'›. Find the balance just after payment ‹k_›.", v, [P - k_ * A, P * (1 - k_ / n_), A * PA(i, n_ - k_ + 1) * 1.05, A * (n_ - k_)], r"The balance is the present worth of the ‹n_-k_› payments that are left: \(‹gr(A)›\frac{1-(1+‹i›)^{-‹n_-k_›}}{‹i›}\). The answer is ‹ANS›.") if k else Pm(r"A loan of ₱‹cm(P)› at ‹r_›% compounded monthly has ‹n_› equal payments of ₱‹f'{A:,.2f}'›. How much of the first payment pays back the principal?", A - P * i, [P * i, A, P / n_, (A - P * i) / 2], r"Interest of the first month: \(‹gr(P)›(‹i›)=‹gr(P*i)›\). \(‹gr(A)›-‹gr(P*i)›\). The answer is ‹ANS›.")
