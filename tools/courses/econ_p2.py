from econ_core import *

c.module(4, "Depreciation and break-even", "Depreciation, break-even", "Open engineering-economy course notes", r"""
Compute depreciation by five methods
Find the book value at any time
Compute break-even points and margins of safety
Compare two processes with a break-even quantity
""", r"""
Straight line :: d=\frac{FC-SV}{L}
Book value :: BV_m=FC-D_m
Sum of the years' digits :: d_m=\frac{L-m+1}{\frac{L(L+1)}{2}}(FC-SV)
Declining balance :: d_m=FC\,(1-k)^{m-1}k,\qquad BV_m=FC(1-k)^m
Rate of the declining balance (Matheson) :: k=1-\left(\frac{SV}{FC}\right)^{1/L}
Double declining balance :: k=\frac2L
Sinking fund method :: d=(FC-SV)\,\frac{i}{(1+i)^L-1}
Service output :: d=\frac{FC-SV}{\text{total units}}\times\text{units in the year}
Break-even quantity :: Q_{BE}=\frac{FC}{p-v}
Break-even sales :: S_{BE}=\frac{FC}{1-\frac vp}
Quantity for a wanted profit :: Q=\frac{FC+\text{Profit}}{p-v}
Break-even between two processes :: Q=\frac{FC_2-FC_1}{v_1-v_2}
Margin of safety :: MS=\frac{Q-Q_{BE}}{Q}\times100
""", r"""
# 4.1 Depreciation
Machines lose value by **wear** (physical) and by **newer technology** (functional, obsolescence). **Depreciation** spreads the cost over the years of use. It is not a payment, but it lowers the income tax.
**Depletion** is the same idea for mines and forests; **amortization** for patents and loans.
@Straight line
where: FC = first cost ; SV = salvage value ; L = life in years
@Book value
where: D_m = all depreciation up to year m
The straight line is the simplest way: the same amount each year.

# 4.2 Faster methods
More depreciation in the first years, when the machine is new.
@Sum of the years' digits
where: m = number of the year
@Declining balance
where: k = fixed rate on the book value of each year
@Rate of the declining balance (Matheson)
@Double declining balance
With the double method, the salvage value is not used in the formula, but the book value must not go below it.
!depr | Book value by three methods for the same machine. | 500

# 4.3 Other methods
@Sinking fund method
This one gives less at the start and more later (with interest).
@Service output
ex: one machine, three methods
FC = ₱100,000, SV = ₱10,000, L = 5. Year 2:
$ SL&=\frac{90\,000}{5}=18\,000
$ SYD&=\frac{4}{15}(90\,000)=24\,000
$ DDB&=100\,000(0.6)(0.4)=24\,000
ans: ₱18,000, ₱24,000 and ₱24,000
| Method | First years | Use
| Straight line | equal | most used in accounts
| Sum of the years' digits | high | fast ageing machines
| Declining balance | highest | computers, vehicles
| Sinking fund | low | utilities (old)
| Service output | follows the use | presses, trucks

# 4.4 Break-even
At the **break-even point**, revenue equals total cost: no profit, no loss.
@Break-even quantity
where: FC = fixed cost ; p = selling price of one unit ; v = variable cost of one unit
**p − v** is the **contribution** of each unit.
@Break-even sales
@Quantity for a wanted profit
@Margin of safety
!be | Break-even chart. | 500

# 4.5 Two processes
@Break-even between two processes
Below this quantity, take the process with the **lower fixed cost**; above it, the one with the lower variable cost.
ex: by hand or by machine
Hand: ₱20,000 + ₱50 per unit. Machine: ₱200,000 + ₱20 per unit.
$ Q&=\frac{200\,000-20\,000}{50-20}=6000
ans: buy the machine if you make more than 6000 units

tip: Key ideas
- Depreciation base = first cost − salvage value.
- Double declining: rate 2/L on the book value.
- Contribution pays the fixed cost first.

trap:
- Subtracting the salvage value in the declining balance method.
- The year number in SYD counted the wrong way.
- Total cost in place of fixed cost in the break-even formula.
""", r"""
Which method gives the same depreciation each year? :: Straight line :: Sum of the years' digits :: Double declining balance :: Declining balance :: (FC − SV)/L.
Which method gives the most depreciation in the first year? :: Double declining balance :: Straight line :: Sinking fund :: Service output with no use :: Rate 2/L on the full cost.
What does the book value show? :: First cost minus depreciation so far :: The price on the market :: The scrap price :: The replacement cost :: From the accounts.
At the break-even point, the profit is :: zero :: the largest :: negative :: equal to the fixed cost :: Revenue = total cost.
What is p − v called? :: Contribution of one unit :: Fixed cost :: Margin of safety :: Depreciation :: It pays the fixed cost.
Loss of value because better machines appear is :: functional depreciation (obsolescence) :: physical depreciation :: depletion :: appreciation :: Technology.
The using up of a mine is called :: depletion :: amortization :: obsolescence :: inflation :: Natural resources.
If the fixed cost rises, the break-even quantity :: rises :: falls :: stays equal :: becomes zero :: Q = FC/(p − v).
If the price rises, the break-even quantity :: falls :: rises :: stays equal :: doubles :: Larger contribution.
In the sum-of-the-years'-digits method for 5 years, the sum is :: 15 :: 5 :: 10 :: 25 :: 1 + 2 + 3 + 4 + 5.
Which method follows how much the machine is used? :: Service output :: Straight line :: Sinking fund :: Sum of the years' digits :: Units or hours.
Below the break-even quantity of two processes, choose the one with :: the lower fixed cost :: the lower variable cost :: the higher fixed cost :: the higher price :: Small output.
Is depreciation a payment of cash in that year? :: No, but it lowers the income tax :: Yes, to the bank :: Yes, to the government :: Yes, to the supplier :: The cash was paid at the start.
In the double declining balance method, the salvage value :: is not in the formula, but limits the book value :: is subtracted first :: is added each year :: is always zero :: BV ≥ SV.
The part by which the sales can fall before a loss begins is the :: margin of safety :: marginal cost :: book value :: contribution :: In percent of sales.
""")
MA = [(100000, 10000, 5), (250000, 25000, 8), (60000, 5000, 5), (500000, 50000, 10), (80000, 8000, 6), (1200000, 200000, 8), (150000, 15000, 4), (320000, 40000, 7)]
@c.t(4)
def sl(r):
    F_, S, L = r.choice(MA); m = r.randint(1, L - 1); k = r.random() < .5; d_ = (F_ - S) / L; return Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find the yearly depreciation by the straight line.", d_, [F_ / L, S / L, d_ * 2, (F_ + S) / L], r"\(\frac{‹gr(F_)›-‹gr(S)›}{‹L›}\). The answer is ‹ANS›.") if k else Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find the book value after ‹m› ‹'year' if m==1 else 'years'› by the straight line.", F_ - m * d_, [m * d_, F_ - m * F_ / L, F_ - (m + 1) * d_, F_ - S - m * d_], r"\(d=\frac{‹gr(F_)›-‹gr(S)›}{‹L›}=‹gr(d_)›\). \(‹gr(F_)›-‹m›(‹gr(d_)›)\). The answer is ‹ANS›.")
@c.t(4)
def syd(r):
    F_, S, L = r.choice(MA); m = r.randint(1, L - 1); T = L * (L + 1) // 2; f = lambda m: (L - m + 1) / T * (F_ - S); D = sum(f(j) for j in range(1, m + 1)); k = r.random() < .6; dg = [L - j + 1 for j in range(1, m + 1)]; ds, dt = ' + '.join(map(str, dg)), sum(dg); return Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find the depreciation of year ‹m› by the sum of the years' digits.", f(m), [m / T * (F_ - S), (L - m + 1) / T * F_, (F_ - S) / L, f(m + 1)], r"The sum is \(\frac{‹L›(‹L+1›)}{2}=‹T›\). \(\frac{‹L-m+1›}{‹T›}(‹gr(F_-S)›)\). The answer is ‹ANS›.") if k else Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find its book value after ‹m› ‹'year' if m==1 else 'years'› by the sum of the years' digits.", F_ - D, [D, F_ - f(m) if m > 1 else F_ - f(2), F_ - m * (F_ - S) / L, F_ - S - D], r"The digits used are ‹ds› of ‹T›. \(‹gr(F_)›-\frac{‹dt›}{‹T›}(‹gr(F_-S)›)\). The answer is ‹ANS›.")
@c.t(4)
def ddb(r):
    F_, S, L = r.choice(MA); m = r.randint(1, max(1, L - 2)); k_ = 2 / L; B = F_ * (1 - k_) ** m
    if B < S: return ddb(r)
    k = r.random() < .5; d_ = F_ * (1 - k_) ** (m - 1) * k_; return Pm(r"A machine costs ₱‹cm(F_)› and has a life of ‹L› years. Find the depreciation of year ‹m› by the double declining balance.", d_, [(F_ - S) * (1 - k_) ** (m - 1) * k_, F_ / L, F_ * (1 - k_) ** m * k_, d_ / 2], r"\(k=\frac{2}{‹L›}=‹k_›\). \(‹gr(F_)›(1-‹k_›)^{‹m-1›}(‹k_›)\). The answer is ‹ANS›.") if k else Pm(r"A machine costs ₱‹cm(F_)› and has a life of ‹L› years. Find the book value after ‹m› ‹'year' if m==1 else 'years'› by the double declining balance.", B, [F_ - B, F_ * (1 - 1 / L) ** m, F_ - m * F_ / L * 1.02, F_ * (1 - k_) ** (m + 1)], r"\(k=\frac{2}{‹L›}=‹k_›\). \(‹gr(F_)›(1-‹k_›)^{‹m›}\). The answer is ‹ANS›.")
@c.t(4)
def mth(r):
    F_, S, L = r.choice(MA); k_ = 1 - (S / F_) ** (1 / L); m = r.randint(1, L - 1); k = r.random() < .5; return N(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find the fixed rate of the declining balance (Matheson).", k_ * 100, [100 / L, 200 / L, (1 - S / F_) / L * 100, (S / F_) ** (1 / L) * 100], r"\%", r"\(1-\left(\frac{‹gr(S)›}{‹gr(F_)›}\right)^{1/‹L›}=‹k_›\). In percent, this is ‹ANS›.") if k else Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find the book value after ‹m› ‹'year' if m==1 else 'years'› by the declining balance (Matheson).", F_ * (1 - k_) ** m, [F_ - m * (F_ - S) / L, F_ * (1 - 2 / L) ** m, F_ * (1 - k_) ** (m - 1), F_ - F_ * (1 - k_) ** m], r"\(k=1-\left(\frac{‹gr(S)›}{‹gr(F_)›}\right)^{1/‹L›}=‹k_›\). \(‹gr(F_)›(1-‹k_›)^{‹m›}\). The answer is ‹ANS›.")
@c.t(4)
def snf(r):
    F_, S, L = r.choice(MA); i = r.choice([5, 6, 8, 10]) / 100; return Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹L› years. Find the yearly depreciation by the sinking fund method at ‹round(i*100)›%.", (F_ - S) * AF(i, L), [(F_ - S) / L, F_ * AF(i, L), (F_ - S) * AP(i, L), (F_ - S) * AF(i, L) / 1.3], r"\((‹gr(F_-S)›)\frac{‹i›}{(‹1+i›)^{‹L›}-1}\). The answer is ‹ANS›.")
@c.t(4)
def svc(r):
    (F_, S, L), (T, u, w) = r.choice(MA), r.choice([(20000, 3500, "hours"), (50000, 8000, "hours"), (200000, 32000, "km"), (1000000, 150000, "parts"), (500000, 60000, "parts")]); return Pm(r"A machine costs ₱‹cm(F_)›, with a salvage value of ₱‹cm(S)› after ‹cm(T)› ‹w›. Find the depreciation of a year with ‹cm(u)› ‹w›.", (F_ - S) / T * u, [F_ / T * u, (F_ - S) / L, (F_ - S) / T * u * 1.5, S / T * u], r"\(\frac{‹gr(F_-S)›}{‹gr(T)›}(‹gr(u)›)\). The answer is ‹ANS›.")
@c.t(4)
def beq(r):
    F_, v = r.choice([60, 90, 120, 180, 240, 300, 450]) * 1000, r.choice([40, 60, 80, 100, 150]); d_ = r.choice([20, 30, 40, 50, 60, 75]); p = v + d_; k = r.choice([0, 1, 2]); X = r.choice([30, 60, 90, 120]) * 1000; return [I(r"A product sells for ₱‹p› and has a variable cost of ₱‹v›. The fixed costs are ₱‹cm(F_)› a month. Find the break-even quantity.", math.ceil(F_ / d_ - 1e-9), [math.ceil(F_ / p), math.ceil(F_ / v), math.ceil(F_ / (p + v))], "units", r"\(\frac{‹gr(F_)›}{‹p›-‹v›}\). The answer is ‹ANS›."), I(r"A product sells for ₱‹p› and has a variable cost of ₱‹v›. The fixed costs are ₱‹cm(F_)› a month. How many units give a profit of ₱‹cm(X)›?", math.ceil((F_ + X) / d_ - 1e-9), [math.ceil(F_ / d_), math.ceil(X / d_) + 7, math.ceil((F_ + X) / p)], "units", r"\(\frac{‹gr(F_)›+‹gr(X)›}{‹p›-‹v›}\). The answer is ‹ANS›."), Pm(r"A product sells for ₱‹p› and has a variable cost of ₱‹v›. The fixed costs are ₱‹cm(F_)› a month. Find the break-even sales in pesos.", F_ / (1 - v / p), [F_ / (v / p), F_ + v, F_ * p / v * .5, F_], r"\(\frac{‹gr(F_)›}{1-\frac{‹v›}{‹p›}}\). The answer is ‹ANS›.")][k]
@c.t(4)
def two(r):
    a, b, u, w = r.choice([20, 30, 50]) * 1000, r.choice([140, 200, 290, 350]) * 1000, r.choice([50, 60, 75, 90]), r.choice([15, 20, 25, 30]); q = (b - a) / (u - w); n_ = round(q * r.choice([.6, .8, 1.3, 1.6]) / 100) * 100; k = r.random() < .5; g = "A" if n_ < q else "B"; return I(r"Process A costs ₱‹cm(a)› plus ₱‹u› for each unit. Process B costs ₱‹cm(b)› plus ₱‹w› for each unit. At which quantity are they equal (nearest unit)?", round(q), [round((b + a) / (u - w)), round((b - a) / (u + w)), round(b / (u - w))], "units", r"\(\frac{‹gr(b)›-‹gr(a)›}{‹u›-‹w›}\). The answer is ‹ANS›.") if k else Mc(r"Process A costs ₱‹cm(a)› plus ₱‹u› for each unit. Process B costs ₱‹cm(b)› plus ₱‹w› for each unit. Which one is better for ‹cm(n_)› units?", [f"Process {g}, it saves {mny(abs(a + u * n_ - b - w * n_))}", f"Process {'B' if g == 'A' else 'A'}, it saves {mny(abs(a + u * n_ - b - w * n_))}", "Both cost the same", f"Process {g}, it saves {mny(abs(b - a))}"], r"A: ₱‹cm(a+u*n_)›. B: ₱‹cm(b+w*n_)›.")
@c.t(4)
def mos(r):
    F_, d_, p = r.choice([60, 90, 120, 180]) * 1000, r.choice([20, 30, 40, 60]), r.choice([90, 120, 150, 200]); q = F_ / d_; Q = round(q * r.choice([1.2, 1.25, 1.4, 1.5, 1.8, 2]) / 10) * 10; return N(r"A product sells for ₱‹p› with a contribution of ₱‹d_› for each unit. Fixed costs are ₱‹cm(F_)›, and ‹cm(Q)› units are sold. Find the margin of safety.", (Q - q) / Q * 100, [(Q - q) / q * 100, q / Q * 100, d_ / p * 100, (Q - q) / Q * 50], r"\%", r"\(Q_{BE}=\frac{‹gr(F_)›}{‹d_›}=‹gr(q)›\). \(\frac{‹Q›-‹gr(q)›}{‹Q›}\times100=\)‹ANS›.")
c.cases(4, "Which method of depreciation is this: {}?", {"Straight line": "₱18,000 in each year", "Double declining balance": "40% of the book value each year for a life of 5 years", "Sum of the years' digits": "5/15, 4/15, 3/15, 2/15 and 1/15 of the base", "Service output": "₱0.45 for each kilometre of a truck", "Sinking fund": "an equal deposit each year that earns interest"}, "It is the method: {k}.")

c.module(5, "Choosing among alternatives", "Alternatives", "Open engineering-economy course notes", r"""
Compare alternatives with equal and unequal lives
Use incremental rate of return and benefit-cost ratio
Decide on replacement, lease or buy
Choose a set of projects with a limited budget
""", r"""
Equivalent uniform annual cost :: EUAC=P\,(A/P)+OM-SV\,(A/F)
Present worth of costs :: PW=P+OM\,\frac{1-(1+i)^{-n}}{i}-SV(1+i)^{-n}
Common study period :: T=\text{LCM of the lives}
Incremental rate of return :: NPW(\Delta CF,\ \Delta IRR)=0
Benefit-cost ratio :: B/C=\frac{PW(\text{benefits})-PW(\text{disbenefits})}{PW(\text{costs})}
Incremental benefit-cost ratio :: \Delta B/\Delta C\ge1
Annual saving of the better choice :: \Delta=EUAC_1-EUAC_2
Challenger and defender :: \text{replace if }EUAC_{new}\lt EUAC_{old}
Economic life :: n^*:\ EUAC(n)\ \text{is smallest}
Capitalized cost for a permanent choice :: CC=\frac{EUAC}{i}
""", r"""
# 5.1 The base of comparison
**Mutually exclusive** alternatives: you can take only one. Compare them over the **same time** and with the same **MARR**.
- **Equal lives:** compare the present worths directly.
- **Unequal lives:** use the **annual worth**, or repeat each one up to the **LCM** of the lives, or fix a **study period** and estimate the value at its end.
@Present worth of costs
@Equivalent uniform annual cost
where: P = first cost ; OM = yearly cost ; SV = salvage value ; (A/P),\ (A/F) = capital recovery and sinking fund factors for i and n
@Common study period
If all alternatives give the same service, choose the **lowest cost**. If incomes differ, choose the **highest worth**.
!alts | Two pumps with different lives, repeated to the LCM. | 540
ex: two pumps at 10%
A: ₱60,000, 6 years, ₱12,000 a year. B: ₱90,000, 9 years, ₱8,000 a year.
$ EUAC_A&=60\,000(0.22961)+12\,000
$ &=25\,776.44
$ EUAC_B&=90\,000(0.17364)+8000
$ &=23\,627.65
ans: pump B, it saves ₱2,148.80 a year

# 5.2 Incremental analysis
Do **not** choose the alternative with the highest IRR by itself. A small project can have a high rate but a small profit. Ask if the **extra** money earns enough:
1. Put the alternatives in order of first cost.
2. Take the cheapest acceptable one as the base.
3. Compute the IRR of the difference to the next one.
4. If ΔIRR ≥ MARR, take the more expensive one as the new base. Go on.
@Incremental rate of return
NPW and AW give the same answer without this trick.

# 5.3 Benefit-cost ratio
Used for **public projects**: roads, flood control, schools.
@Benefit-cost ratio
@Incremental benefit-cost ratio
A **disbenefit** is a loss for the public, such as noise or lost land. Compare alternatives also step by step, as with the IRR.

# 5.4 Replacement
The old machine is the **defender**, the new one the **challenger**.
@Challenger and defender
- The value of the old machine is what it would bring **today** (market value). Its first price is a sunk cost.
- Its future cost and falling salvage value count.
@Economic life
A machine costs little capital for each year if you keep it long, but its upkeep grows. The sum is smallest at the economic life.
@Annual saving of the better choice

# 5.5 Lease, make or buy
**Lease or buy:** compare the present worth of the rents with the price minus the salvage value, plus upkeep. **Make or buy:** compare the variable cost (and new fixed cost) with the price of the supplier.
@Capitalized cost for a permanent choice

# 5.6 Independent projects
If projects do not exclude each other, take **all** with NPW ≥ 0. With a **limited budget**, choose the group with the highest total NPW that fits.
**After tax:** income tax = rate × (income − costs − depreciation). Tax lowers the return, but depreciation saves tax.

tip: Key ideas
- Same service: lowest EUAC.
- Different lives: annual worth.
- Rate of return: always incremental.
- Old machine: market value today.

trap:
- Comparing present worths over different lives.
- Choosing the highest IRR.
- Using the old purchase price in a replacement study.
- Forgetting the salvage value.
""", r"""
Alternatives of which only one can be chosen are :: mutually exclusive :: independent :: sunk :: complementary :: One excludes the others.
Which method compares alternatives with different lives most easily? :: Annual worth :: Present worth over one life each :: Simple payback :: Book value :: EUAC.
For lives of 4 and 6 years, the common study period is :: 12 years :: 10 years :: 24 years :: 6 years :: LCM.
Why is the highest IRR not always the best choice? :: The extra investment may still earn more than the MARR :: IRR is always wrong :: IRR has no unit :: Banks forbid it :: Use the incremental IRR.
In a replacement study, the old machine is the :: defender :: challenger :: sunk cost :: lessor :: The new one is the challenger.
What value does the old machine have in a replacement study? :: Its market value today :: Its first price :: Its book value :: Zero always :: The first price is sunk.
Which measure is used most for public projects? :: Benefit-cost ratio :: Payback :: ROI of shareholders :: Goodwill :: Roads, dams.
A public project is acceptable if its B/C ratio is :: 1 or more :: below 1 :: exactly 0 :: below the MARR :: Benefits at least equal costs.
The life at which the equivalent yearly cost is smallest is the :: economic life :: physical life :: warranty :: study period :: Capital and upkeep together.
A loss for the public, such as noise from a road, is a :: disbenefit :: benefit :: sunk cost :: salvage value :: Subtracted from the benefits.
Independent projects without a budget limit: accept :: all with NPW ≥ 0 :: only the best one :: none :: the cheapest one :: They don't exclude each other.
If two machines give the same service, choose the one with :: the lowest equivalent cost :: the highest first cost :: the longest warranty :: the lowest salvage value :: Cost comparison.
Depreciation helps a company because it :: lowers the income tax :: brings cash from the bank :: raises the sales :: ends the loan :: Tax shield.
In a make-or-buy decision, costs that stay the same in both cases :: do not matter :: are doubled :: decide everything :: are added to one side :: Only differences count.
In incremental analysis, the alternatives are first put in order of :: first cost :: name :: life :: color :: From low to high.
""")
PMP = [((60, 6, 12), (90, 9, 8)), ((50, 5, 14), (80, 10, 11)), ((120, 8, 20), (180, 12, 13)), ((30, 4, 9), (55, 8, 6)), ((200, 10, 35), (320, 15, 20)), ((75, 5, 10), (110, 10, 7)), ((40, 3, 8), (70, 6, 5))]
def eu(P, n, o, s, i): return P * AP(i, n) + o - s * AF(i, n)
@c.t(5)
def euq(r):
    a, b = r.choice(PMP); P, n_, o = r.choice([a, b]); i, s = r.choice([.08, .1, .12, .15]), r.choice([0, 0, .1, .2]) * P; P, o, s = P * 1e3, o * 1e3, s * 1e3; v = eu(P, n_, o, s, i); return Pm(r"A machine costs ₱‹cm(P)›, lasts ‹n_› years and needs ₱‹cm(o)› a year‹'' if s==0 else f'. Its salvage value is ₱{cm(s)}'›. Find its equivalent yearly cost at ‹round(i*100)›%.", v, [P / n_ + o, P * AP(i, n_), P * i + o, P * AP(i, n_) + o if s else v * 1.15], r"\(‹gr(P)›(‹AP(i,n_)›)+‹gr(o)›‹'' if s==0 else '-'+gr(s)+'('+sci(AF(i,n_))+')'›\). The answer is ‹ANS›.")
@c.t(5)
def altq(r):
    a, b = r.choice(PMP); i = r.choice([.06, .08, .1, .12, .15, .2]); A, B = eu(a[0] * 1e3, a[1], a[2] * 1e3, 0, i), eu(b[0] * 1e3, b[1], b[2] * 1e3, 0, i)
    if abs(A - B) < 150: return altq(r)
    g, h = ("A", "B") if A < B else ("B", "A"); d_ = abs(A - B); return Mc(r"Pump A costs ₱‹a[0]›,000, lasts ‹a[1]› years and needs ₱‹a[2]›,000 a year. Pump B costs ₱‹b[0]›,000, lasts ‹b[1]› years and needs ₱‹b[2]›,000 a year. Which one is better at ‹round(i*100)›%?", [f"Pump {g}, it saves {mny(d_)} a year", f"Pump {h}, it saves {mny(d_)} a year", f"Pump {g}, it saves {mny(d_ * a[1])} a year", "Both cost the same"], r"\(EUAC_A=‹a[0]*1000›(‹AP(i,a[1])›)+‹a[2]*1000›=‹gr(A)›\). \(EUAC_B=‹b[0]*1000›(‹AP(i,b[1])›)+‹b[2]*1000›=‹gr(B)›\).")
@c.t(5)
def lcm(r):
    a, b = r.choice([(3, 4), (4, 6), (5, 8), (6, 9), (8, 12), (6, 10), (4, 10), (5, 6), (3, 5), (9, 12)]); v = a * b // math.gcd(a, b); return I(r"Two machines have lives of ‹a› and ‹b› years. Which common study period is used with present worth?", v, [a * b if a * b != v else a + b, max(a, b), a + b + 1], "years", r"The least common multiple of ‹a› and ‹b› is ‹ANS›.")
@c.t(5)
def bcr(r):
    C_, B, D, o, n_, i = r.choice([20, 50, 80, 100]), r.choice([.12, .15, .18, .2]), r.choice([0, .01, .02]), r.choice([.01, .02]), r.choice([20, 25, 30]), r.choice([.08, .1, .12]); b, d_, m = C_ * B, C_ * D, C_ * o; v = (b - d_) * PA(i, n_) / (C_ + m * PA(i, n_)); return N(r"A road costs ₱‹C_› million and ₱\(‹m›\) million a year for upkeep. It gives benefits of ₱\(‹b›\) million a year‹'' if d_==0 else f' and disbenefits of ₱{sig(d_,3)} million a year'› for ‹n_› years. Find the benefit-cost ratio at ‹round(i*100)›%.", v, [b * n_ / (C_ + m * n_), b * PA(i, n_) / C_ * 1.05, 1 / v if abs(v - 1) > .05 else 1.4, v / 2], "", r"\((P/A)=‹PA(i,n_)›\). \(\frac{(‹sci(b)+('-'+sci(d_) if d_ else '')›)(‹PA(i,n_)›)}{‹C_›+‹m›(‹PA(i,n_)›)}=\)‹ANS›.")
@c.t(5)
def dir_(r):
    P1, P2, A1, A2, n_ = r.choice([(100, 150, 30, 41, 5), (200, 300, 60, 82, 5), (100, 180, 28, 45, 6), (50, 90, 14, 22, 8), (300, 400, 70, 90, 8), (120, 200, 35, 52, 6)]); m = r.choice([8, 10, 12, 15]); v = irr([-(P2 - P1)] + [A2 - A1] * n_) * 100
    if abs(v - m) < .8: return dir_(r)
    ok = v > m; return Mc(r"Machine X costs ₱‹P1›,000 and saves ₱‹A1›,000 a year. Machine Y costs ₱‹P2›,000 and saves ₱‹A2›,000 a year. Both last ‹n_› years, and X is acceptable. The MARR is ‹m›%. Which one do you take?", [f"{'Y' if ok else 'X'}, because the extra money earns {v:.1f}%", f"{'X' if ok else 'Y'}, because the extra money earns {v:.1f}%", f"X, because it costs less" if ok else "Y, because it saves more", "Neither, because both have costs"], r"The extra ₱‹P2-P1›,000 brings ₱‹A2-A1›,000 a year: (P/A) = ‹sci((P2-P1)/(A2-A1))›, so ΔIRR = ‹f'{v:.1f}'›%, compared with ‹m›%.")
@c.t(5)
def rpl(r):
    M, S, o, n_, P, s, q, m = r.choice([(40, 5, 30, 3, 150, 20, 8, 8), (60, 10, 25, 4, 200, 30, 6, 10), (20, 0, 28, 3, 90, 10, 9, 6), (80, 20, 40, 5, 250, 50, 12, 10), (30, 5, 18, 3, 140, 20, 5, 8)]); i = r.choice([.08, .1, .12, .15]); D, C_ = eu(M * 1e3, n_, o * 1e3, S * 1e3, i), eu(P * 1e3, m, q * 1e3, s * 1e3, i)
    if abs(D - C_) < 200: return rpl(r)
    g = C_ < D; return Mc(r"An old machine would bring ₱‹M›,000 today. It can work ‹n_› more years for ₱‹o›,000 a year, and then brings ₱‹S›,000. A new one costs ₱‹P›,000, needs ₱‹q›,000 a year and brings ₱‹s›,000 after ‹m› years. Should you replace the old one at ‹round(i*100)›%?", [f"{'Yes' if g else 'No'}, the {'new' if g else 'old'} one is cheaper by {mny(abs(D-C_))} a year", f"{'No' if g else 'Yes'}, the {'old' if g else 'new'} one is cheaper by {mny(abs(D-C_))} a year", "No, because the old one is already paid", "Yes, because new machines are always better"], r"Old: \(EUAC=‹gr(D)›\). New: \(EUAC=‹gr(C_)›\). The first price of the old machine does not count.")
@c.t(5)
def lse(r):
    P, S, n_, L_, i = r.choice([(300, 60, 5, 70), (500, 100, 5, 120), (120, 20, 4, 34), (900, 300, 6, 180), (240, 40, 3, 85)]) + (r.choice([.08, .1, .12]),); b = P * 1e3 - S * 1e3 * FP(i, -n_); l = L_ * 1e3 * PA(i, n_) * (1 + i); g = "Buy" if b < l else "Lease"; h = "Lease" if g == "Buy" else "Buy"; d_ = abs(b - l); return Mc(r"A machine can be bought for ₱‹P›,000 and brings ₱‹S›,000 after ‹n_› years. Or it can be leased for ₱‹L_›,000 at the start of each year. Which way is cheaper at ‹round(i*100)›%?", [f"{g}, by {mny(d_)} in present worth", f"{h}, by {mny(d_)} in present worth", f"{h}, by {mny(abs(P * 1e3 - L_ * 1e3 * n_))} in present worth", "Both cost the same"], r"Buy: \(‹gr(P*1e3)›-‹gr(S*1e3)›(‹1+i›)^{-‹n_›}=‹gr(b)›\). Lease: \(‹gr(L_*1e3)›(‹PA(i,n_)›)(‹1+i›)=‹gr(l)›\).")
@c.t(5)
def bdg(r):
    import itertools
    P = [(n_, c_, w) for n_, c_, w in zip("ABCD", r.sample([10, 15, 20, 25, 30, 40], 4), r.sample([2, 3, 4, 5, 6, 8, 9, 12], 4))]; B = r.choice([40, 45, 50, 55]); S = [(sum(x[2] for x in s), "+".join(x[0] for x in s), sum(x[1] for x in s)) for k in range(1, 5) for s in itertools.combinations(P, k) if sum(x[1] for x in s) <= B]; S.sort(reverse=True); assert len(S) >= 4 and S[0][0] > S[1][0]; a, b, d_, e = P; g = lambda s: s.replace("+", " and ") if s.count("+") == 1 else s.replace("+", ", "); return Mc(r"The budget is ₱‹B› million. Independent projects (cost, NPW in millions): A (‹a[1]›, ‹a[2]›), B (‹b[1]›, ‹b[2]›), C (‹d_[1]›, ‹d_[2]›), D (‹e[1]›, ‹e[2]›). Which group is best?", [g(x[1]) for x in S[:4]], r"‹g(S[0][1])› cost ₱‹S[0][2]› million and have the highest total NPW that fits: ₱‹S[0][0]› million.")
@c.t(5)
def tax(r):
    R, C_, D, t = r.choice([500, 800, 1200, 2000]), r.choice([.3, .4, .5]), r.choice([.1, .15, .2]), r.choice([20, 25]); c_, d_ = R * C_, R * D; x = (R - c_ - d_) * t / 100; k = r.random() < .5; return Pm(r"A project has an income of ₱‹R›,000, costs of ₱‹round(c_)›,000 and depreciation of ₱‹round(d_)›,000 in a year. The tax rate is ‹t›%. Find the cash flow after tax.", (R - c_ - x) * 1e3, [(R - c_ - d_ - x) * 1e3, (R - c_) * (1 - t / 100) * 1e3, (R - c_) * 1e3, x * 1e3], r"Tax: \(‹t/100›(‹R›-‹round(c_)›-‹round(d_)›)=‹x›\ \mathrm{thousand}\). \(‹R›-‹round(c_)›-‹x›\), in thousands. The answer is ‹ANS›.") if k else Pm(r"A machine gives a yearly depreciation of ₱‹round(d_)›,000. The tax rate is ‹t›%. How much tax does the depreciation save each year?", d_ * t * 10, [d_ * 1e3, d_ * (100 - t) * 10, d_ * t * 5, d_ * t * 20], r"\(‹gr(d_*1e3)›(‹t/100›)\). The answer is ‹ANS›.")
c.cases(5, "Which method fits: {}?", {"Annual worth": "two pumps last 5 and 7 years and give the same service", "Benefit-cost ratio": "a city compares a flood wall and a new road", "Replacement study (defender and challenger)": "should we keep the old press for three more years", "Incremental rate of return": "the managers want a rate, and the bigger machine costs ₱200,000 more", "Choice within a budget": "seven good projects, but money for only three"}, "Use: {k}.")

c.module(6, "Risk and uncertainty", "Risk & uncertainty", "Open engineering-economy course notes; open statistics notes", r"""
Tell certainty, risk and uncertainty apart
Compute expected value, standard deviation and value of information
Use sensitivity analysis and decision trees
Apply decision rules without probabilities
""", r"""
Expected value :: E(X)=\sum p_j x_j
Variance and standard deviation :: \sigma^2=\sum p_j(x_j-\mu)^2,\qquad\sigma=\sqrt{\sigma^2}
Coefficient of variation :: CV=\frac{\sigma}{\mu}
Chance with a normal curve :: z=\frac{x-\mu}{\sigma}
Expected value of perfect information :: EVPI=EV_{perfect}-EV_{best}
Beta estimate :: \mu=\frac{O+4M+P}{6},\qquad\sigma=\frac{P-O}{6}
Hurwicz rule :: H=\alpha\,\max+(1-\alpha)\min
Laplace rule :: L=\frac{\sum x_j}{n}
Regret :: R_{ij}=\max_i x_{ij}-x_{ij}
Sensitivity :: \%\,\Delta NPW\ \text{for each}\ \%\,\Delta\ \text{of an input}
Risk-adjusted rate :: i=i_{free}+\text{risk premium}
""", r"""
Real cash flows are estimates. Prices, sales and lives can be different from the plan.
| State | What we know
| **Certainty** | the result is sure
| **Risk** | possible results **and** their probabilities
| **Uncertainty** | possible results, but **no** probabilities

# 6.1 Sensitivity analysis
Change **one** input at a time (price, sales, life, rate) and look at the NPW. The input with the **steepest** line is the most critical.
@Sensitivity
!spider | Sensitivity ("spider") chart. | 480
**Break-even value:** how far may an input change before the NPW is zero? **Scenario analysis** changes several inputs together: worst, normal and best case.

# 6.2 Decisions under risk
@Expected value
where: p_j = probability of result j ; x_j = its value. All probabilities add up to 1.
@Variance and standard deviation
@Coefficient of variation
A larger σ means more risk. With the same expected value, a careful person takes the smaller σ. CV compares projects of different sizes.
@Beta estimate
where: O = best case ; M = most likely ; P = worst case
@Chance with a normal curve
ex: a new product
NPW in thousand pesos: 500 (p = 0.3), 200 (0.5), −300 (0.2).
$ \mu&=0.3(500)+0.5(200)+0.2(-300)=190
$ \sigma&=\sqrt{0.3(310)^2+0.5(10)^2+0.2(-490)^2}=277.3
ans: expected ₱190,000, but with a large risk

# 6.3 Decision trees
A **square** is a decision; a **circle** is a chance event. Work **from right to left**: take the expected value at circles and the best branch at squares.
!tree | A decision tree. | 540
**Risk premium** and **insurance:** people pay to lower risk. A firm insures large, rare losses and carries small ones itself.
@Risk-adjusted rate
@Expected value of perfect information
where: EV_{perfect} = expected value if you could know the result before you choose. EVPI is the most that a study is worth.

# 6.4 Decisions under uncertainty
| Rule | Idea
| **Maximax** | optimist: best of the best results
| **Maximin** | pessimist: best of the worst results
| **Hurwicz** | between the two, with α
| **Laplace** | all states are equally likely
| **Minimax regret (Savage)** | make the largest regret as small as possible
@Hurwicz rule
where: \alpha = level of optimism, 0 to 1
@Laplace rule
@Regret
For **costs**, turn the rules around: small numbers are good.

# 6.5 Simulation and ways to lower risk
**Monte Carlo simulation** draws random values for all inputs thousands of times and gives the whole distribution of the NPW.
Ways to handle risk: **avoid, reduce, transfer** (insurance, contracts), **accept**. Also: pilot projects, options to stop, several suppliers, price clauses, a contingency of 5 to 15%.

tip: Key ideas
- Risk has probabilities; uncertainty has none.
- Expected value is a long-run mean, not a promise.
- Trees: solve from right to left.
- EVPI: upper limit for the price of information.

trap:
- Probabilities that don't add up to 1.
- Variance used as standard deviation.
- Maximin with cost tables.
- One-by-one sensitivity taken as the full risk.
""", r"""
If the probabilities of the results are known, the decision is under :: risk :: certainty :: uncertainty :: monopoly :: Risk = known probabilities.
Which analysis changes one input at a time? :: Sensitivity analysis :: Monte Carlo simulation :: Decision tree :: Depreciation :: The others stay fixed.
In a decision tree, a square is a :: decision :: chance event :: result :: cost :: A circle is a chance event.
In which direction is a decision tree solved? :: From right to left :: From left to right :: From top to bottom :: In any order :: Roll back.
Which rule is for an optimist? :: Maximax :: Maximin :: Minimax regret :: Laplace :: Best of the best.
Which rule is for a pessimist? :: Maximin :: Maximax :: Laplace :: Expected value :: Best of the worst.
Which rule gives all states the same probability? :: Laplace :: Hurwicz :: Savage :: Maximin :: Equal likelihood.
What does the EVPI tell? :: The most you should pay for perfect information :: The expected cost of a strike :: The tax :: The payback time :: Upper limit.
Which method uses thousands of random trials? :: Monte Carlo simulation :: Laplace rule :: Break-even :: Straight line :: By computer.
Two projects have the same expected value. A careful person takes the one with :: the smaller standard deviation :: the larger standard deviation :: the longer name :: the larger first cost :: Less risk.
Insurance is a way to :: transfer risk :: accept risk :: raise risk :: hide risk :: Someone else pays the loss.
The rule that keeps the largest regret small is by :: Savage :: Hurwicz :: Laplace :: Bayes :: Minimax regret.
In the Hurwicz rule, α = 1 means :: full optimism :: full pessimism :: equal chances :: no decision :: Same as maximax.
The sum of all probabilities of the possible results must be :: 1 :: 0 :: 100 pesos :: the expected value :: Always.
A sensitivity line that is very steep shows an input that is :: critical :: not important :: constant :: sunk :: Small changes matter.
""")
def pr(r): return r.choice([(.3, .5, .2), (.2, .6, .2), (.25, .5, .25), (.4, .4, .2), (.1, .6, .3), (.3, .4, .3)])
@c.t(6)
def evq(r):
    p, x = pr(r), (r.choice([300, 400, 500, 800]), r.choice([100, 150, 200]), -r.choice([50, 100, 200, 300])); m = sum(a * b for a, b in zip(p, x)); s = math.sqrt(sum(a * (b - m) ** 2 for a, b in zip(p, x))); k = r.random() < .5; e = lambda f: "+".join(f(a, b) for a, b in zip(p, x)); return Pm(r"A project has a present worth of ₱‹x[0]›,000 with probability ‹p[0]›, ₱‹x[1]›,000 with ‹p[1]› and −₱‹-x[2]›,000 with ‹p[2]›. Find its expected value.", m * 1e3, [sum(x) / 3 * 1e3, (p[0] * x[0] + p[1] * x[1]) * 1e3, x[1] * 1e3, (p[0] * x[0] + p[1] * x[1] - p[2] * x[2]) * 1e3], r"\(‹p[0]›(‹x[0]›)+‹p[1]›(‹x[1]›)+‹p[2]›(‹x[2]›)=‹m›\ \mathrm{thousand}\). The answer is ‹ANS›.") if k else Pm(r"A project has a present worth of ₱‹x[0]›,000 with probability ‹p[0]›, ₱‹x[1]›,000 with ‹p[1]› and −₱‹-x[2]›,000 with ‹p[2]›. Its expected value is ₱‹cm(round(m*1e3))›. Find the standard deviation.", s * 1e3, [s * s * 10, m * 1e3, s * 1e3 * 1.4, s * 5e2], r"\(\sigma=\sqrt{‹p[0]›(‹x[0]-m›)^2+‹p[1]›(‹x[1]-m›)^2+‹p[2]›(‹x[2]-m›)^2}=‹s›\ \mathrm{thousand}\). The answer is ‹ANS›.")
@c.t(6)
def cvq(r):
    m, s, a, b = r.choice([100, 200, 300, 500]), r.choice([.2, .3, .4, .5, .6]), r.choice([80, 150, 400]), r.choice([.15, .25, .35, .45]); s1, s2 = m * s, a * b; g = "A" if s < b else "B"; return Mc(r"Project A has a mean of ₱‹m›,000 and σ = ₱‹round(s1)›,000. Project B has a mean of ₱‹a›,000 and σ = ₱‹round(s2,1)›,000. Which one has the smaller risk for each peso of return?", [f"{g}, its coefficient of variation is {sig(min(s, b), 3)}", f"{'B' if g == 'A' else 'A'}, its coefficient of variation is {sig(max(s, b), 3)}", f"{g}, its coefficient of variation is {sig(max(s, b), 3)}", "Both have the same risk"], r"\(CV_A=\frac{‹round(s1)›}{‹m›}=‹s›\) and \(CV_B=\frac{‹round(s2,1)›}{‹a›}=‹b›\).")
@c.t(6)
def bta(r):
    O, M, P = r.choice([(4, 6, 14), (10, 12, 20), (100, 150, 260), (20, 30, 52), (8, 10, 18), (40, 55, 100), (200, 260, 440)]); u = r.choice(["days", "thousand pesos"]); m, s = (O + 4 * M + P) / 6, (P - O) / 6; k = r.random() < .6; return N(r"The best case is ‹O›, the most likely ‹M› and the worst case ‹P› ‹u›. Find the ‹'expected value' if k else 'standard deviation'› with the beta estimate.", m if k else s, [(O + M + P) / 3, M, (O + P) / 2, m * 1.2] if k else [(P - O) / 3, (P - O) / 4, (P - M) / 6, P - O], u.replace(" ", "\\ "), r"\(\frac{‹O›+4(‹M›)+‹P›}{6}=\)‹ANS›." if k else r"\(\frac{‹P›-‹O›}{6}=\)‹ANS›.")
def tab(r, s=1):
    while 1:
        T = [[r.choice(range(-40, 130, 10)) for _ in range(3)] for _ in range(3)]
        if all(max(row) > 0 for row in T) and len({tuple(x) for x in T}) == 3 and all(not all(a >= b for a, b in zip(x, y)) for x in T for y in T if x is not y): return T
def tq(T): return "Present worth in thousand pesos for low, medium and high demand. " + "; ".join(f"{n_}: {', '.join(str(x).replace('-', '−') for x in row)}" for n_, row in zip("ABC", T)) + ". "
@c.t(6)
def rul(r):
    T = tab(r); w = r.choice(["maximax", "maximin", "Laplace", "minimax regret", "Hurwicz"]); al = r.choice([.4, .6, .7]); M = [max(T[i][j] for i in range(3)) for j in range(3)]; f = {"maximax": lambda x: max(x), "maximin": lambda x: min(x), "Laplace": lambda x: sum(x) / 3, "minimax regret": lambda x: -max(M[j] - x[j] for j in range(3)), "Hurwicz": lambda x: al * max(x) + (1 - al) * min(x)}[w]; V = [f(x) for x in T]; b = max(V)
    if sum(abs(v - b) < 1e-9 for v in V) > 1: return rul(r)
    g = "ABC"[V.index(b)]; q = tq(T); h = w + (f" rule with α = {al}" if w == "Hurwicz" else " rule"); d_ = "; ".join(f"{n_}: {sig(abs(v), 4) if abs(v) > .001 else 0}".replace(": ", ": −" if v < -.001 and w != "minimax regret" else ": ") for n_, v in zip("ABC", V)); return Mc(r"‹q›Which alternative does the ‹h› choose?", [g, *[x for x in "ABC" if x != g], "None of them"], r"The values of the rule are: ‹d_›. ‹'The smallest one is best.' if w=='minimax regret' else 'The largest one is best.'›")
@c.t(6)
def evp(r):
    T = tab(r)[:2]; p = pr(r); E = [sum(a * b for a, b in zip(p, x)) for x in T]; M = [max(T[0][j], T[1][j]) for j in range(3)]; per = sum(a * b for a, b in zip(p, M)); v = per - max(E)
    if v < 1 or max(E) < 1: return evp(r)
    q = tq(T); return Pm(r"‹q›The probabilities are ‹p[0]›, ‹p[1]› and ‹p[2]›. Find the expected value of perfect information.", v * 1e3, [per * 1e3, max(E) * 1e3, abs(E[0] - E[1]) * 1e3 if abs(E[0] - E[1]) > .5 else v * 2e3, v * 2e3], r"Best alone: ‹sig(max(E),4)› thousand. With perfect information: \(‹p[0]›(‹M[0]›)+‹p[1]›(‹M[1]›)+‹p[2]›(‹M[2]›)=‹per›\ \mathrm{thousand}\). The difference is ‹ANS›.")
@c.t(6)
def tre(r):
    c_, a, b, p, s = r.choice([(100, 300, 60, .6, 50), (200, 500, 100, .5, 70), (80, 200, 30, .7, 40), (150, 400, 80, .4, 60), (300, 700, 200, .6, 120), (120, 260, 90, .5, 45)]); e = p * a + (1 - p) * b - c_; g = e > s; v = max(e, s); return Mc(r"A new machine costs ₱‹c_›,000. With probability ‹p› it brings ₱‹a›,000, otherwise ₱‹b›,000. Without it, the profit is ₱‹s›,000. What does the decision tree say?", [f"{'Buy' if g else 'Do not buy'}, the expected value is {mny(v*1e3)}", f"{'Do not buy' if g else 'Buy'}, the expected value is {mny((s if g else e)*1e3)}", f"Buy, the expected value is {mny((p*a+(1-p)*b)*1e3)}", f"Buy, the expected value is {mny((a-c_)*1e3)}"], r"Buy: \(‹p›(‹a›)+‹round(1-p,2)›(‹b›)-‹c_›=‹e›\ \mathrm{thousand}\). Don't buy: ‹s› thousand.")
@c.t(6)
def sns(r):
    P, A, n_, i = r.choice([(100, 28, 6), (200, 45, 8), (300, 70, 6), (500, 100, 8), (150, 40, 5)]) + (r.choice([.08, .1, .12]),); f = PA(i, n_); v = P / f; k = r.random() < .5; d_ = (A - v) / A * 100
    if d_ < 2: return sns(r)
    return N(r"A machine costs ₱‹P›,000 and saves ₱‹A›,000 a year for ‹n_› years. By how many percent may the saving fall before the present worth at ‹round(i*100)›% is zero?", d_, [(A - v) / v * 100, v / A * 100, d_ / 2, d_ * 1.6], r"\%", r"The lowest saving is \(\frac{‹P›}{‹f›}=‹v›\ \mathrm{thousand}\). \(\frac{‹A›-‹v›}{‹A›}\times100=\)‹ANS›.")
@c.t(6)
def insq(r):
    L_, p, k_ = r.choice([500, 1000, 2000, 5000]), r.choice([.5, 1, 2, 3]), r.choice([1.2, 1.5, 1.8, 2]); e = L_ * p / 100; m = e * k_; return Pm(r"A fire would cost ₱‹cm(L_*1000)› and has a chance of ‹p›% a year. The insurance costs ₱‹cm(round(m*1000))› a year. By how much is the insurance above the expected loss?", (m - e) * 1e3, [e * 1e3, m * 1e3, (m + e) * 1e3, (L_ - m) * 10], r"Expected loss: \(‹gr(L_*1000)›(‹p/100›)=‹gr(e*1000)›\). \(‹gr(m*1000)›-‹gr(e*1000)›\). The answer is ‹ANS›. This is the price for less risk.")
@c.t(6)
def zq(r):
    m, s, x = r.choice([(100, 50, 0), (200, 100, 0), (300, 200, 0), (150, 100, 0), (120, 80, 0), (80, 40, 0), (500, 250, 0)]); from statistics import NormalDist as ND; v = ND().cdf(-m / s) * 100; return N(r"The present worth of a project is normal with a mean of ₱‹m›,000 and σ = ₱‹s›,000. Find the chance of a loss.", v, [100 - v, v / 2, 50 - v if abs(50 - 2 * v) > 3 else v * 1.6, v * 2], r"\%", r"\(z=\frac{0-‹m›}{‹s›}=‹-m/s›\). The table of the normal curve gives ‹ANS›.")
c.cases(6, "How is the risk handled: {}?", {"Transfer": "the firm buys fire insurance|the contract makes the supplier pay for delays", "Avoid": "the firm leaves a market with war", "Reduce": "the firm tests a small pilot plant first|two suppliers are used in place of one", "Accept": "the firm pays small breakages from its own pocket"}, "The way is: {k}.")
