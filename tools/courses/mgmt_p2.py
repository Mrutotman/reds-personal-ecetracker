from mgmt_core import *
def Phi(z): return .5 * (1 + math.erf(z / math.sqrt(2)))

c.module(5, "Leading", "Leading", "Open management course notes", r"""
Match leadership styles and power with real cases
Compare the theories of motivation
Improve communication in a team
Compute channels and motivation scores
""", r"""
Expectancy theory (Vroom) :: M=E\times I\times V
Communication channels :: C=\frac{n(n-1)}{2}
Equity (Adams) :: \frac{\text{my outcome}}{\text{my input}}=\frac{\text{outcome of others}}{\text{input of others}}
Added channels :: \Delta C=\frac{n_2(n_2-1)}{2}-\frac{n_1(n_1-1)}{2}
""", r"""
# 5.1 Leading
**Leading** (directing) is moving people to reach the goals. A **manager** has a position. A **leader** has followers. The best managers are both.
| Source of power (French and Raven) | People follow because
| Legitimate | of the position
| Reward | the leader can give good things
| Coercive | the leader can punish
| Expert | the leader knows more
| Referent | they like and respect the leader
The first three come with the **position**, the last two with the **person**.

# 5.2 Leadership styles
| Style | Who decides | Fits
| Autocratic | the leader alone | crisis, new workers
| Democratic (participative) | the leader with the group | skilled team, time to talk
| Laissez-faire (free rein) | the group | experts who need little help
- **Managerial grid (Blake and Mouton):** concern for production (first number) and for people (second number), each from 1 to 9.
!grid | Managerial grid. | 420
- **Situational leadership (Hersey and Blanchard):** as the followers grow, go from **telling** to **selling**, **participating** and **delegating**.
- **Fiedler:** match the leader with the situation.
- **Transactional** leaders exchange reward for work. **Transformational** leaders inspire people to change.
- **Servant** leaders put the needs of the team first.

# 5.3 Motivation: what people need
!maslow | Hierarchy of needs (Maslow). | 460
| Theory | Idea
| **Maslow** | five needs; a lower need comes first
| **Herzberg** | **hygiene** factors (pay, rules, conditions) stop dissatisfaction; **motivators** (achievement, recognition, growth) give satisfaction
| **McClelland** | need for achievement, power, affiliation
| **Alderfer (ERG)** | existence, relatedness, growth

# 5.4 Motivation: how it works
@Expectancy theory (Vroom)
where: E = expectancy, belief that effort leads to performance (0 to 1) ; I = instrumentality, belief that performance leads to a reward (0 to 1) ; V = valence, value of the reward (−1 to 1)
If **one** of them is zero, the motivation is zero.
@Equity (Adams)
People compare. If the ratio is unfair, they work less, ask for more, or leave.
- **Goal setting (Locke):** clear, hard but possible goals with feedback work best.
- **Reinforcement (Skinner):** people repeat what is rewarded.
ex: a bonus that fails
A worker believes: effort → result 0.9, result → bonus 0.2, value of the bonus 0.8.
$ M&=0.9(0.2)(0.8)=0.144
ans: low, because the worker does not trust that the bonus will come

# 5.5 Communication
!comm | Communication process. | 540
**Noise** is anything that disturbs the message. **Feedback** shows if it was understood.
| Direction | Example
| Downward | orders, policies
| Upward | reports, suggestions
| Horizontal | between departments
| Diagonal | another department and level
| Grapevine | rumors, informal and fast
@Communication channels
where: n = number of people
@Added channels
More people means many more channels, so large teams need structure.

# 5.6 Teams and conflict
Teams grow in stages (Tuckman): **forming, storming, norming, performing**, and later **adjourning**.
| Way to handle conflict (Thomas and Kilmann) | Result
| Avoiding | nobody wins
| Accommodating | I give in
| Competing | I win
| Compromising | each gets a part
| Collaborating | both win
**Groupthink:** a group wants to agree so much that no one speaks about the risk.

tip: Key ideas
- Pay is a hygiene factor for Herzberg.
- Expectancy is a product: one zero kills it.
- The style must fit the situation.

trap:
- Self-actualization placed at the bottom.
- 9,1 read as "people first". The first number is production.
- Compromise mixed up with collaboration.
""", r"""
Power that comes from the position is :: legitimate :: expert :: referent :: personal :: The rank.
People follow a doctor's advice because of power that is :: expert :: coercive :: reward :: legitimate :: Knowledge.
Power from respect and liking is :: referent :: coercive :: legitimate :: reward :: Personal.
A leader who decides alone is :: autocratic :: democratic :: laissez-faire :: participative :: Fits a crisis.
A leader who lets experts decide everything is :: laissez-faire :: autocratic :: coercive :: transactional :: Free rein.
Which need is at the bottom of Maslow's hierarchy? :: Physiological :: Safety :: Esteem :: Self-actualization :: Food, water, sleep.
Which need is at the top of Maslow's hierarchy? :: Self-actualization :: Esteem :: Social :: Safety :: Use your full ability.
A stable job and insurance answer which need of Maslow? :: Safety :: Esteem :: Social :: Physiological :: Second level.
For Herzberg, pay is a :: hygiene factor :: motivator :: goal :: style :: It stops dissatisfaction.
For Herzberg, which one is a motivator? :: Recognition :: Company rules :: Air conditioning :: Pay :: Part of the work itself.
Which needs belong to McClelland? :: Achievement, power, affiliation :: Food, water, sleep :: Existence, relatedness, growth :: Pay, rules, light :: Three learned needs.
ERG means :: existence, relatedness, growth :: effort, reward, goal :: energy, rest, gain :: equity, respect, group :: Alderfer.
In Vroom's theory, if the worker does not want the reward, motivation is :: zero or negative :: very high :: always 1 :: not changed :: Valence.
Who said that people compare their input and outcome with others? :: Adams :: Maslow :: Skinner :: Fiedler :: Equity theory.
Which goals motivate best (Locke)? :: Clear and hard but possible :: Vague and easy :: Impossible :: Secret :: With feedback.
Rewarding good behavior so that it is repeated is :: positive reinforcement :: punishment :: equity :: delegation :: Skinner.
In the managerial grid, the style 9,9 is :: team management :: country club :: impoverished :: authority-compliance :: High for both.
In the managerial grid, the style 1,9 is :: country club :: team management :: impoverished :: authority-compliance :: People first.
In situational leadership, new workers who do not know the task need :: telling :: delegating :: participating :: no leader :: High direction.
A leader who inspires people to a new vision is :: transformational :: transactional :: autocratic :: laissez-faire :: Change.
Anything that disturbs a message is :: noise :: feedback :: a channel :: encoding :: Also a wrong word.
What tells the sender that the message was understood? :: Feedback :: Noise :: Encoding :: The channel :: From the receiver.
Informal news that travels fast in the office is the :: grapevine :: downward channel :: policy :: minutes :: Rumors.
What is the order of the stages of a team? :: Forming, storming, norming, performing :: Norming, forming, performing, storming :: Storming, forming, performing, norming :: Performing, norming, storming, forming :: Tuckman.
A team that hides its doubts to stay in agreement shows :: groupthink :: storming :: brainstorming :: delegation :: Dangerous.
In which way of handling conflict do both sides win? :: Collaborating :: Avoiding :: Accommodating :: Compromising :: Compromise gives only a part.
In brainstorming, the first rule is :: no criticism of ideas :: only one idea :: the boss speaks first :: vote at once :: Many ideas first.
""")
@c.t(5)
def chan(r):
    n_, m = r.randint(4, 15), r.randint(1, 5); f = lambda x: x * (x - 1) // 2; k = r.random() < .5; return I(r"A project team has ‹n_› people. How many communication channels are there between them?", f(n_), [n_, n_ * (n_ - 1), n_ * (n_ + 1) // 2, n_ ** 2], "channels", r"\(\frac{‹n_›(‹n_-1›)}{2}\). The answer is ‹ANS›.") if k else I(r"A team grows from ‹n_› to ‹n_+m› people. How many communication channels are added?", f(n_ + m) - f(n_), [f(n_ + m), m, f(m) or 2, m * n_], "channels", r"\(\frac{‹n_+m›(‹n_+m-1›)}{2}-\frac{‹n_›(‹n_-1›)}{2}=‹f(n_+m)›-‹f(n_)›\). The answer is ‹ANS›.")
@c.t(5)
def vrm(r):
    e, i, v = r.choice([.5, .6, .7, .8, .9]), r.choice([.2, .4, .5, .7, .9]), r.choice([.3, .5, .6, .8, 1]); k = r.random() < .5; e2, i2, v2 = r.choice([.4, .6, .8, 1]), r.choice([.3, .6, .8, 1]), r.choice([.2, .4, .6, .9]); a, b = e * i * v, e2 * i2 * v2; k = k or abs(a - b) < .03; g = a > b; return N(r"A worker has an expectancy of ‹e›, an instrumentality of ‹i› and a valence of ‹v›. Find the motivation by Vroom's theory.", a, [(e + i + v) / 3, e + i + v, e * i, max(e, i, v)], "", r"\(‹e›(‹i›)(‹v›)\). The answer is ‹ANS›.") if k else Mc(r"Worker A has E = ‹e›, I = ‹i›, V = ‹v›. Worker B has E = ‹e2›, I = ‹i2›, V = ‹v2›. Who is more motivated by Vroom's theory?", ["‹'A' if g else 'B'›, with a score of ‹f'{max(a,b):.3g}'›", "‹'B' if g else 'A'›, with a score of ‹f'{min(a,b):.3g}'›", "‹'B' if g else 'A'›, with a score of ‹f'{max(a,b):.3g}'›", "Both, because the sums are compared"], r"\[\begin{gathered}M_A=‹e›(‹i›)(‹v›)=‹a›\\[3pt] M_B=‹e2›(‹i2›)(‹v2›)=‹b›\end{gathered}\]")
@c.t(5)
def eqt(r):
    p, h, q = r.choice([400, 480, 600, 750, 900]), r.choice([6, 8, 10]), r.choice([4, 5, 7, 9, 12]); assert p * q % h == 0; return Pm(r"Ana gets ₱‹p› for ‹h› hours of work. Ben does the same work for ‹q› hours. By Adams' equity theory, how much should Ben get so that both feel fair?", p * q / h, [p, p * h / q, p + (q - h) * 50, p * q / h * 1.3], r"\(\frac{‹p›}{‹h›}=\frac{x}{‹q›}\), so \(x=\frac{‹p›(‹q›)}{‹h›}\). The answer is ‹ANS›.")
c.cases(5, "Which source of power is this: {}?", {"Legitimate": "staff obey because she is the plant manager", "Reward": "a boss promises a bonus for good work", "Coercive": "a supervisor threatens to cut the hours of late workers", "Expert": "the team follows the engineer who knows the radio system best", "Referent": "people follow him because they admire and trust him"}, "It is {k} power.")
c.cases(5, "Which need of Maslow is this: {}?", {"Physiological": "a lunch break and enough pay for food|clean water in the plant", "Safety": "a permanent contract and health insurance|helmets and a safe building", "Social": "a friendly team and a company outing|to belong to a group", "Esteem": "an award for the best engineer|a higher title and respect", "Self-actualization": "a chance to create a product of your own|to become the best that you can be"}, "The need is: {k}.")
c.cases(5, "Which leadership style is this: {}?", {"Autocratic": "during a fire the leader gives orders and nobody discusses|the boss decides everything alone", "Democratic": "the head asks the team before he decides|the group discusses, and then the leader chooses", "Laissez-faire": "the head lets a team of senior scientists choose their own way", "Transformational": "a leader inspires the staff to change the whole industry", "Transactional": "a leader gives a bonus for each finished target and a penalty for each miss"}, "The style is {k}.")
c.cases(5, "Which way of handling conflict is this: {}?", {"Avoiding": "the manager acts as if there is no problem", "Accommodating": "one side gives in to keep the peace", "Competing": "one side uses its power to win everything", "Compromising": "each side gives up a part to reach a deal", "Collaborating": "both sides look for a solution that gives each all that it needs"}, "The way is: {k}.")
c.cases(5, "Which style of the managerial grid is this (production, people): {}?", {"Impoverished": "1,1", "Country club": "1,9", "Authority-compliance": "9,1", "Middle of the road": "5,5", "Team management": "9,9"}, "It is: {k}.")
c.cases(5, "Is this a hygiene factor or a motivator for Herzberg, or a term from another theory: {}?", {"Hygiene factor": "the salary|the temperature of the office|company rules|the parking place", "Motivator": "recognition for a good design|more responsibility|a sense of achievement|a chance to grow", "Need for affiliation (McClelland)": "the wish to have friends at work", "Valence (Vroom)": "how much a worker values the reward"}, "It is: {k}.")

c.module(6, "Controlling", "Controlling", "Open management course notes; quality and project control", r"""
Follow the control cycle
Choose control before, during or after the work
Read control charts and capability
Measure a project with earned value
""", r"""
Control limits of the mean :: \bar{\bar x}\pm A_2\bar R
Control limits of the defect rate :: \bar p\pm3\sqrt{\frac{\bar p(1-\bar p)}{n}}
Process capability :: C_p=\frac{USL-LSL}{6\sigma}
Capability with a shifted mean :: C_{pk}=\min\left(\frac{USL-\mu}{3\sigma},\ \frac{\mu-LSL}{3\sigma}\right)
Defects per million :: DPMO=\frac{D}{N\,O}\times10^6
Cost variance :: CV=EV-AC
Schedule variance :: SV=EV-PV
Cost performance index :: CPI=\frac{EV}{AC}
Schedule performance index :: SPI=\frac{EV}{PV}
Estimate at completion :: EAC=\frac{BAC}{CPI}
Budget variance :: \Delta=\text{actual}-\text{budget}
""", r"""
# 6.1 The control cycle
**Controlling** makes sure that the results follow the plan.
!control | The control cycle. | 480
1. Set a **standard** (from the plan).
2. **Measure** the real result.
3. **Compare** them.
4. **Correct** if the gap is too large, or change the standard.
**Control by exception:** look only at large gaps. This saves the time of the manager.

# 6.2 Types of control
| Type | When | Example
| Feedforward (preventive) | before | test the parts on arrival
| Concurrent | during | a supervisor watches the line
| Feedback | after | inspect the finished product, study the report
Good control is accurate, on time, cheap enough, and easy to understand. Too much control costs more than it saves.
**Means of control:** budgets, audits, financial statements, schedules, quality charts, performance reports.
@Budget variance
A cost above the budget is **unfavorable**. An income above the budget is **favorable**.

# 6.3 Quality control
**Quality** means that the product fits the need and the specification.
| Cost of quality | Examples
| Prevention | training, design review
| Appraisal | testing, inspection
| Internal failure | scrap, rework
| External failure | warranty, returns, lost name
One peso for prevention saves many pesos of failure.
**Tools:** check sheet, **Pareto chart** (few causes make most defects, the 80–20 rule), **cause-and-effect** diagram (fishbone, Ishikawa), histogram, scatter diagram, flowchart, **control chart**.
!chart | Control chart: a point outside the limits means a special cause. | 520
- **Common causes:** normal small changes.
- **Special causes:** something happened, such as a worn tool. Find and remove it.
@Control limits of the mean
where: \bar{\bar x} = mean of the sample means ; \bar R = mean range ; A_2 = table value: 0.577 for samples of 5
@Control limits of the defect rate
where: \bar p = mean defect rate ; n = sample size
A negative lower limit is set to 0.
@Process capability
where: USL,\ LSL = specification limits ; \sigma = standard deviation
@Capability with a shifted mean
Values of 1.33 or more are usually wanted.
@Defects per million
where: D = defects ; N = units ; O = chances for a defect in each unit
**Six Sigma** aims at 3.4 defects per million with the steps **DMAIC**: define, measure, analyze, improve, control.

# 6.4 Project control: earned value
| Symbol | Meaning
| PV | planned value: budget for the work that **should** be done now
| EV | earned value: budget for the work that **is** done
| AC | actual cost of that work
| BAC | budget at completion
@Cost variance
@Schedule variance
@Cost performance index
@Schedule performance index
@Estimate at completion
!evm | Earned value: late and over the budget. | 480
ex: a project at mid-year
PV = ₱500,000, EV = ₱400,000, AC = ₱480,000.
$ CPI&=\frac{400}{480}=0.833
$ SPI&=\frac{400}{500}=0.8
ans: both are below 1, so the project is over the budget and late

tip: Key ideas
- No standard, no control.
- Below 1 is bad for CPI and SPI.
- Control limits come from the process. Specification limits come from the customer.

trap:
- Mixing up control limits and specification limits.
- Using PV in the cost variance. It needs EV − AC.
- 6σ in the C_pk formula. It uses 3σ.
""", r"""
What is the first step of control? :: Set a standard :: Correct :: Compare :: Measure :: From the plan.
What comes after the comparison in the control cycle? :: Correct the gap :: Set the vision :: Hire people :: Forecast demand :: Or change the standard.
Checking the parts when they arrive is control that is :: feedforward :: concurrent :: feedback :: informal :: Before the work.
Inspecting finished products is control that is :: feedback :: feedforward :: concurrent :: preventive :: After the work.
A supervisor who watches the line now does control that is :: concurrent :: feedforward :: feedback :: strategic :: During the work.
Looking only at large gaps is :: control by exception :: total control :: no control :: feedforward control :: Saves time.
Which chart shows if a process has a special cause? :: Control chart :: Pie chart :: Organization chart :: Gantt chart :: Points outside the limits.
Which chart ranks the causes from largest to smallest? :: Pareto chart :: Histogram :: Scatter diagram :: Control chart :: 80–20 rule.
The fishbone diagram shows :: causes and effect :: time and tasks :: income and cost :: people and rank :: Ishikawa.
A worn tool that moves the mean is a :: special cause :: common cause :: standard :: specification :: It can be found.
Scrap and rework are costs of :: internal failure :: prevention :: appraisal :: external failure :: Found before shipping.
Warranty repair is a cost of :: external failure :: internal failure :: appraisal :: prevention :: The customer has it.
Training for quality is a cost of :: prevention :: appraisal :: internal failure :: external failure :: Before defects.
Who sets the specification limits? :: The customer or the design :: The process :: The control chart :: The accountant :: Voice of the customer.
Control limits come from :: the data of the process :: the customer :: the law :: the competitor :: Voice of the process.
How many sigmas from the mean are the usual control limits? :: 3 :: 1 :: 2 :: 6 :: 99.7%.
Which value of the capability index is usually wanted? :: 1.33 or more :: 0.5 :: 0.8 or less :: 0 :: Enough margin.
If the mean is exactly in the middle, C_pk is :: equal to C_p :: zero :: larger than C_p :: negative :: No shift.
Six Sigma aims at how many defects per million chances? :: 3.4 :: 34 :: 100 :: 1000 :: With the 1.5 sigma shift.
What does DMAIC mean? :: Define, measure, analyze, improve, control :: Design, make, assemble, inspect, close :: Decide, manage, act, invest, check :: Draw, model, apply, install, count :: Six Sigma.
What does CPI below 1 mean? :: Over the budget :: Under the budget :: Ahead of schedule :: Behind schedule only :: EV < AC.
What does SPI above 1 mean? :: Ahead of schedule :: Behind schedule :: Over the budget :: Project closed :: EV > PV.
Earned value is the budget for the work that :: is really done :: should be done :: is left :: is cancelled :: EV.
Actual sales above the budget are a variance that is :: favorable :: unfavorable :: zero :: illegal :: More income.
Why can too much control be bad? :: It costs more than it saves :: It is always illegal :: It makes data exact :: It raises all sales :: Balance.
An independent check of the records is an :: audit :: appraisal :: orientation :: estimate :: Internal or external.
What does PDCA mean? :: Plan, do, check, act :: Pay, deliver, count, approve :: Plan, design, cut, assemble :: Predict, define, change, ask :: Deming cycle.
""")
@c.t(6)
def pch(r):
    n_, p = r.choice([50, 100, 200, 400]), r.choice([.02, .03, .04, .05, .08, .1]); s = math.sqrt(p * (1 - p) / n_); k = r.random() < .6; U, L_ = p + 3 * s, max(0, p - 3 * s); k = k or L_ == 0; return N(r"The mean defect rate is ‹p›, and each sample has ‹n_› boards. Find the upper control limit of the p chart.", U, [p + s, p + 2 * s, p * 1.3 + .001, p + 6 * s], "", r"\(‹p›+3\sqrt{\frac{‹p›(‹1-p›)}{‹n_›}}\). The answer is ‹ANS›.") if k else N(r"The mean defect rate is ‹p›, and each sample has ‹n_› boards. Find the lower control limit of the p chart.", L_, [p - s, p - 2 * s, p + 3 * s, p / 2 + .004], "", r"\(‹p›-3\sqrt{\frac{‹p›(‹1-p›)}{‹n_›}}\). The answer is ‹ANS›.")
@c.t(6)
def xbar(r):
    m, R = r.choice([10, 12, 25, 50, 100]), r.choice([.4, .5, .8, 1.2, 1.5, 2]); n_, A = r.choice([(4, .729), (5, .577), (6, .483)]); k = r.random() < .5; g = 1 if k else -1; return N(r"Samples of ‹n_› parts have a mean of ‹m› mm and a mean range of ‹R› mm (A₂ = ‹A›). Find the ‹'upper' if k else 'lower'› control limit of the mean.", m + g * A * R, [m + g * R, m - g * A * R, m + g * 3 * R], "mm", r"\(‹m›‹'+' if k else '-'›‹A›(‹R›)\) mm. The answer is ‹ANS›.", 5) if 3 * A * R > .1 * m else xbar(r)
@c.t(6)
def cpk(r):
    s, a = r.choice([.02, .05, .1, .2, .5]), r.choice([3, 4, 4.5, 5, 6]); M = r.choice([5, 10, 20, 50]); w = round(a * s, 4); d_ = round(r.choice([.5, 1, 1.5]) * s, 4); mu = round(M + r.choice([-1, 1]) * d_, 4); k = r.random() < .4; U, L_ = round(M + w, 4), round(M - w, 4); return N(r"The specification is ‹f'{M:g} ± {w:g}'› mm, and σ = ‹s› mm. Find C_p.".replace("C_p", r"\(C_p\)"), a / 3, [a / 6, 2 * a / 3, 3 / a], "", r"\(\frac{2(‹w›)}{6(‹s›)}\). The answer is ‹ANS›.") if k else N(r"The specification is ‹f'{M:g} ± {w:g}'› mm. The process has a mean of ‹f'{mu:g}'› mm and σ = ‹s› mm. Find C_pk.".replace("C_pk", r"\(C_{pk}\)"), (w - d_) / (3 * s), [a / 3, (w + d_) / (3 * s), (w - d_) / (6 * s)], "", r"The nearest limit is ‹f'{w-d_:g}'› mm away. \(\frac{‹w-d_›}{3(‹s›)}\). The answer is ‹ANS›.")
@c.t(6)
def dpm(r): N_, O, D = r.choice([500, 800, 1000, 2000, 5000]), r.choice([5, 8, 10, 20, 40]), r.choice([6, 12, 18, 25, 40]); return N(r"‹cm(N_)› boards were tested, each with ‹O› chances for a defect. ‹D› defects were found. Find the DPMO.", D / (N_ * O) * 1e6, [D / N_ * 1e6, D * O / N_ * 1e6, D / (N_ * O) * 1e3], "", r"\(\frac{‹D›}{‹N_›(‹O›)}\times10^6\). The answer is ‹ANS›.")
@c.t(6)
def evm(r):
    PV = r.choice([200, 300, 400, 500, 800]); EV = round(PV * r.choice([.75, .8, .9, 1.1, 1.2])); AC = round(EV * r.choice([.8, .9, 1.1, 1.2, 1.25])); B = PV * r.choice([2, 3]); k = r.randint(0, 3); Q_ = r"A project has PV = ₱‹cm(round((PV)*1000))›, EV = ₱‹cm(round((EV)*1000))› and AC = ₱‹cm(round((AC)*1000))›. "
    if k == 0: return N(Q_ + r"Find the cost performance index.", EV / AC, [AC / EV, EV / PV, AC / PV], "", r"\(\frac{‹EV›}{‹AC›}\). The answer is ‹ANS›.")
    if k == 1: return N(Q_ + r"Find the schedule performance index.", EV / PV, [PV / EV, EV / AC, AC / PV], "", r"\(\frac{‹EV›}{‹PV›}\). The answer is ‹ANS›.")
    if k == 2: return Pm(Q_ + r"Its total budget is ₱‹cm(round((B)*1000))›. Estimate the cost at completion.", B * AC / EV * 1000, [B * 1000, B * EV / AC * 1000, (B + AC) * 1000, B * PV / EV * 1000], r"\(CPI=\frac{‹EV›}{‹AC›}=‹EV/AC›\). \(\frac{‹gr(B*1000)›}{‹EV/AC›}\). The answer is ‹ANS›.")
    a, b = "over the budget" if AC > EV else "under the budget", "late" if EV < PV else "ahead of schedule"; a2, b2 = "under the budget" if AC > EV else "over the budget", "ahead of schedule" if EV < PV else "late"; return Mc(Q_ + r"What is its state?", ["‹a›, ‹b›", "‹a›, ‹b2›", "‹a2›, ‹b›", "‹a2›, ‹b2›"], r"\[\begin{gathered}CV=‹EV›-‹AC›=‹EV-AC›\\[3pt] SV=‹EV›-‹PV›=‹EV-PV›\end{gathered}\] A minus sign is bad in both cases.")
@c.t(6)
def bud(r):
    b, f, w = r.choice([200, 250, 400, 600, 800]), r.choice([.9, .95, 1.05, 1.08, 1.1, 1.15]), r.choice(["cost", "sales"]); a = round(b * f); up = a > b; good = (w == "sales") == up; return Mc(r"The budget for ‹w› was ₱‹cm(round((b)*1000))›, and the real ‹w› ‹'was' if w == 'cost' else 'were'› ₱‹cm(round((a)*1000))›. Which statement is right?", ["The variance is ₱‹cm(round((abs(a-b))*1000))›, ‹'favorable' if good else 'unfavorable'›", "The variance is ₱‹cm(round((abs(a-b))*1000))›, ‹'unfavorable' if good else 'favorable'›", "The variance is ₱‹cm(round((a+b)*1000))›, ‹'favorable' if good else 'unfavorable'›", "There is no variance"], r"\(‹a›-‹b›=‹a-b›\), in thousands. For ‹w›, ‹'more' if up else 'less'› than planned is ‹'good' if good else 'bad'›.")
c.cases(6, "Which type of control is this: {}?", {"Feedforward": "a company checks the skills of welders before they start|materials are tested on arrival", "Concurrent": "a screen shows the temperature of the oven during the run|a supervisor walks along the line", "Feedback": "the head studies the sales report of last month|customers fill in a survey after the repair"}, "It is {k} control.", extra=("Random",))
c.cases(6, "Which cost of quality is this: {}?", {"Prevention": "a seminar on correct soldering|a design review before production", "Appraisal": "a test bench at the end of the line|the calibration of test instruments", "Internal failure": "boards that are scrapped in the plant|rework of a unit before shipping", "External failure": "a repair under warranty|a product recall"}, "It is a cost of: {k}.")
c.cases(6, "Which quality tool fits: {}?", {"Pareto chart": "find the few causes that make most of the defects", "Fishbone diagram": "list the possible causes under man, machine, method and material", "Control chart": "see over time if the process is stable", "Scatter diagram": "see if oven temperature and defects are related", "Histogram": "see the spread of 200 measured values", "Check sheet": "count defects by type during the shift"}, "Use a {k}.")

c.module(7, "Managing product and service operations", "Operations", "Open operations-management course notes", r"""
Compare types of production and layouts
Compute economic order quantity and reorder point
Balance an assembly line
Use lean ideas, Little's law and the learning curve
""", r"""
Economic order quantity :: EOQ=\sqrt{\frac{2DS}{H}}
Yearly inventory cost :: TC=\frac DQS+\frac Q2H
Reorder point :: ROP=d\,L+SS
Takt time :: T=\frac{\text{time available}}{\text{demand}}
Fewest stations :: N=\frac{\sum t}{T}\ \text{(round up)}
Line efficiency :: \eta=\frac{\sum t}{N\,T}\times100
Little's law :: L=\lambda W
Overall equipment effectiveness :: OEE=A\times P\times Q
Learning curve :: T_n=T_1\,n^{\log_2 r}
Utilization :: U=\frac{\text{real output}}{\text{design capacity}}\times100
""", r"""
# 7.1 Operations
**Operations management** turns inputs into goods and services.
| Goods | Services
| can be stored | cannot be stored
| made before sale | made while the customer is there
| easy to measure | quality depends on people
!process | Volume and variety decide the type of process. | 480
| Process | Volume | Variety | Example
| Project | one | very high | bridge, tower
| Job shop | low | high | machine shop
| Batch | medium | medium | bakery, small PCB runs
| Mass (assembly line) | high | low | phones
| Continuous | very high | very low | oil, cement
The **layout** is the place of the machines and people:
| Layout | Arranged by
| Process | type of machine
| Product (line) | order of the steps
| Fixed position | the product stays, as with ships
| Cellular | groups for a family of parts

# 7.2 Inventory
Types: raw material, work in process, finished goods, supplies.
@Economic order quantity
where: D = demand in one year ; S = cost of one order ; H = cost to hold one unit for one year
!eoq | Ordering cost, holding cost and their total. | 480
@Yearly inventory cost
At the EOQ, the ordering cost **equals** the holding cost.
@Reorder point
where: d = demand in one day ; L = lead time in days ; SS = safety stock
**ABC analysis:** A items are few but cost the most, so control them closely.
ex: resistor reels
D = 2400 a year, S = ₱300, H = ₱16.
$ EOQ&=\sqrt{\frac{2(2400)(300)}{16}}=300
ans: 300 reels in one order, 8 orders a year

# 7.3 Line balancing
@Takt time
@Fewest stations
where: \sum t = sum of the times of all tasks
@Line efficiency
where: N = number of stations ; T = cycle time
The slowest station is the **bottleneck**. It sets the output of the whole line.
ex: a phone line
Tasks add to 210 s. The line must give a phone every 60 s.
$ N&=\frac{210}{60}=3.5\rightarrow4
$ \eta&=\frac{210}{4(60)}\times100=87.5\%
ans: 4 stations, 87.5%

# 7.4 Flow and equipment
@Little's law
where: L = number of units in the system ; \lambda = arrival rate ; W = time in the system
@Overall equipment effectiveness
where: A = availability ; P = performance (speed) ; Q = quality
@Utilization
@Learning curve
where: T_1 = time of the first unit ; r = learning rate ; n = number of the unit
With an 80% curve, each time the output **doubles**, the time for a unit falls to 80%.

# 7.5 Lean and new methods
**Lean** removes waste. The seven wastes: overproduction, waiting, transport, extra processing, inventory, motion, defects.
| Idea | Meaning
| Just-in-time (JIT) | parts arrive when they are needed
| Kanban | a card or signal that asks for more
| Kaizen | small improvements all the time
| 5S | sort, set in order, shine, standardize, sustain
| Poka-yoke | a design that prevents mistakes
| Jidoka | stop the line when something is wrong
**Supply chain:** supplier → factory → distributor → store → customer. In the **bullwhip effect**, small changes in the store become large changes at the supplier.
**Product design** steps: idea, feasibility, preliminary design, prototype and test, final design, production.

tip: Key ideas
- EOQ: ordering cost = holding cost.
- Stations are rounded **up**.
- The bottleneck sets the speed.

trap:
- D for one year with H for one month.
- Speeding up a station that is not the bottleneck.
- Forgetting the safety stock in the reorder point.
""", r"""
Which one cannot be stored? :: A haircut :: A phone :: Cement :: A battery :: Services.
Which process has the highest variety? :: Job shop :: Mass production :: Continuous :: Assembly line :: Small amounts of many kinds.
Oil refining is a process that is :: continuous :: batch :: project :: job shop :: Very high volume.
Building a bridge is a :: project :: batch :: mass production :: continuous process :: One of a kind.
In which layout does the product stay in one place? :: Fixed position :: Product layout :: Process layout :: Cellular :: Ships, buildings.
An assembly line is a layout by :: product :: process :: fixed position :: customer :: Order of the steps.
At the EOQ, the ordering cost is :: equal to the holding cost :: zero :: twice the holding cost :: larger than the total cost :: The lowest total.
If the demand becomes 4 times as large, the EOQ becomes :: 2 times as large :: 4 times as large :: 16 times as large :: half :: Square root.
What does the safety stock protect against? :: Late deliveries and high demand :: Fire :: Low prices :: Theft only :: Uncertainty.
In ABC analysis, A items are :: few items with most of the value :: many items with little value :: broken items :: new items :: Control closely.
What sets the output of a line? :: The bottleneck :: The fastest station :: The number of managers :: The first station always :: The slowest step.
Takt time is the time available divided by :: the demand :: the number of stations :: the task time :: the price :: Pace of the customer.
The number of stations in a line is rounded :: up :: down :: to the nearest ten :: to an even number :: A part of a station is not possible.
On an 80% learning curve, the time of unit 2 is :: 80% of unit 1 :: 20% of unit 1 :: equal to unit 1 :: 64% of unit 1 :: One doubling.
OEE is availability times performance times :: quality :: price :: people :: demand :: Three factors.
Little's law links the number in the system, the arrival rate and :: the time in the system :: the price :: the quality :: the distance :: L = λW.
What does JIT reduce most? :: Inventory :: Quality :: Safety :: Training :: Parts come when needed.
A card that asks for more parts is a :: kanban :: kaizen :: poka-yoke :: jidoka :: Pull system.
Small improvements all the time are called :: kaizen :: kanban :: takt :: bullwhip :: Japanese: change for the better.
A plug that fits only the right way is an example of :: poka-yoke :: kanban :: 5S :: kaizen :: Mistake-proof.
What is the first S in 5S? :: Sort :: Shine :: Sustain :: Standardize :: Remove what is not needed.
Which one is a waste in lean? :: Overproduction :: Training :: Design :: Maintenance :: Seven wastes.
In the bullwhip effect, the changes in demand grow toward :: the supplier :: the customer :: the store :: the government :: Upstream.
Boards that wait between two stations are :: work in process :: raw material :: finished goods :: supplies :: WIP.
What is a prototype for? :: Test the design before production :: Sell at a high price :: Replace the drawing :: Store in a museum :: Find errors early.
Which production plan makes to stock? :: Standard bulbs in a store :: A ship for one client :: A custom suit :: A bridge :: Made before the order.
Subcontracting a part of the work is :: outsourcing :: forecasting :: benchmarking :: crashing :: To an outside company.
""")
@c.t(7)
def eoq(r):
    D, S, H = r.choice([(2400, 300, 16), (1200, 200, 12), (5000, 100, 4), (3600, 250, 20), (10000, 80, 16), (4000, 450, 9), (7200, 100, 9), (1800, 400, 25), (900, 200, 10), (6000, 300, 10)]); q = math.sqrt(2 * D * S / H); k = r.choice([0, 0, 1, 2]); return [N(r"A shop uses ‹cm(D)› parts in a year. One order costs ₱‹S›, and it costs ₱‹H› to hold one part for a year. Find the economic order quantity.", q, [math.sqrt(D * S / H), 2 * D * S / H / 100, math.sqrt(2 * D * H / S), q * 2], "parts", r"\(\sqrt{\frac{2(‹D›)(‹S›)}{‹H›}}\). The answer is ‹ANS›."), Pm(r"A shop uses ‹cm(D)› parts in a year. One order costs ₱‹S›, and it costs ₱‹H› to hold one part for a year. Find the lowest yearly cost of ordering and holding.", q * H, [q * H / 2, q * S, D * S / 10, q * H * 2], r"\(EOQ=\sqrt{\frac{2(‹D›)(‹S›)}{‹H›}}=‹q›\). \(\frac{‹D›}{‹q›}(‹S›)+\frac{‹q›}{2}(‹H›)\). The answer is ‹ANS›."), N(r"A shop uses ‹cm(D)› parts in a year. One order costs ₱‹S›, and it costs ₱‹H› to hold one part for a year. How many orders are placed in a year with the EOQ?", D / q, [q / 10, D / q * 2, 12 * D / q / 5], "orders", r"\(EOQ=\sqrt{\frac{2(‹D›)(‹S›)}{‹H›}}=‹q›\). \(\frac{‹D›}{‹q›}\). The answer is ‹ANS›.")][k]
@c.t(7)
def rop(r): d_, L_, s = r.choice([15, 20, 25, 40, 60, 80]), r.randint(3, 12), r.choice([30, 50, 60, 100, 150]); return I(r"A plant uses ‹d_› motors a day. A delivery takes ‹L_› days, and the safety stock is ‹s› motors. Find the reorder point.", d_ * L_ + s, [d_ * L_, d_ * L_ - s, d_ + L_ + s, (d_ + s) * L_], "motors", r"\(‹d_›(‹L_›)+‹s›\). The answer is ‹ANS›.")
@c.t(7)
def linb(r):
    T, S = r.choice([30, 40, 50, 60, 90, 120]), r.choice([2.3, 2.7, 3.2, 3.5, 3.8, 4.4, 4.7, 5.5, 5.8]); s = round(T * S); n_ = math.ceil(s / T - 1e-9); k = r.randint(0, 2); h = r.choice([7, 7.5, 8]); Q = r.choice([240, 300, 420, 480, 600]); return [I(r"The tasks of an assembly line add to ‹s› s. The cycle time is ‹T› s. Find the fewest stations.", n_, [n_ - 1, n_ + 1, n_ + 2], "stations", r"\(\frac{‹s›}{‹T›}=‹s/T›\), rounded up. The answer is ‹ANS›."), N(r"The tasks of an assembly line add to ‹s› s. The line has ‹n_› stations and a cycle time of ‹T› s. Find the line efficiency.", s / (n_ * T) * 100, [100 - s / (n_ * T) * 100, s / ((n_ + 1) * T) * 100, T / s * 100], r"\%", r"\(\frac{‹s›}{‹n_›(‹T›)}\times100\). The answer is ‹ANS›."), N(r"A line works ‹h› hours a day, and the demand is ‹Q› units a day. Find the takt time.", h * 3600 / Q, [Q / h, h * 60 / Q, h * 3600 / Q * 1.5], "s", r"\(\frac{‹h›(3600)}{‹Q›}\) s. The answer is ‹ANS›.")][k]
@c.t(7)
def oee(r): a, p, q = r.choice([80, 85, 90, 95]), r.choice([75, 80, 90, 95]), r.choice([90, 95, 98, 99]); return N(r"A machine has an availability of ‹a›%, a performance of ‹p›% and a quality of ‹q›%. Find its OEE.", a * p * q / 1e4, [(a + p + q) / 3, min(a, p, q) - 2 if min(a, p, q) - 2 > a * p * q / 1e4 * 1.05 else 97, a * p / 100 * 1.12], r"\%", r"\(‹a/100›(‹p/100›)(‹q/100›)=‹a*p*q/1e6›\). In percent, this is ‹ANS›.")
@c.t(7)
def lit(r):
    k = r.random() < .5; l, W = r.choice([6, 10, 12, 20, 30, 40]), r.choice([.2, .25, .5, .75, 1.5, 2, 3]); return N(r"A repair center gets ‹l› phones an hour. A phone stays ‹W› h on average. Find the mean number of phones in the center.", l * W, [l / W, W / l, l * W * 1.5, l + W], "phones", r"\(‹l›(‹W›)\). The answer is ‹ANS›.") if k else N(r"A line has ‹round(l*W*10)› units in process on average, and it finishes ‹l› units an hour. How long does a unit stay in the line?", round(l * W * 10) / l, [l / round(l * W * 10), l * W, round(l * W * 10) / l / 2], "h", r"\(\frac{‹round(l*W*10)›}{‹l›}\) h. The answer is ‹ANS›.")
@c.t(7)
def lrn(r): T, L_, n_ = r.choice([10, 20, 40, 50, 100]), r.choice([80, 85, 90, 95]), r.choice([2, 4, 8, 16, 32]); d_ = round(math.log2(n_)); return N(r"The first unit takes ‹T› h. The learning curve is ‹L_›%. Find the time of unit ‹n_›.", T * (L_ / 100) ** d_, [T * (L_ / 100) ** n_, T / n_, T * L_ / 100 * .9, T * (1 - d_ * (100 - L_) / 100)], "h", r"Unit ‹n_› is ‹d_› ‹'doubling' if d_ == 1 else 'doublings'› after unit 1. \(‹T›(‹L_/100›)^{‹d_›}\) h. The answer is ‹ANS›.")
@c.t(7)
def btl(r):
    t = r.sample([20, 25, 30, 36, 40, 45, 50, 60, 72, 90], 4); m = max(t); assert 3600 % m == 0; T = ", ".join(map(str, t[:-1])) + f" and {t[-1]}"; return I(r"Four stations in a row need ‹T› s for each unit. How many units can the line make in one hour?", 3600 // m, [3600 // min(t), 3600 * 4 // sum(t), 3600 // sum(t)], "units", r"The slowest station needs ‹m› s. \(\frac{3600}{‹m›}\). The answer is ‹ANS›.")
c.cases(7, "Which type of process is this: {}?", {"Project": "a company builds one cell tower|a firm installs one hospital network", "Job shop": "a small shop makes special metal parts to order", "Batch": "a bakery makes 200 rolls, then 100 cakes|a PCB maker runs 500 boards of one design, then another", "Mass production": "a line makes the same phone all day", "Continuous": "a refinery runs day and night|a cement kiln never stops"}, "The process is: {k}.")
c.cases(7, "Which lean idea is this: {}?", {"Kanban": "an empty bin tells the store to send more screws", "Kaizen": "workers suggest one small improvement each week", "Poka-yoke": "a fixture accepts the board only in the right direction", "5S": "tools have marked places, and the bench is cleaned daily", "Jidoka": "a sensor stops the machine when a part is wrong", "Just-in-time": "parts arrive a few hours before they are used"}, "The idea is {k}.")
c.cases(7, "Which waste is this: {}?", {"Overproduction": "a plant makes 500 units more than ordered", "Waiting": "workers stand idle because parts are late", "Transport": "boards travel between two buildings for no reason", "Motion": "a worker walks 20 m for each tool", "Defects": "10% of the boards must be reworked", "Inventory": "six months of parts lie in the store", "Extra processing": "a hidden side of the case is polished"}, "The waste is: {k}.")

c.module(8, "Managing marketing and finance", "Marketing, finance", "Open marketing and finance course notes", r"""
Use the marketing mix, segments and the product life cycle
Set a price and compute markup and margin
Read the balance sheet and the income statement
Compute the main financial ratios
""", r"""
Markup on cost :: MU=\frac{\text{price}-\text{cost}}{\text{cost}}\times100
Gross margin :: GM=\frac{\text{price}-\text{cost}}{\text{price}}\times100
Market share :: MS=\frac{\text{own sales}}{\text{sales of the market}}\times100
Accounting equation :: \text{Assets}=\text{Liabilities}+\text{Equity}
Current ratio :: CR=\frac{\text{current assets}}{\text{current liabilities}}
Quick ratio :: QR=\frac{\text{current assets}-\text{inventory}}{\text{current liabilities}}
Debt-to-equity ratio :: DE=\frac{\text{liabilities}}{\text{equity}}
Net profit margin :: NPM=\frac{\text{net income}}{\text{sales}}\times100
Return on equity :: ROE=\frac{\text{net income}}{\text{equity}}\times100
Inventory turnover :: IT=\frac{\text{cost of goods sold}}{\text{average inventory}}
Break-even quantity :: Q=\frac{FC}{p-v}
""", r"""
# 8.1 Marketing
**Marketing** finds what customers need and gives it to them with a profit.
| The four Ps | Questions
| Product | what does it do, which quality, which brand?
| Price | how much, which discount?
| Place | where and how is it sold?
| Promotion | how do people hear about it?
For services, three more: **people, process, physical evidence**.
**STP:** **segment** the market, choose a **target**, and set your **position** in the mind of the customer.
| Segment by | Example
| Geographic | region, climate
| Demographic | age, income, job
| Psychographic | lifestyle, values
| Behavioral | use, loyalty
Promotion tools: advertising, personal selling, sales promotion, public relations, direct and online marketing.

# 8.2 Product life cycle
!plc | Product life cycle: sales and profit. | 520
| Stage | Sales | Action
| Introduction | slow, loss | make it known
| Growth | rise fast | build the brand, more places
| Maturity | highest, flat | defend the share, cut cost
| Decline | fall | reduce, renew or stop

# 8.3 Price
- **Cost-plus:** cost + markup.
- **Penetration:** low price to win the market fast.
- **Skimming:** high price first, for buyers who want the newest.
- **Competition-based** and **value-based** pricing.
@Markup on cost
@Gross margin
@Market share
@Break-even quantity
where: FC = fixed cost ; p = price ; v = variable cost of one unit
ex: markup is not margin
Cost ₱80, price ₱100.
$ MU&=\frac{20}{80}\times100=25\%
$ GM&=\frac{20}{100}\times100=20\%
ans: 25% markup, 20% margin

# 8.4 Finance
The **finance function** gets money, uses it well, and protects it.
| Source | Examples
| Short term (up to 1 year) | trade credit, bank loan, commercial paper
| Long term | term loan, **bonds** (debt), **stock** (ownership), retained earnings
Three financial statements tell the story:
| Statement | Shows
| Balance sheet | what the company owns and owes on **one day**
| Income statement | income and costs over a **period**
| Cash flow statement | cash in and out over a period
@Accounting equation
!balance | Balance sheet: both sides are equal. | 460

# 8.5 Ratios
| Group | Question
| Liquidity | can it pay the bills soon?
| Leverage | how much is borrowed?
| Activity | does it use its assets well?
| Profitability | does it earn enough?
@Current ratio
@Quick ratio
@Debt-to-equity ratio
@Net profit margin
@Return on equity
@Inventory turnover
A profit is **not** the same as cash. A company with a profit can still fail if customers pay late.

# 8.6 Risk
A **pure risk** can only bring a loss (fire). A **speculative risk** can bring a gain or a loss (a new product). Ways to treat risk: avoid, reduce, keep, or **transfer** (insurance).

tip: Key ideas
- Markup uses the cost, margin uses the price.
- Bond = you owe. Stock = they own a part.
- Balance sheet: one day. Income statement: a period.

trap:
- Markup and margin mixed up.
- Inventory left in the quick ratio.
- Calling a loan an income.
""", r"""
What are the four Ps? :: Product, price, place, promotion :: People, plan, profit, product :: Power, price, plant, people :: Plan, produce, pack, pay :: Marketing mix.
Which P is a store or a website? :: Place :: Price :: Product :: Promotion :: Distribution.
Which P is an advertisement? :: Promotion :: Place :: Price :: Product :: Tell the customer.
Dividing a market by age and income is a segmentation that is :: demographic :: geographic :: psychographic :: behavioral :: People data.
Dividing a market by lifestyle is a segmentation that is :: psychographic :: demographic :: geographic :: behavioral :: Values.
What comes after segmenting in STP? :: Targeting :: Positioning :: Pricing :: Packing :: Then positioning.
In which stage of the life cycle are the sales highest? :: Maturity :: Introduction :: Growth :: Decline :: Flat top.
In which stage does a product usually lose money? :: Introduction :: Growth :: Maturity :: None of these :: High launch cost.
A low first price to win many customers is :: penetration :: skimming :: cost-plus :: dumping of waste :: Fast market share.
A high first price for buyers who want the newest is :: skimming :: penetration :: discounting :: cost-plus :: Later it falls.
Which percent uses the cost as its base? :: Markup :: Margin :: Market share :: Tax :: (Price − cost)/cost.
With the same price and cost, the markup is always :: larger than the margin :: smaller than the margin :: equal to the margin :: zero :: The cost is smaller than the price.
Which statement shows what the company owns on one day? :: Balance sheet :: Income statement :: Cash flow statement :: Budget :: Assets, liabilities, equity.
Which statement shows the profit of the year? :: Income statement :: Balance sheet :: Organization chart :: Purchase order :: Over a period.
Assets are equal to :: liabilities plus equity :: income minus cost :: liabilities minus equity :: cash only :: Accounting equation.
Which one is a current asset? :: Inventory :: A building :: A patent :: Land :: Cash within one year.
Which one is a liability? :: A bank loan :: Cash :: A machine :: Sales :: Money that you owe.
Bonds are a form of :: debt :: ownership :: insurance :: profit :: The company must pay back.
People who hold the common stock are :: owners :: lenders :: suppliers :: auditors :: Ownership.
Which ratio shows if the company can pay its bills soon? :: Current ratio :: Return on equity :: Gross margin :: Market share :: Liquidity.
What does the quick ratio leave out? :: Inventory :: Cash :: Receivables :: Current liabilities :: It may not sell fast.
A high debt-to-equity ratio means more :: borrowed money :: own money :: cash :: customers :: Leverage.
Which one is a source of short-term money? :: Trade credit :: Common stock :: A 10-year bond :: Retained earnings for a plant :: Pay the supplier later.
Fire is a risk that is :: pure :: speculative :: positive :: financial gain :: Only a loss is possible.
Buying insurance is a way to :: transfer the risk :: avoid the risk :: increase the risk :: hide the risk :: The insurer pays.
Can a company with a profit run out of cash? :: Yes, if customers pay late :: No, never :: Only if it has no staff :: Only in January :: Profit is not cash.
Selling face to face to a company is :: personal selling :: advertising :: public relations :: sales promotion :: Common for industrial goods.
""")
@c.t(8)
def mkp(r):
    c0, m = r.choice([80, 120, 200, 250, 400, 600, 800, 1500]), r.choice([20, 25, 40, 50, 60, 100]); p = c0 * (1 + m / 100); k = r.randint(0, 2); return [Pm(r"A device costs ₱‹cm(c0)› to make. The markup on cost is ‹m›%. Find the price.", p, [c0 * m / 100, c0 / (1 - m / 100) if m < 100 else c0 * 3, c0 + m, c0 * (1 + m / 200)], r"\(‹c0›(1+‹m/100›)\). The answer is ‹ANS›."), N(r"A device costs ₱‹cm(c0)› and sells for ₱‹cm(p)›. Find the gross margin (based on the price).", (p - c0) / p * 100, [m, c0 / p * 100, p / c0 * 100], r"\%", r"\(\frac{‹gr(p)›-‹gr(c0)›}{‹gr(p)›}\times100\). The answer is ‹ANS›."), Pm(r"A device costs ₱‹cm(c0)› to make. The store wants a margin of ‹m if m < 60 else 30›% of the price. Find the price.", c0 / (1 - (m if m < 60 else 30) / 100), [c0 * (1 + (m if m < 60 else 30) / 100), c0 * (m if m < 60 else 30) / 100, c0 / ((m if m < 60 else 30) / 100)], r"\(\frac{‹c0›}{1-‹(m if m < 60 else 30)/100›}\). The answer is ‹ANS›.")][k]
@c.t(8)
def liq(r):
    a, i, l = r.choice([400, 500, 600, 800, 900]), r.choice([80, 100, 150, 200, 240]), r.choice([200, 250, 300, 400]); k = r.random() < .5; return N(r"A company has current assets of ₱‹cm(round((a)*1000))› with ₱‹cm(round((i)*1000))› of inventory. Its current liabilities are ₱‹cm(round((l)*1000))›. Find the ‹'current' if k else 'quick'› ratio.", a / l if k else (a - i) / l, [(a - i) / l if k else a / l, l / a, (a + i) / l, i / l], "", r"\(\frac{‹a› ‹'' if k else '-'+str(i)›}{‹l›}\). The answer is ‹ANS›.")
@c.t(8)
def fin(r):
    S, n_, E, L_ = r.choice([2, 4, 5, 8, 10]), r.choice([4, 5, 8, 10, 12]), r.choice([1.5, 2, 2.5, 4]), r.choice([1, 1.5, 3, 5]); N_ = S * n_ / 100; k = r.randint(0, 2); Q_ = r"A company has sales of ₱‹S› million, a net income of ₱‹cm(round((round(N_*1000))*1000))›, liabilities of ₱‹L_› million and an equity of ₱‹E› million. "; return [N(Q_ + "Find the net profit margin.", n_, [N_ / E * 100, N_ / (E + L_) * 100, n_ * 2.2], r"\%", r"\(\frac{‹N_›}{‹S›}\times100\). The answer is ‹ANS›."), N(Q_ + "Find the return on equity.", N_ / E * 100, [n_, N_ / (E + L_) * 100, N_ / L_ * 100, E / S * 100], r"\%", r"\(\frac{‹N_›}{‹E›}\times100\). The answer is ‹ANS›."), N(Q_ + "Find the debt-to-equity ratio.", L_ / E, [E / L_, L_ / (E + L_), L_ / S], "", r"\(\frac{‹L_›}{‹E›}\). The answer is ‹ANS›.")][k]
@c.t(8)
def acc(r):
    a, b, c0, l = [r.randrange(100, 900, 50) for _ in range(4)]; T = a + b + c0; assert T - l > 60; k = r.random() < .5; return Pm(r"A company has cash of ₱‹cm(round((a)*1000))›, inventory of ₱‹cm(round((b)*1000))› and machines of ₱‹cm(round((c0)*1000))›. It owes ₱‹cm(round((l)*1000))›. Find the equity.", (T - l) * 1000, [T * 1000, (T + l) * 1000, (a - l) * 1000 if a > l else l * 1000, (b + c0) * 1000], r"In thousands: \(‹a›+‹b›+‹c0›-‹l›=‹T-l›\). The answer is ‹ANS›.")
@c.t(8)
def shr(r):
    M, p, g = r.choice([20, 40, 50, 80, 120, 200]), r.choice([10, 15, 20, 25, 30, 35]), r.choice([10, 20, 25]); q = round(M * p / 100, 2); k = r.random() < .6; return N(r"The market sells ₱‹M› million of routers in a year. Your company sells ₱‹f'{q:g}'› million. Find your market share.", p, [100 / p, 100 - p, p * 1.5], r"\%", r"\(\frac{‹q›}{‹M›}\times100\). The answer is ‹ANS›.") if k else N(r"The market sells ₱‹M› million of routers in a year and grows by ‹g›%. Your company sells ₱‹f'{q:g}'› million in both years. Find your new market share.", p / (1 + g / 100), [p, p * (1 + g / 100), p - g if p - g > 1 else p / 2], r"\%", r"\(\frac{‹q›}{‹M›(‹1+g/100›)}\times100\). The answer is ‹ANS›.")
@c.t(8)
def ivt(r):
    C, a, b = r.choice([600, 900, 1200, 1800, 2400, 3600]), r.choice([100, 150, 200, 250]), r.choice([140, 170, 200, 250]); m = (a + b) / 2; k = r.random() < .5; return N(r"The cost of goods sold is ₱‹cm(round((C)*1000))›. The inventory was ₱‹cm(round((a)*1000))› in January and ₱‹cm(round((b)*1000))› in December. Find the inventory turnover.", C / m, [C / (a + b), m / C, C / m * 1.5], "times", r"\(\frac{‹C›}{(‹a›+‹b›)/2}\). The answer is ‹ANS›.") if k else N(r"The cost of goods sold is ₱‹cm(round((C)*1000))› a year, and the average inventory is ₱‹cm(m*1000)›. How many days does the inventory last (365 days)?", 365 * m / C, [C / m, 365 * C / m / 100, 12 * m / C * 7], "days", r"\(\frac{‹m›}{‹C›}(365)\) days. The answer is ‹ANS›.")
@c.t(8)
def bep(r):
    F_, p, v = r.choice([60, 90, 120, 150, 240]) * 1000, r.choice([250, 300, 400, 500]), r.choice([100, 130, 150, 200]); q = math.ceil(F_ / (p - v) - 1e-9); return I(r"A new product has fixed costs of ₱‹cm(F_)› a month. It sells for ₱‹p› and has a variable cost of ₱‹v›. How many units a month are needed to break even?", q, [math.ceil(F_ / p), math.ceil(F_ / v), math.ceil(F_ / (p + v))], "units", r"\(\frac{‹gr(F_)›}{‹p›-‹v›}\), rounded up. The answer is ‹ANS›.")
c.cases(8, "Which P of the marketing mix is this: {}?", {"Product": "a phone gets a better battery|a new package keeps the cable safe", "Price": "a discount of 10% in June|a monthly plan at ₱999", "Place": "the radio is now sold online and in malls|a company opens a warehouse in Cebu", "Promotion": "a video about the router on social media|free samples at a trade fair"}, "It is: {k}.")
c.cases(8, "Which stage of the product life cycle is this: {}?", {"Introduction": "a new device has few buyers and a high launch cost", "Growth": "sales double in a year and new competitors enter", "Maturity": "sales are high but flat, and brands fight with price", "Decline": "sales of DVD players fall year after year"}, "The stage is: {k}.")
c.cases(8, "Where does this item belong: {}?", {"Current asset": "cash in the bank|products in the warehouse|money that customers will pay in 30 days", "Fixed asset": "a factory building|a pick-and-place machine", "Current liability": "a supplier bill due in 30 days|wages not yet paid", "Long-term liability": "a bank loan of ten years|bonds due in 2040", "Equity": "money that the owners put in|profit kept in the company"}, "It is: {k}.")
c.cases(8, "Which way of pricing is this: {}?", {"Penetration": "a new network starts with a very low price to win many users", "Skimming": "a new phone starts at a high price that falls each year", "Cost-plus": "a shop adds 30% to the cost of each part", "Value-based": "a tool is priced by the money that it saves the customer", "Competition-based": "a store sets the same price as its rival"}, "It is: {k} pricing.")
