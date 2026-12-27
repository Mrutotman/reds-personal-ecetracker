from mgmt_core import *

c.module(1, "Evolution of management theory", "Management theory", "Open management course notes", r"""
Match each management thinker with the main idea
Compare the classical, human and modern views
Compute standard time, productivity and piece-rate pay
""", r"""
Labor productivity :: P=\frac{\text{output}}{\text{labor hours}}
Multifactor productivity :: P=\frac{\text{value of the output}}{\text{labor}+\text{material}+\text{energy}+\dots}
Normal time :: NT=\text{observed time}\times\text{rating}
Standard time :: ST=\frac{NT}{1-A}
Standard output :: Q=\frac{\text{time in the shift}}{ST}
Differential piece rate (Taylor) :: \text{Pay}=\text{pieces}\times\text{rate (high rate if the standard is reached)}
""", r"""
# 1.1 What is management?
**Management** is the work of reaching goals **with and through people**, using money, machines, materials and time well.
**Engineering management** joins engineering knowledge with planning, organizing, leading and controlling.
!timeline | Main schools of management theory. | 540

# 1.2 Classical view (about 1900–1930)
**Scientific management: Frederick W. Taylor.** Find the one best way for each job by measurement, choose and train the worker, pay for the output.
- **Frank and Lillian Gilbreth:** motion study; small motions called **therbligs**.
- **Henry Gantt:** the **Gantt chart** and a bonus for finished tasks.
- **Henry Ford:** the moving assembly line (1913).
**Administrative management: Henri Fayol.** He gave **five functions** (plan, organize, command, coordinate, control) and **14 principles**.
| Principle of Fayol | Meaning
| Division of work | specialists do more and better
| Authority and responsibility | the right to give orders comes with a duty
| Unity of command | each worker has **one** boss
| Unity of direction | one plan, one head for one goal
| Scalar chain | clear line from top to bottom
| Esprit de corps | team spirit
**Bureaucracy: Max Weber.** Clear rules, written records, fixed ranks, and jobs given by ability, not by family.

# 1.3 Behavioral view (from 1930)
**Hawthorne studies: Elton Mayo.** At a Western Electric plant, output rose when workers got **attention**, not only better light. This is the **Hawthorne effect**.
- **Abraham Maslow:** hierarchy of needs.
- **Douglas McGregor:** **Theory X** (people avoid work and need control) and **Theory Y** (people like to work and take responsibility).
- **Mary Parker Follett:** solve conflict by joining the interests.
- **Chester Barnard:** a boss has authority only if people accept it.

# 1.4 Quantitative and modern view
| View | Idea
| Management science | models, statistics, linear programming (after World War II)
| Systems | the company is an open system: input, process, output, feedback
| Contingency | there is **no** one best way; it depends on the case
| Quality (Deming, Juran, Crosby) | build quality in, improve always
| Theory Z (Ouchi) | long jobs, group decisions, trust
!system | A company as an open system. | 500

# 1.5 Measuring work
@Labor productivity
@Multifactor productivity
@Normal time
where: \text{rating} = speed of the worker compared with normal, such as 1.10
@Standard time
where: A = allowance for rest and delay, as a part of the working time
@Standard output
ex: a time study
Observed time 2.0 min, rating 1.08, allowance 10% of the working time.
$ NT&=2.0(1.08)=2.16\ \mathrm{min}
$ ST&=\frac{2.16}{1-0.10}=2.4\ \mathrm{min}
ans: 2.4 min for one piece, or 200 pieces in 8 hours
@Differential piece rate (Taylor)
Taylor paid a high rate for **all** pieces when the standard was reached, and a low rate when it was not.

tip: Key ideas
- Taylor: worker and task. Fayol: the whole company.
- Mayo: attention and groups matter.
- Contingency: it depends.

trap:
- Unity of command (one boss) mixed up with unity of direction (one plan).
- Theory Y called the "lazy worker" theory. That is X.
""", r"""
Who is the father of scientific management? :: Frederick W. Taylor :: Henri Fayol :: Max Weber :: Elton Mayo :: Time study, one best way.
Who gave the 14 principles of management? :: Henri Fayol :: Henry Gantt :: Abraham Maslow :: Peter Drucker :: Administrative management.
Who wrote about bureaucracy? :: Max Weber :: Henry Ford :: Douglas McGregor :: W. Edwards Deming :: Rules, ranks, records.
Who led the Hawthorne studies? :: Elton Mayo :: Frank Gilbreth :: Henri Fayol :: Joseph Juran :: At Western Electric.
Who studied motions called therbligs? :: Frank and Lillian Gilbreth :: Taylor and Ford :: Mayo and Maslow :: Weber and Fayol :: Gilbreth spelled backward (about).
What did the Hawthorne studies show? :: Attention and groups change the output :: Only light changes the output :: Pay is the only motive :: Machines replace all workers :: Hawthorne effect.
"Each worker has only one boss" is :: unity of command :: unity of direction :: scalar chain :: division of work :: Fayol.
"One head and one plan for one goal" is :: unity of direction :: unity of command :: order :: equity :: Fayol.
The clear line of authority from top to bottom is the :: scalar chain :: span of control :: esprit de corps :: assembly line :: Fayol.
Which theory says that people avoid work? :: Theory X :: Theory Y :: Theory Z :: Equity theory :: McGregor.
Which theory says that people like responsibility? :: Theory Y :: Theory X :: Scientific theory :: Game theory :: McGregor.
Theory Z comes from the study of companies in :: Japan :: France :: Germany :: the Philippines :: William Ouchi.
Which view says that there is no one best way? :: Contingency view :: Scientific management :: Bureaucracy :: Administrative view :: It depends on the case.
In the systems view, a company is :: an open system with feedback :: a closed box :: a set of rules only :: a machine without people :: Input, process, output.
Who made the moving assembly line for cars famous? :: Henry Ford :: Henry Gantt :: Henri Fayol :: Max Weber :: 1913.
What does a Gantt chart show? :: Tasks as bars on a time line :: Ranks of the company :: Costs of each product :: Needs of the workers :: Still used today.
Management science uses mostly :: mathematical models :: personal stories :: old customs :: secret rules :: Statistics, linear programming.
Which idea belongs to Weber? :: Jobs are given by ability and rules :: Jobs are given to relatives :: No written records :: Two bosses for each worker :: Bureaucracy.
Who said that authority works only if people accept it? :: Chester Barnard :: Frederick Taylor :: Henry Ford :: Philip Crosby :: Acceptance theory.
Which school began to look at the feelings of workers? :: Behavioral school :: Scientific management :: Bureaucracy :: Quantitative school :: Human relations.
What is a standard time? :: Time for one piece with normal speed and allowances :: The fastest time ever :: The time of the slowest worker :: The length of a shift :: Fair time.
What does an allowance cover? :: Rest and small delays :: Bonus pay :: Broken machines for a week :: The time of the boss :: Personal, fatigue, delay.
Which one is a goal of motion study? :: Remove motions that are not needed :: Make the day longer :: Hire more bosses :: Raise the price :: Gilbreth.
Who is known for total quality and 14 points? :: W. Edwards Deming :: Henri Fayol :: Max Weber :: Henry Gantt :: Not the same as Fayol's 14 principles.
Esprit de corps means :: team spirit :: strict order :: high pay :: division of work :: Fayol.
Management is reaching goals :: with and through people :: alone :: by luck :: only with machines :: Definition.
""")
@c.t(1)
def prod(r):
    a, h, w = r.choice([120, 200, 240, 360, 480, 600]), r.choice([8, 10]), r.choice([4, 5, 6, 8]); k = r.random() < .5; b, h2 = round(a * r.choice([1.1, 1.2, 1.25, 1.5])), h; p, p2 = a / (h * w), b / (h * (w - 1)); return N(r"‹w› workers make ‹a› boards in a shift of ‹h› hours. Find the labor productivity.", p, [a / h, a / w, h * w / a, a * w / h], "boards/hour", r"\(\frac{‹a›}{‹w›(‹h›)}\) boards/hour. The answer is ‹ANS›.") if k else N(r"‹w› workers make ‹a› boards in ‹h› hours. With a new jig, ‹w-1› workers make ‹b› boards in ‹h› hours. By how many percent does the labor productivity rise?", (p2 / p - 1) * 100, [(b / a - 1) * 100, p2 / p * 100, (1 - p / p2) * 100], r"\%", r"\(P_1=\frac{‹a›}{‹w›(‹h›)}=‹p›\) and \(P_2=\frac{‹b›}{‹w-1›(‹h›)}=‹p2›\). \(\left(\frac{‹p2›}{‹p›}-1\right)\times100\). The answer is ‹ANS›.")
@c.t(1)
def mfp(r):
    q, p, l, m, e = r.choice([500, 800, 1000, 1200]), r.choice([200, 250, 300, 400]), r.choice([40, 60, 80]), r.choice([80, 90, 120]), r.choice([10, 20, 30]); return N(r"A shop makes ‹cm(q)› units worth ₱‹p› each. It spends ₱‹cm(round((l)*1000))› on labor, ₱‹cm(round((m)*1000))› on materials and ₱‹cm(round((e)*1000))› on energy. Find the multifactor productivity.", q * p / 1000 / (l + m + e), [q * p / 1000 / l, q * p / 1000 / (l + m), (l + m + e) / (q * p / 1000)], "", r"In thousand pesos: \(\frac{‹q*p/1000›}{‹l›+‹m›+‹e›}\). The answer is ‹ANS›.")
@c.t(1)
def std(r):
    t, g, A = r.choice([1.2, 1.5, 2, 2.5, 3, 4, 5]), r.choice([.9, .95, 1.05, 1.1, 1.2]), r.choice([10, 12, 15, 20]); s = t * g / (1 - A / 100); k = r.random() < .6; return N(r"A task takes ‹t› min (observed). The rating is ‹round(g*100)›% and the allowance is ‹A›% of the working time. Find the standard time.", s, [t * g, t / (1 - A / 100), t * g * (1 - A / 100), t / g], "min", r"\(NT=‹t›(‹g›)=‹t*g›\ \mathrm{min}\). \(\frac{‹t*g›}{1-‹A/100›}\) min. The answer is ‹ANS›.") if k else I(r"A task takes ‹t› min (observed). The rating is ‹round(g*100)›% and the allowance is ‹A›% of the working time. How many whole pieces are the standard for 8 hours?", math.floor(480 / s + 1e-9), [math.floor(480 / t), math.floor(480 / (t * g)), math.floor(60 / s)], "pieces", r"\(ST=\frac{‹t›(‹g›)}{1-‹A/100›}=‹s›\) min. \(\frac{480}{‹s›}\), rounded down. The answer is ‹ANS›.")
@c.t(1)
def piece(r):
    s, lo, hi = r.choice([100, 120, 150, 200]), r.choice([4, 5, 6]), r.choice([7, 8, 9]); q = s + r.choice([-20, -10, 0, 10, 20, 30]); k = q >= s; return Pm(r"Taylor's plan pays ₱‹lo› for each piece below the standard of ‹s› pieces, and ₱‹hi› for each piece if the standard is reached. A worker makes ‹q› pieces. Find the pay.", q * (hi if k else lo), [q * (lo if k else hi), s * lo + max(0, q - s) * hi, s * hi], r"The standard is ‹'reached' if k else 'not reached'›. \(‹q›(‹hi if k else lo›)\). The answer is ‹ANS›.")
c.cases(1, "Whose idea is this: {}?", {"Frederick W. Taylor": "measure a task with a stopwatch and find the one best way|pay workers by the piece with a high and a low rate", "Henri Fayol": "a manager plans, organizes, commands, coordinates and controls|each worker should have only one boss", "Max Weber": "a good office has written rules and jobs given by ability|an organization with fixed ranks and records", "Elton Mayo": "workers do more when someone pays attention to them|the social group at work matters", "Henry Gantt": "draw the tasks as bars on a time line", "Frank and Lillian Gilbreth": "film a bricklayer to remove motions that are not needed", "Douglas McGregor": "managers believe either Theory X or Theory Y"}, "It is the idea of {k}.")
c.cases(1, "Which principle of Fayol is broken: {}?", {"Unity of command": "a technician gets different orders from two bosses", "Division of work": "each clerk does all jobs and no one becomes good at any", "Unity of direction": "two teams with the same goal follow two different plans", "Scalar chain": "nobody knows who reports to whom", "Equity": "a manager treats friends better than others", "Discipline": "workers ignore the agreed rules without any result", "Esprit de corps": "the boss divides the team so that they fight each other"}, "The principle is: {k}.")
c.cases(1, "Which view of management is this: {}?", {"Scientific management": "find the best method for each job by time study", "Behavioral view": "ask how people feel and work in groups", "Quantitative view": "use a linear program to plan the trucks", "Systems view": "see the company as inputs, a process, outputs and feedback", "Contingency view": "choose the style that fits the size and the situation", "Bureaucratic view": "run the office by rules and written records"}, "It is the {k}.")
c.cases(1, "Is this the thinking of Theory X, Y or Z: {}?", {"Theory X": "a boss watches everyone closely because people avoid work|a manager uses threats to get results", "Theory Y": "a manager gives freedom because people want to do well|staff set their own goals and control themselves", "Theory Z": "a company offers long careers and decides by consensus|workers stay for decades, and groups decide together"}, "It is {k}.", extra=("Theory W",))

c.module(2, "Management and its functions", "Functions of a manager", "Open management course notes", r"""
List the functions, levels, skills and roles of a manager
Tell efficiency from effectiveness
Follow the steps of a decision and use simple decision tools
""", r"""
Efficiency :: \eta=\frac{\text{output}}{\text{input}}\times100
Effectiveness :: E=\frac{\text{result}}{\text{goal}}\times100
Weighted score :: S=\sum w_i\,s_i
Expected value :: EV=\sum p_i\,x_i
Regret :: \text{regret}=\text{best of the state}-\text{payoff}
""", r"""
# 2.1 The four functions
!functions | The four functions of management form a loop. | 460
| Function | Question | Work
| Planning | Where do we go, and how? | goals, budgets, schedules
| Organizing | Who does what? | jobs, departments, resources
| Leading | How do people move? | motivation, communication
| Controlling | Are we on track? | measure, compare, correct
**Staffing** (finding and training people) is often shown as a fifth function or as a part of organizing.

# 2.2 Levels and skills
| Level | Examples | Work
| Top | president, CEO | strategy, long term
| Middle | plant manager, department head | turns the strategy into plans
| First line | supervisor, foreman | daily work of the workers
Robert Katz named three skills:
- **Technical skill:** knowledge of the work. Most needed at the **first line**.
- **Human skill:** work with people. Needed at **all** levels.
- **Conceptual skill:** see the whole picture. Most needed at the **top**.
!skills | Skills at each level. | 480

# 2.3 Roles (Mintzberg)
| Group | Roles
| Interpersonal | figurehead, leader, liaison
| Informational | monitor, disseminator, spokesperson
| Decisional | entrepreneur, disturbance handler, resource allocator, negotiator

# 2.4 Efficiency and effectiveness
**Efficiency** is doing things right (little waste). **Effectiveness** is doing the right things (reaching the goal).
@Efficiency
@Effectiveness

# 2.5 Making a decision
1. Define the problem.
2. Analyze the environment (limits and chances).
3. Find alternatives.
4. Evaluate them.
5. Choose.
6. Implement.
7. Check the result.
A **programmed** decision follows a rule for a common case. A **nonprogrammed** decision is for a new case.
A **symptom** is not the problem: late deliveries are a symptom, and an old machine may be the cause.
@Weighted score
where: w_i = weight of criterion i, all weights add to 1 ; s_i = score of the alternative
@Expected value
where: p_i = probability ; x_i = result
@Regret
ex: which supplier?
Weights: price 0.5, quality 0.3, delivery 0.2. Supplier A scores 8, 6, 9.
$ S_A&=0.5(8)+0.3(6)+0.2(9)=7.6
ans: 7.6

# 2.6 The environment
- **Internal:** owners, staff, culture, money.
- **External:** customers, suppliers, competitors, law, technology, economy.
A **SWOT** analysis has **S**trengths and **W**eaknesses (inside), **O**pportunities and **T**hreats (outside).

tip: Key ideas
- Plan, organize, lead, control.
- The higher the level, the more conceptual skill.
- Define the problem before you look for answers.

trap:
- Efficient does not always mean effective.
- Putting a new competitor under Weaknesses. It is a Threat.
""", r"""
Which are the four functions of management? :: Planning, organizing, leading, controlling :: Buying, making, selling, paying :: Hiring, firing, paying, training :: Design, test, build, ship :: The usual list.
Which function comes first? :: Planning :: Controlling :: Leading :: Organizing :: Goals first.
Which function compares results with the plan? :: Controlling :: Planning :: Organizing :: Leading :: Measure and correct.
Which function groups the jobs into departments? :: Organizing :: Leading :: Controlling :: Planning :: Who does what.
Which function motivates people? :: Leading :: Organizing :: Controlling :: Budgeting :: Also called directing.
Which skill is most needed by a top manager? :: Conceptual :: Technical :: Typing :: Drafting :: See the whole.
Which skill is most needed by a first-line supervisor? :: Technical :: Conceptual :: Political :: Financial :: Close to the work.
Which skill is needed equally at all levels? :: Human :: Technical :: Conceptual :: Mechanical :: Work with people.
Who named the technical, human and conceptual skills? :: Robert Katz :: Henri Fayol :: Henry Mintzberg :: Elton Mayo :: 1955.
Who described ten roles of managers? :: Henry Mintzberg :: Robert Katz :: Max Weber :: Frederick Taylor :: Three groups.
"Doing the right things" is :: effectiveness :: efficiency :: economy :: activity :: Peter Drucker.
"Doing things right" is :: efficiency :: effectiveness :: strategy :: authority :: Little waste.
What is the first step of a decision? :: Define the problem :: List the alternatives :: Choose :: Implement :: Know the problem first.
What is the last step of a decision? :: Check the result :: Choose :: Implement :: Define the problem :: Feedback.
A decision by a fixed rule for a common case is :: programmed :: nonprogrammed :: strategic :: random :: Such as reordering paper.
Entering a new market is a decision that is :: nonprogrammed :: programmed :: routine :: automatic :: New and unique.
A supervisor of a production line is a :: first-line manager :: middle manager :: top manager :: staff adviser :: Directs the workers.
A plant manager is usually a :: middle manager :: top manager :: first-line manager :: rank-and-file worker :: Between the top and the line.
In SWOT, strengths and weaknesses are :: inside the company :: outside the company :: in the future only :: in the law :: Internal.
In SWOT, a new law that helps your product is :: an opportunity :: a strength :: a weakness :: a threat :: Outside and helpful.
Which one is part of the external environment? :: Competitors :: Company culture :: Own staff :: Own machines :: Outside.
When the manager cuts a ribbon at an opening, the role is :: figurehead :: monitor :: negotiator :: resource allocator :: Interpersonal.
When the manager decides who gets the budget, the role is :: resource allocator :: spokesperson :: liaison :: monitor :: Decisional.
What is a symptom? :: A sign of the problem :: The cause of the problem :: The best alternative :: The final choice :: Look deeper.
Satisficing means that a manager takes :: the first choice that is good enough :: the best of all choices :: no choice :: the cheapest choice always :: Herbert Simon.
Which one is a resource of a manager? :: Time :: Weather :: Luck :: The competitor :: People, money, machines, materials, time.
""")
@c.t(2)
def effe(r):
    g, a, I_ = r.choice([500, 800, 1000, 1200, 2000]), r.choice([.75, .8, .9, .95, 1.05, 1.1, 1.2]), r.choice([1.25, 1.4, 1.6, 2]); q = round(g * a); h = round(q * I_ / 10); k = r.random() < .5; s = r.choice([60, 70, 75, 80, 85]); return N(r"The goal is ‹cm(g)› units, and the team makes ‹cm(q)›. Find its effectiveness.", q / g * 100, [g / q * 100, abs(q - g) / g * 100, q / g * 50], r"\%", r"\(\frac{‹q›}{‹g›}\times100\). The answer is ‹ANS›.") if k else N(r"A process uses ‹h› kg of material, and ‹round(h*s/100,2)› kg ends in good products. Find its material efficiency.", round(h * s / 100, 2) / h * 100, [100 - s, 100 / s * 100 / 2, s / 2], r"\%", r"\(\frac{‹round(h*s/100,2)›}{‹h›}\times100\). The answer is ‹ANS›.")
@c.t(2)
def wsc(r):
    W = r.choice([[.5, .3, .2], [.4, .4, .2], [.6, .3, .1], [.4, .35, .25]]); P = [[r.randint(4, 10) for _ in range(3)] for _ in range(3)]; S = [sum(w * s for w, s in zip(W, p)) for p in P]; b = max(range(3), key=lambda i: S[i]); assert sorted(S)[-1] - sorted(S)[-2] > .15; k = r.random() < .5; T = "; ".join(f"{'ABC'[i]}: {', '.join(map(str, P[i]))}" for i in range(3)); e = "+".join(f"{w:g}({s})" for w, s in zip(W, P[0])); g = "ABC"[b]; ot = [x for x in "ABC" if x != g]; q_ = r"Weights: price ‹W[0]›, quality ‹W[1]›, service ‹W[2]›. Scores of the suppliers in this order: ‹T›. "; return N(q_ + r"Find the weighted score of A.", S[0], [sum(P[0]) / 3, sum(P[0]), max(P[0]), W[0] * P[0][0] + W[1] * P[0][1]], "", r"\(‹e›\). The answer is ‹ANS›.") if k else Mc(q_ + r"Which supplier is best?", ["‹g›", "‹ot[0]›", "‹ot[1]›", "All have the same score"], r"The scores are A: ‹S[0]›; B: ‹S[1]›; C: ‹S[2]›. The largest one is best.")
@c.t(2)
def evd(r):
    p = r.choice([.3, .4, .6, .7]); a, b = r.choice([200, 300, 400, 500]), -r.choice([50, 80, 100, 120]); s = r.choice([60, 90, 110, 150]); v = p * a + (1 - p) * b; assert abs(v - s) > 8; g = v > s; return Mc(r"Project X earns ₱‹cm(round((a)*1000))› with probability ‹p› and loses ₱‹cm(round((-b)*1000))› otherwise. Project Y earns ₱‹cm(round((s)*1000))› for sure. Which one has the higher expected value?", ["‹'X' if g else 'Y'›, by ₱‹f'{abs(v-s):.0f}'›,000", "‹'Y' if g else 'X'›, by ₱‹f'{abs(v-s):.0f}'›,000", "‹'X' if g else 'Y'›, by ₱‹f'{abs(a-s):.0f}'›,000", "They are equal"], r"\(EV_X=‹p›(‹a›)-‹round(1-p,2)›(‹-b›)=‹v›\), in thousands. Y gives ‹s› thousand.")
@c.t(2)
def rgt(r):
    M = [[r.randrange(-40, 200, 10) for _ in range(3)] for _ in range(3)]; B = [max(M[i][j] for i in range(3)) for j in range(3)]; R = [max(B[j] - M[i][j] for j in range(3)) for i in range(3)]; b = min(range(3), key=lambda i: R[i]); assert sorted(R)[0] < sorted(R)[1]; g = "ABC"[b]; ot = [x for x in "ABC" if x != g]; T = "; ".join(f"{'ABC'[i]}: {', '.join(str(x).replace('-', '−') for x in M[i])}" for i in range(3)); return Mc(r"Payoffs in thousand pesos for a weak, normal and strong market. ‹T›. Which choice has the smallest maximum regret?", ["‹g›", "‹ot[0]›", "‹ot[1]›", "None of them"], r"The best payoffs of the three markets are ‹B[0]›, ‹B[1]› and ‹B[2]›. The largest regrets are A: ‹R[0]›; B: ‹R[1]›; C: ‹R[2]›.")
c.cases(2, "Which function of management is this: {}?", {"Planning": "the head sets the sales goal for next year|the team makes a schedule for a new product", "Organizing": "a manager divides the work into three departments|the head assigns tools and duties to each team", "Leading": "a supervisor encourages a tired team|the manager explains the vision and listens to ideas", "Controlling": "a manager compares the cost with the budget|the supervisor checks the defect rate and corrects the process", "Staffing": "the company interviews and trains new engineers"}, "It is {k}.")
c.cases(2, "Which role of a manager (Mintzberg) is this: {}?", {"Figurehead": "the president signs a certificate at a ceremony", "Liaison": "the head builds contacts with other departments", "Monitor": "the manager reads reports and trade news", "Spokesperson": "the manager speaks to the press for the company", "Entrepreneur": "the manager starts a project to improve the process", "Disturbance handler": "the manager solves a sudden strike", "Resource allocator": "the manager decides which team gets the new machine", "Negotiator": "the manager settles a contract with a supplier"}, "The role is: {k}.")
c.cases(2, "Where does this belong in a SWOT analysis of your company: {}?", {"Strength": "your engineers have a patent|you own a modern factory", "Weakness": "your machines are old|you have too little cash", "Opportunity": "a new law favors your kind of product|a new market opens in another region", "Threat": "a large competitor enters your market|the price of your raw material is expected to double"}, "It is: {k}.")
c.cases(2, "Which skill does this need most: {}?", {"Technical skill": "a supervisor shows how to solder a board|a foreman sets a machine", "Human skill": "a manager calms two angry team members|a head motivates a new group", "Conceptual skill": "a president sees how a new technology changes the whole company|a CEO joins three businesses into one strategy"}, "It is: {k}.", extra=("Manual skill",))

c.module(3, "Planning", "Planning", "Open management and operations course notes", r"""
Tell the kinds of plans and the steps of planning
Write SMART objectives
Forecast demand with simple methods
Find the critical path and the PERT time of a project
""", r"""
Moving average :: F_{t+1}=\frac{D_t+D_{t-1}+\dots+D_{t-n+1}}{n}
Exponential smoothing :: F_{t+1}=F_t+\alpha\,(D_t-F_t)
Mean absolute deviation :: MAD=\frac{\sum|D-F|}{n}
PERT expected time :: t_e=\frac{a+4m+b}{6}
PERT variance :: \sigma^2=\left(\frac{b-a}{6}\right)^2
Project duration :: T=\text{length of the longest path}
Slack :: S=LS-ES=LF-EF
Crash cost for one day :: C=\frac{\text{crash cost}-\text{normal cost}}{\text{normal time}-\text{crash time}}
""", r"""
# 3.1 What is planning?
**Planning** sets the goals and chooses the way to reach them. It reduces risk, gives direction and makes control possible.
| Plan | Made by | Time
| Strategic | top | 3 to 10 years
| Tactical (intermediate) | middle | 6 months to 2 years
| Operational | first line | days to 1 year
**Standing plans** are used again and again: **policy** (guide for thinking), **procedure** (steps), **rule** (no choice). **Single-use plans** are for one time: **program**, **project**, **budget**.
A **contingency plan** answers "what if it goes wrong?"

# 3.2 Steps of planning
1. Set the goals.
2. Look at the present state and the environment (SWOT).
3. Make assumptions and a forecast.
4. Find and compare the ways.
5. Choose and write the plan, with a budget.
6. Carry it out and follow up.
Good objectives are **SMART**: specific, measurable, achievable, relevant, with a time limit.
**Vision** is what the company wants to become. **Mission** is why it exists and what it does now.
**Management by objectives** (MBO, Peter Drucker): boss and staff set the goals **together** and check them later.

# 3.3 Strategy
- **Porter's generic strategies:** cost leadership, differentiation, focus.
- **BCG matrix:** star, cash cow, question mark, dog.
!bcg | BCG matrix: market growth and market share. | 420

# 3.4 Forecasting
**Qualitative:** opinion of experts (**Delphi**: many rounds, no names), market survey. **Quantitative:** past data.
@Moving average
@Exponential smoothing
where: F_t = old forecast ; D_t = real demand ; \alpha = smoothing constant between 0 and 1
A large α follows the newest data fast. A small α gives a smooth line.
@Mean absolute deviation
ex: next month
The forecast was 200 and the demand 230, with α = 0.3.
$ F&=200+0.3(230-200)=209
ans: 209 units

# 3.5 Projects: CPM and PERT
The **critical path** is the **longest** path. Any delay on it delays the project. Its activities have zero slack.
@Project duration
@Slack
where: ES,\ EF = earliest start and finish ; LS,\ LF = latest start and finish
!cpm | Network with the critical path A–C–E–F in red (days). | 540
**CPM** uses one known time for each activity. **PERT** uses three estimates:
@PERT expected time
where: a = optimistic time ; m = most likely time ; b = pessimistic time
@PERT variance
Add the variances of the **critical** activities to get the variance of the project.
@Crash cost for one day
To save time cheaply, crash the **critical** activity with the lowest cost for one day.

tip: Key ideas
- Longest path = shortest possible project time.
- Policy guides, procedure gives steps, rule allows no choice.
- MBO: goals set together.

trap:
- Taking the shortest path as critical.
- Adding standard deviations. Add variances, then take the root.
- Crashing an activity that is not critical.
""", r"""
Which plan is made by top managers for many years? :: Strategic :: Operational :: Tactical :: Weekly schedule :: Long term.
A plan for the work of this week is :: operational :: strategic :: a vision :: a mission :: Short term.
A guide for thinking in common cases is a :: policy :: rule :: project :: budget :: It leaves some choice.
"No smoking in the warehouse" is a :: rule :: policy :: program :: strategy :: No choice.
The exact steps to follow for a purchase form a :: procedure :: vision :: mission :: forecast :: Standing plan.
A plan in numbers, usually in pesos, is a :: budget :: policy :: rule :: mission :: Single-use plan.
What does the M in SMART mean? :: Measurable :: Modern :: Manual :: Maximum :: With a number.
Which objective is SMART? :: Cut defects from 4% to 2% by June 30 :: Be the best :: Improve quality soon :: Work harder :: Number and date.
What does a mission say? :: Why the company exists :: The price of the product :: The phone numbers of staff :: The weather risks :: Its purpose.
In MBO, who sets the goals? :: Boss and staff together :: The boss alone :: An outside auditor :: The customers :: Peter Drucker.
Which forecasting method asks experts in many rounds without names? :: Delphi :: Moving average :: Regression :: Exponential smoothing :: No one is influenced.
A large α in exponential smoothing makes the forecast :: follow the new data faster :: ignore the new data :: always equal to zero :: the same as the average of all years :: More weight on the last value.
The critical path is the :: longest path :: shortest path :: cheapest path :: path with the most people :: It sets the project time.
An activity on the critical path has a slack of :: zero :: one day :: the project time :: a negative cost :: No delay possible.
If a critical activity is late by 2 days, the project :: is late by 2 days :: is not late :: ends earlier :: costs nothing more :: No slack.
How many time estimates does PERT use? :: 3 :: 1 :: 2 :: 6 :: a, m, b.
Which method uses one known time for each activity? :: CPM :: PERT :: Delphi :: MBO :: Critical path method.
To make a project shorter, crash :: a critical activity :: any activity :: the activity with the most slack :: the last activity always :: Lowest cost for one day first.
In the BCG matrix, a high share in a slow market is a :: cash cow :: star :: question mark :: dog :: It gives cash.
In the BCG matrix, a high share in a fast market is a :: star :: dog :: cash cow :: question mark :: Needs and gives cash.
Which one is a generic strategy of Porter? :: Differentiation :: Liquidation :: Delegation :: Forecasting :: Also cost leadership and focus.
What is a contingency plan for? :: When things go wrong :: The daily routine :: The yearly party :: The normal case :: Plan B.
Why must planning come before control? :: Control needs a standard to compare with :: Control is not needed :: Plans never change :: The law says so :: Plan gives the standard.
A plan used only once, such as for one building, is a :: single-use plan :: standing plan :: policy :: rule :: Project.
What does the vision describe? :: What the company wants to become :: The daily tasks :: Last year's sales :: The tax forms :: Future.
Which plans do middle managers make? :: Tactical :: Strategic :: Only budgets of one day :: None :: Between the two.
""")
@c.t(3)
def ma(r):
    b = r.choice([100, 200, 400, 600]); D = [b + r.randrange(-40, 60, 5) for _ in range(5)]; n_ = r.choice([3, 4]); v = sum(D[-n_:]) / n_; T = ", ".join(map(str, D)); e = "+".join(map(str, D[-n_:])); k = r.random() < .6; W = [.2, .3, .5]; w_ = sum(a * x for a, x in zip(W, D[-3:])); return N(r"The demand of the last five months was ‹T› units. Find the forecast for the next month with a moving average of ‹n_› months.", v, [sum(D) / 5 + 9, sum(D[:n_]) / n_ - 21, D[-1] * 1.09, v * 1.2], "units", r"\(\frac{‹e›}{‹n_›}\) units. The answer is ‹ANS›.") if k else N(r"The demand of the last three months was ‹D[2]›, ‹D[3]› and ‹D[4]› units. The weights are 0.2, 0.3 and 0.5, with the largest for the newest month. Find the forecast.", w_, [w_ * .9, w_ * 1.11, w_ * 1.25], "units", r"\(0.2(‹D[2]›)+0.3(‹D[3]›)+0.5(‹D[4]›)\) units. The answer is ‹ANS›.")
@c.t(3)
def expsm(r):
    F_, d_, a = r.choice([200, 300, 450, 500, 800]), r.choice([-60, -40, 40, 50, 80, 100]), r.choice([.1, .2, .3, .4]); D = F_ + d_; v = F_ + a * d_; return I(r"The forecast for May was ‹F_› units, and the real demand was ‹D›. Find the forecast for June with exponential smoothing and α = ‹a›.", round(v), [round(F_ - a * d_), round(D + a * d_), round(F_ + (1 - a) * d_), round((F_ + D) / 2) + 1], "units", r"\(‹F_›+‹a›(‹D›-‹F_›)\). The answer is ‹ANS›.")
@c.t(3)
def mad(r):
    E = [r.choice([-12, -10, -8, -5, 4, 6, 9, 10, 14, 15]) for _ in range(4)]; F_ = [r.randrange(100, 160, 5) for _ in range(4)]; D = [a + b for a, b in zip(F_, E)]; v = sum(map(abs, E)) / 4; TF, TD = ", ".join(map(str, F_)), ", ".join(map(str, D)); e = "+".join(str(abs(x)) for x in E); return N(r"The forecasts were ‹TF› units, and the demands ‹TD› units. Find the mean absolute deviation.", v, [abs(sum(E)) / 4 or v * 2, sum(map(abs, E)), sum(x * x for x in E) / 4], "units", r"\(\frac{‹e›}{4}\) units. The answer is ‹ANS›.")
def net(r): return [r.randint(2, 9) for _ in range(6)]
@c.t(3)
def cpm(r):
    A, B, C, D, E, F_ = net(r); p, q = A + B + D + F_, A + C + E + F_; assert p != q; T = max(p, q); s = abs(p - q); k = r.random() < .6; o = "B" if p < q else "C"; Q_ = r"Times in days: A ‹A›, B ‹B›, C ‹C›, D ‹D›, E ‹E›, F ‹F_›. B and C follow A, D follows B, E follows C, and F follows D and E. "; return I(Q_ + "Find the project duration.", T, [min(p, q), A + B + C + D + E + F_, T - F_, T - A], "days", r"\[\begin{gathered}ABDF=‹p›\\[3pt] ACEF=‹q›\end{gathered}\] The longest path gives ‹ANS›.") if k else I(Q_ + "Find the slack of activity ‹o›.", s, [0, s + F_, min(p, q), T], "days", r"\[\begin{gathered}ABDF=‹p›\\[3pt] ACEF=‹q›\end{gathered}\] Activity ‹o› is on the shorter path. The difference is ‹ANS›.")
@c.t(3)
def prt(r):
    a = r.randint(2, 10); m = a + r.randint(1, 5); b = m + r.randint(3, 11); k = r.random() < .6; return N(r"An activity takes ‹a› days at best, ‹m› days most likely and ‹b› days at worst. Find its PERT expected time.", (a + 4 * m + b) / 6, [(a + m + b) / 3, m, (a + b) / 2, (a + 4 * m + b) / 5], "days", r"\(\frac{‹a›+4(‹m›)+‹b›}{6}\) days. The answer is ‹ANS›.") if k else N(r"An activity takes ‹a› days at best, ‹m› days most likely and ‹b› days at worst. Find the variance of its time.", ((b - a) / 6) ** 2, [(b - a) / 6, (b - a) ** 2, ((b + a) / 6) ** 2], "days^2", r"\(\left(\frac{‹b›-‹a›}{6}\right)^2\) days². The answer is ‹ANS›.")
@c.t(3)
def crash(r):
    n_, d_ = r.randint(8, 16), r.randint(2, 4); a = r.choice([20, 30, 40, 60]); s = r.choice([1.5, 2, 2.5, 3, 4]); return Pm(r"An activity takes ‹n_› days for ₱‹cm(round((a)*1000))›, or ‹n_-d_› days for ₱‹f'{a+s*d_:g}'›,000. Find the crash cost for one day.", s * 1000, [(a + s * d_) * 1000 / (n_ - d_), a * 1000 / n_, s * d_ * 1000], r"\(\frac{‹gr((a+s*d_)*1000)›-‹gr(a*1000)›}{‹n_›-‹n_-d_›}\). The answer is ‹ANS›.")
c.cases(3, "What kind of plan is this: {}?", {"Policy": "\"We favor local suppliers when the quality is equal\"|\"We promote from inside the company when possible\"", "Rule": "\"Wear a helmet in this area at all times\"|\"No food in the clean room\"", "Procedure": "five steps to ask for a vacation leave|the steps to test each board before shipping", "Budget": "₱2,000,000 for training next year, by month", "Project": "build one new warehouse by December", "Strategy": "enter three new countries in ten years"}, "It is a {k}.")
c.cases(3, "Which part of the BCG matrix is this product: {}?", {"Star": "high market share in a fast-growing market", "Cash cow": "high market share in a market that hardly grows", "Question mark": "low market share in a fast-growing market", "Dog": "low market share in a market that hardly grows"}, "It is a {k}.")
c.cases(3, "Which strategy of Porter is this: {}?", {"Cost leadership": "a company makes very many simple phones at the lowest cost|a store runs with the lowest costs of all", "Differentiation": "a brand sells phones with a camera that no one else has|a company wins with special design and service", "Focus": "a company makes radios only for divers|a shop serves only wheelchair users"}, "It is {k}.", extra=("Vertical integration",))

c.module(4, "Organizing and staffing", "Organizing, staffing", "Open management course notes; Labor Code of the Philippines (overview)", r"""
Compare the types of organizational structure
Explain span of control, delegation and authority
Follow the steps of staffing
Compute relations, turnover and basic pay items
""", r"""
Relations of a manager (Graicunas) :: R=n\left(2^{\,n-1}+n-1\right)
People with a constant span :: N=1+s+s^2+\dots
Turnover rate :: TR=\frac{\text{people who left}}{\text{average number of staff}}\times100
Overtime on an ordinary day :: \text{hourly rate}\times1.25
Night shift differential :: \text{hourly rate}\times0.10\ \text{(10 PM to 6 AM)}
13th month pay :: \frac{\text{basic salary earned in the year}}{12}
Yield ratio :: Y=\frac{\text{number who pass}}{\text{number who enter}}\times100
""", r"""
# 4.1 Organizing
**Organizing** divides the work, groups it, gives authority, and coordinates.
**Formal organization** is on the chart. **Informal organization** grows from friendship and interests.
| Term | Meaning
| Authority | the **right** to decide and give orders
| Responsibility | the **duty** to do the task
| Accountability | you **answer** for the result
| Delegation | give a task with the authority for it
You can delegate authority, but you stay **accountable**.
- **Line authority:** boss over worker, direct.
- **Staff authority:** gives advice, such as the legal office.
- **Functional authority:** a staff office may give orders in its own field, such as safety.

# 4.2 Structures
| Structure | Groups by | Strong point | Weak point
| Functional | skill: production, sales | experts together | slow between departments
| Divisional | product, place or customer | fast, clear results | double work
| Matrix | function **and** project | shares experts | **two bosses**
| Network | outside partners | light, flexible | less control
| Team-based | teams across functions | quick, creative | needs trust
!structures | Functional and matrix structure. | 540

# 4.3 Span of control
The **span of control** is the number of people who report to one manager.
- **Wide span → flat** organization: few levels, cheap, quick.
- **Narrow span → tall** organization: many levels, close control, slow.
@People with a constant span
where: s = span
@Relations of a manager (Graicunas)
where: n = number of subordinates
**Centralization:** decisions at the top. **Decentralization:** decisions near the work.
ex: one more person
$ R_4&=4(2^3+3)=44
$ R_5&=5(2^4+4)=100
ans: from 4 to 5 people, the possible relations jump from 44 to 100

# 4.4 Staffing
!staffing | Steps of staffing. | 540
- **Job analysis** gives a **job description** (duties) and a **job specification** (needed person).
- **Recruitment** brings many applicants. **Selection** picks the right one.
- **Orientation** shows the company. **Training** is for the present job; **development** for future jobs.
- **Appraisal** checks the performance. It leads to a raise, training, a transfer, a promotion or a separation.
| Move | Meaning
| Promotion | higher rank and pay
| Transfer | same level, other place or job
| Demotion | lower rank
| Separation | the person leaves: resignation, retirement, layoff, dismissal
@Yield ratio
@Turnover rate

# 4.5 Pay in the Philippines (overview)
The normal day is **8 hours**. These are the usual minimum rules of the Labor Code and PD 851:
@Overtime on an ordinary day
@Night shift differential
@13th month pay
Work on a **regular holiday** is paid at 200% for the first 8 hours, on a **special day** or rest day at 130%. Dismissal needs a **just or authorized cause** and **due process** (notice and hearing). Rules can change, so check the DOLE handbook.
ex: overtime
The daily pay is ₱800 for 8 hours. You work 3 extra hours.
$ \text{Hourly rate}&=\frac{800}{8}=100
$ OT&=3(100)(1.25)=375
ans: ₱375

tip: Key ideas
- Matrix: two bosses.
- Delegate the task and the authority, keep the accountability.
- Description = the job. Specification = the person.

trap:
- Wide span mixed up with tall. Wide gives flat.
- Recruitment (attract) mixed up with selection (choose).
""", r"""
Which structure gives a worker two bosses? :: Matrix :: Functional :: Divisional :: Line :: Function and project.
Grouping by production, finance and marketing is a structure that is :: functional :: divisional :: matrix :: network :: By skill.
Grouping by product or region is a structure that is :: divisional :: functional :: matrix :: informal :: By result.
The right to give orders is :: authority :: responsibility :: accountability :: motivation :: Comes with the position.
The duty to do a task is :: responsibility :: authority :: power :: span :: Obligation.
What can a manager NOT give away by delegation? :: Accountability :: Tasks :: Authority :: Tools :: You still answer for it.
A wide span of control gives an organization that is :: flat :: tall :: matrix :: closed :: Few levels.
A narrow span of control gives an organization that is :: tall :: flat :: informal :: network :: Many levels.
The number of people who report to one manager is the :: span of control :: scalar chain :: turnover :: yield ratio :: Also span of management.
Friends who eat lunch together form :: an informal group :: a department :: a committee :: a formal group :: Not on the chart.
Authority to advise only is :: staff authority :: line authority :: total authority :: personal power :: Legal office.
Direct authority of a boss over a worker is :: line authority :: staff authority :: functional authority :: informal power :: Chain of command.
If most decisions are made at the top, the company is :: centralized :: decentralized :: flat :: informal :: Top decides.
Which document lists the duties of a job? :: Job description :: Job specification :: Payroll :: Appraisal form :: The job.
Which document lists the needed skills and degree? :: Job specification :: Job description :: Organization chart :: Contract of sale :: The person.
Bringing many applicants to the company is :: recruitment :: selection :: orientation :: appraisal :: Attract.
Picking the right applicant is :: selection :: recruitment :: development :: separation :: Choose.
The first days that show a new worker the company are the :: orientation :: appraisal :: separation :: recruitment :: Onboarding.
A move to the same level in another office is a :: transfer :: promotion :: demotion :: separation :: No higher rank.
What does an appraisal check? :: The performance of the worker :: The price of the machine :: The value of land only :: The age of the worker :: Feedback.
In the Philippines, the normal working day has at most :: 8 hours :: 6 hours :: 10 hours :: 12 hours :: Labor Code.
The minimum overtime pay on an ordinary day is the hourly rate plus :: 25% :: 10% :: 50% :: 100% :: Labor Code.
The night shift differential is at least :: 10% :: 25% :: 30% :: 50% :: 10 PM to 6 AM.
Work on a regular holiday (first 8 hours) is paid at :: 200% :: 130% :: 110% :: 150% :: Double pay.
What does due process in a dismissal need? :: Notice and a chance to be heard :: Only a text message :: A vote of the staff :: Nothing :: Two notices and a hearing.
Training is for the present job. What is for future jobs? :: Development :: Orientation :: Recruitment :: Payroll :: Long term.
""")
@c.t(4)
def grai(r): n_ = r.randint(3, 8); return I(r"A manager has ‹n_› subordinates. Find the number of possible relations by the Graicunas formula.", n_ * (2 ** (n_ - 1) + n_ - 1), [n_ * (n_ - 1) // 2, n_ * 2 ** (n_ - 1), n_ * (2 ** n_ + n_ - 1), n_ ** 2], "", r"\(‹n_›\left(2^{‹n_-1›}+‹n_-1›\right)\). The answer is ‹ANS›.")
@c.t(4)
def spn(r):
    s, L = r.choice([(3, 4), (4, 4), (5, 4), (4, 5), (3, 5), (6, 4), (8, 3), (10, 3), (5, 3), (7, 3), (2, 6), (6, 3)]); e = "+".join(["1", *[f"{s}" if i == 1 else f"{s}^{i}" for i in range(1, L)]]); return I(r"Each manager of a company has ‹s› direct subordinates. The company has ‹L› levels, with one president at the top. How many people work there?", sum(s ** i for i in range(L)), [s ** (L - 1), s * L, sum(s ** i for i in range(L + 1)), sum(s ** i for i in range(L - 1))], "people", r"\(‹e›\). The answer is ‹ANS›.")
@c.t(4)
def turn(r):
    a, b, l = r.choice([180, 200, 240, 300, 400]), r.choice([200, 220, 260, 320, 400]), r.choice([18, 24, 30, 42, 54]); v = l / ((a + b) / 2) * 100; return N(r"A company had ‹a› people in January and ‹b› in December. During the year, ‹l› people left. Find the turnover rate.", v, [l / a * 120, (b - a + l) / b * 100, l / (a + b) * 100], r"\%", r"The average is \(\frac{‹a›+‹b›}{2}=‹(a+b)/2›\) people. \(\frac{‹l›}{‹(a+b)/2›}\times100\). The answer is ‹ANS›.")
@c.t(4)
def ot(r):
    d_, h = r.choice([640, 720, 800, 960, 1200, 1600]), r.randint(1, 4); k = r.randint(0, 2); H = d_ / 8; return [Pm(r"The daily pay is ₱‹cm(d_)› for 8 hours. Find the overtime pay for ‹h› extra ‹'hour' if h == 1 else 'hours'› on an ordinary day (plus 25%).", H * h * 1.25, [H * h, H * h * .25, H * h * 1.3 * 1.1, d_ * 1.25], r"The hourly rate is \(\frac{‹d_›}{8}=‹H›\) pesos. \(‹h›(‹H›)(1.25)\). The answer is ‹ANS›."), Pm(r"The daily pay is ₱‹cm(d_)› for 8 hours. Find the total pay for one shift from 10 PM to 6 AM with a night shift differential of 10% (count 8 paid hours).", d_ * 1.1, [d_, d_ * .1, d_ * 1.25, d_ * 1.3], r"\(‹d_›(1.10)\). The answer is ‹ANS›."), Pm(r"The daily pay is ₱‹cm(d_)› for 8 hours. Find the pay for 8 hours of work on a ‹'regular holiday (200%)' if h % 2 else 'special day (130%)'›.", d_ * (2 if h % 2 else 1.3), [d_, d_ * (1.3 if h % 2 else 2), d_ * 1.25, d_ * (3 if h % 2 else .3)], r"\(‹d_›(‹2 if h % 2 else 1.3›)\). The answer is ‹ANS›.")][k]
@c.t(4)
def m13(r):
    s, m = r.choice([18, 21, 24, 30, 36, 45]) * 1000, r.choice([4, 6, 7, 8, 9, 10, 12]); return Pm(r"An engineer earns a basic salary of ₱‹cm(s)› a month and worked ‹m› months this year. Find the 13th month pay.", s * m / 12, [s if m < 12 else s * 2, s * m / 13, s * 12 / m / 2, s * m / 6], r"\(\frac{‹gr(s)›(‹m›)}{12}\). The answer is ‹ANS›.")
@c.t(4)
def yld(r):
    n_, a, b, x = r.choice([4, 5, 6, 8, 10, 12]), r.choice([20, 25, 40, 50]), r.choice([20, 25, 40, 50]), r.choice([50, 80]); v = math.ceil(n_ / (a * b * x / 1e6) - 1e-9); return I(r"You need ‹n_› new engineers. ‹a›% of the applicants pass the test, ‹b›% of these pass the interview, and ‹x›% of these accept the offer. How many applicants do you need?", v, [math.ceil(n_ / (a * b / 1e4) - 1e-9), n_ * 10 + 3, math.ceil(n_ / (a / 100)), round(v * 1.4)], "applicants", r"\(\frac{‹n_›}{‹a/100›(‹b/100›)(‹x/100›)}\), rounded up. The answer is ‹ANS›.")
c.cases(4, "Which structure is this: {}?", {"Functional": "a company has departments for production, finance and sales|all engineers sit in one engineering department", "Divisional": "a company has one unit for phones and one for radios, each with its own sales team|a company is split into Luzon, Visayas and Mindanao units", "Matrix": "an engineer reports to the engineering head and to a project manager", "Network": "a brand designs shoes, and partner companies make and ship them", "Team-based": "small teams with mixed skills run the whole company"}, "The structure is: {k}.")
c.cases(4, "Which step of staffing is this: {}?", {"Recruitment": "the company posts a job online|the company visits a university job fair", "Selection": "applicants take a test and an interview|the team checks references and picks one person", "Orientation": "a new worker tours the plant and learns the safety rules", "Training": "a technician learns to use the new oscilloscope", "Performance appraisal": "a boss rates the work of the year and talks about it", "Separation": "an engineer retires at 60|a worker resigns"}, "The step is: {k}.")
c.cases(4, "Which term fits: {}?", {"Authority": "a manager has the right to approve the purchase", "Accountability": "a head must answer to the president for a failed project", "Delegation": "a head gives an engineer a task and the right to sign for it", "Responsibility": "a technician has the duty to test each unit", "Decentralization": "branch managers decide on their own prices"}, "The term is {k}.")
