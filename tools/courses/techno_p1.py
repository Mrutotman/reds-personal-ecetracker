from techno_core import *

c.module(1, "Introduction, customers and value proposition", "Customers and value", "Open entrepreneurship course notes", r"""
Say what a technopreneur does
Tell invention from innovation
Write a value proposition for one customer group
Measure a funnel and customer satisfaction
""", r"""
Technopreneurship :: \text{technology}+\text{entrepreneurship}
Value for the customer :: V=\text{benefits}-\text{costs}
Conversion rate :: CR=\frac{\text{people who act}}{\text{people who enter}}\times100
Net promoter score :: NPS=\%\,\text{promoters}-\%\,\text{detractors}
Customers from a funnel :: N=\text{visitors}\times r_1\times r_2\times\dots
""", r"""
# 1.1 The technopreneur
An **entrepreneur** starts and runs a business and takes the risk. A **technopreneur** does this with a new technology.
@Technopreneurship
| Term | Meaning
| Invention | a **new idea** that works
| Innovation | a new idea that is **used** and gives value
| Incremental innovation | a small improvement, such as a better battery
| Disruptive innovation | starts simple and cheap, later takes over the market
| Startup | a young company that searches for a business that can grow fast
| Small business | a company with a known way to earn, such as a bakery
Good technopreneurs see problems, learn fast, accept risk that they have studied, and do not give up after a failure.

# 1.2 Find a real problem
Do not start with the technology. Start with a **problem** that many people have, often, and that hurts.
!design | Design thinking: go back when a test fails. | 540
1. **Empathize:** talk to users and watch them.
2. **Define** the problem in one sentence.
3. **Ideate:** many ideas, no criticism yet.
4. **Prototype:** make a cheap version.
5. **Test** it with real users.
Good questions ask about the **past**: "When did this happen last? What did you do?" Do not ask "Would you buy it?", because people say yes to be kind.

# 1.3 Customers
| Role | Example: a robot for a school
| User | the student who uses it
| Buyer (payer) | the school that pays
| Influencer | the teacher who recommends it
| Decision maker | the principal
A **persona** is a short picture of a typical customer: name, age, job, goals, pains.
!adoption | Who adopts a new technology, and when. | 520
**The chasm** is the gap between early adopters and the early majority. Many startups fail here.

# 1.4 Value proposition
!canvas | Value proposition canvas. | 520
| Customer side | Product side
| **Jobs:** what they want to do | **Products and services**
| **Pains:** what goes wrong | **Pain relievers**
| **Gains:** what they hope for | **Gain creators**
A simple form: "For **(customer)** who **(problem)**, our **(product)** gives **(benefit)**. Unlike **(other choice)**, it **(difference)**."
@Value for the customer
**Costs** are more than the price: also time, effort and risk. A **feature** is what the product has ("5000 mAh battery"). A **benefit** is what the user gets ("two days without a charger").
**Product–market fit** means that the product meets a strong need in a good market.

# 1.5 Measure it
@Conversion rate
@Customers from a funnel
where: r_1,\ r_2 = conversion rate of each step, as a decimal
@Net promoter score
People answer from 0 to 10: "Would you recommend us?" **Promoters** give 9–10, **passives** 7–8, **detractors** 0–6.
ex: score of a new app
200 answers: 110 promoters, 50 passives, 40 detractors.
$ NPS&=\frac{110}{200}\times100-\frac{40}{200}\times100
$ &=55-20=35
ans: 35

tip: Key ideas
- Innovation = idea + use.
- The user and the payer can be two people.
- Sell the benefit, not the feature.

trap:
- Counting passives as promoters.
- Asking friends "Do you like my idea?"
- A solution that looks for a problem.
""", r"""
What is technopreneurship? :: Building a business on new technology :: Repairing old computers :: Studying economics only :: Working for a large company :: Technology + entrepreneurship.
What is the difference between invention and innovation? :: Innovation is used and gives value :: Invention needs a store :: Innovation is always software :: They are the same :: An idea in use.
A simple, cheap product that later takes over the market is an innovation that is :: disruptive :: incremental :: legal :: seasonal :: From below.
A phone with a slightly better camera is an innovation that is :: incremental :: disruptive :: radical :: social :: Small step.
What should a startup look for first? :: A real problem of many people :: An office :: A logo :: A large loan :: Problem before solution.
What is the first step of design thinking? :: Empathize :: Prototype :: Test :: Ideate :: Know the users.
In which step do you make a cheap version? :: Prototype :: Define :: Empathize :: Ideate :: Then test.
Which interview question is best? :: "When did you last have this problem?" :: "Do you like my idea?" :: "Would you buy it, please?" :: "Is it not great?" :: Ask about the past.
The person who pays for a school robot is the :: buyer :: user :: influencer :: supplier :: Often not the user.
A short picture of a typical customer is a :: persona :: patent :: pitch :: pivot :: Name, job, goals, pains.
Which group buys a new technology first? :: Innovators :: Early majority :: Late majority :: Laggards :: About 2.5%.
Where is the "chasm"? :: Between early adopters and the early majority :: Between innovators and laggards :: After the laggards :: Before the invention :: Geoffrey Moore.
In the value proposition canvas, pain relievers answer the :: pains of the customer :: products of a rival :: costs of the company :: laws of the country :: Match them.
Which one is a benefit? :: You save one hour a day :: 8 GB of memory :: Bluetooth 5 :: A steel case :: What the user gets.
Which one is a feature? :: A 5000 mAh battery :: Less stress :: More free time :: Lower bills :: What the product has.
What is a value proposition? :: The reason why a customer should choose you :: The price of the company :: The salary of the founder :: A list of all parts :: Clear benefit.
Customer costs include :: price, time, effort and risk :: only the price :: only the tax :: only the delivery :: Value = benefits − costs.
Product–market fit means :: the product meets a strong need of a market :: the box fits the shelf :: the price is the lowest :: the patent is granted :: Marc Andreessen.
In the net promoter score, a person who answers 8 is :: passive :: a promoter :: a detractor :: not counted in the total :: 7 and 8.
In the net promoter score, who are the detractors? :: 0 to 6 :: 0 to 3 :: 7 to 8 :: 9 to 10 :: Not happy.
What is the range of the net promoter score? :: −100 to 100 :: 0 to 10 :: 0 to 100 :: 1 to 5 :: All detractors to all promoters.
What makes a startup different from a small shop? :: It searches for a way to grow fast :: It has no customers :: It never earns :: It has no owner :: Scalable.
Watching users at work is useful because people :: do not always say what they do :: always lie :: do not like to talk :: have no problems :: See the real behavior.
What do you do in the "define" step? :: Write the problem in one sentence :: Sell the product :: Build the factory :: Register the name :: Clear problem.
Which one is a job of the customer? :: Get to work on time :: Your profit :: Your code :: Your office rent :: What they try to do.
A failure in testing means that you should :: learn and change the idea :: stop talking to users :: hide the result :: spend more on ads :: Loop back.
""")
@c.t(1)
def nps(r):
    T = r.choice([50, 80, 100, 200, 250, 400]); a = r.choice([40, 45, 50, 55, 60, 65]); b = r.choice([10, 15, 20, 25, 30]); assert T * a % 100 == 0 and T * b % 100 == 0; P, D = T * a // 100, T * b // 100; W = T - P - D; return N(r"‹T› customers answer a survey: ‹P› promoters, ‹W› passives and ‹D› detractors. Find the net promoter score.", a - b, [a, 100 * (P + W) / T, (P - D) if P - D != a - b else a + b, 100 - a - b], "", r"\(\frac{‹P›-‹D›}{‹T›}\times100\). The answer is ‹ANS›.")
@c.t(1)
def fun(r):
    V, a, b, d_ = r.choice([2000, 5000, 8000, 10000, 20000]), r.choice([10, 20, 25, 30]), r.choice([10, 20, 40, 50]), r.choice([20, 25, 50]); k = r.random() < .6; v = V * a * b * d_ / 1e6; assert v == int(v); return I(r"‹cm(V)› people visit a site. ‹a›% sign up, ‹b›% of these try the product, and ‹d_›% of these pay. How many paying customers are there?", int(v), [V * a * b // 10000, V * (a + b + d_) // 300, int(v * 2.5), V * d_ // 100], "customers", r"\(‹V›(‹a/100›)(‹b/100›)(‹d_/100›)\). The answer is ‹ANS›.") if k else I(r"You need ‹int(v)› paying customers. ‹a›% of the visitors sign up, ‹b›% of these try the product, and ‹d_›% of these pay. How many visitors do you need?", V, [V // 2, int(v * 100 / d_), V * 2, int(v * 100 / a)], "visitors", r"\(\frac{‹int(v)›}{‹a/100›(‹b/100›)(‹d_/100›)}\). The answer is ‹ANS›.")
@c.t(1)
def conv(r):
    V, p = r.choice([400, 800, 1200, 2500, 5000]), r.choice([1.5, 2, 2.5, 3, 4, 6]); s = r.choice([1.25, 1.5, 2]); n_ = V * p / 100; assert n_ == int(n_); k = r.random() < .5; return N(r"‹cm(V)› people see an ad, and ‹int(n_)› of them buy. Find the conversion rate.", p, [100 / p, p * 10, 100 - p], r"\%", r"\(\frac{‹int(n_)›}{‹V›}\times100\). The answer is ‹ANS›.") if k else N(r"A page has ‹cm(V)› visitors a month and a conversion rate of ‹p›%. A new page brings ‹round(p*s,3)›%. How many more buyers come each month?", n_ * (s - 1), [n_ * s, n_, n_ * (s - 1) / 2], "buyers", r"\(‹V›(‹round(p*s/100,5)›-‹p/100›)\). The answer is ‹ANS›.")
@c.t(1)
def val(r): b, p, h, t = r.choice([3000, 4500, 6000, 8000]), r.choice([1200, 1500, 2000, 2500]), r.choice([2, 3, 4, 5]), r.choice([100, 150, 200]); return Pm(r"A device saves a farmer ₱‹cm(b)›. It costs ₱‹cm(p)›, and he needs ‹h› hours to learn it. One hour is worth ₱‹t› to him. Find the value for the customer.", b - p - h * t, [b - p, b - p + h * t, p + h * t, b], r"\(‹b›-‹p›-‹h›(‹t›)\). The answer is ‹ANS›.")
c.cases(1, "Which step of design thinking is this: {}?", {"Empathize": "you spend a day with jeepney drivers and watch|you listen to nurses about their night shift", "Define": "you write: \"Drivers do not know which stops are full\"|you choose one problem from your notes", "Ideate": "the team writes 40 ideas on paper in 20 minutes", "Prototype": "you build a paper model of the app screens|you make a cardboard version of the box", "Test": "five users try the model while you take notes"}, "The step is: {k}.")
c.cases(1, "Which adopter group is this: {}?", {"Innovators": "they buy the first model because they love new technology", "Early adopters": "leaders who see the benefit early and tell others", "Early majority": "careful people who buy after they see proof", "Late majority": "people who buy only when most others have it", "Laggards": "people who change only when the old product is gone"}, "The group is: {k}.")
c.cases(1, "Which role is this in the purchase of a hospital monitor: {}?", {"User": "the nurse who reads the screen each hour", "Buyer": "the purchasing office that pays the bill", "Influencer": "the doctor who recommends a brand", "Decision maker": "the director who gives the final yes"}, "The role is: {k}.")
c.cases(1, "Where does this belong in the value proposition canvas of an app for commuters: {}?", {"Customer job": "get to work on time", "Pain": "long lines without information|to be late and lose pay", "Gain": "to arrive relaxed, with a seat", "Pain reliever": "shows the waiting time at each stop", "Product": "a phone app with a map"}, "It is a: {k}.")

c.module(2, "Ethics, social responsibility and globalization", "Ethics, CSR, global", "Open entrepreneurship course notes; RA 10173, RA 7394 (overview)", r"""
Use ethical tests in a business case
Explain corporate social responsibility and stakeholders
Compare the ways to enter a foreign market
Compute landed cost and social return
""", r"""
Social return on investment :: SROI=\frac{\text{social value created}}{\text{money invested}}
Landed cost :: LC=(\text{price}+\text{freight}+\text{insurance})(1+\text{duty})(1+VAT)
Price in another currency :: P_2=P_1\times\text{exchange rate}
Triple bottom line :: \text{people}+\text{planet}+\text{profit}
""", r"""
# 2.1 Ethics
**Law** says what you **must** do. **Ethics** says what you **should** do. An action can be legal and still be wrong.
| View | Question
| Utility | Which choice brings the most good for the most people?
| Rights | Does it respect the rights of each person?
| Justice | Is it fair?
| Virtue | What would an honest person do?
| Common good | Does it help the community?
Quick tests:
- **Front page test:** would you be fine to see it in the news?
- **Mirror test:** can you look at yourself after it?
- **Reversal test:** would you accept it if you were the other side?

# 2.2 Common problems in a startup
- **Conflict of interest:** you buy from a company of your brother without telling the partners.
- **False claims:** a video shows a feature that does not exist.
- **Data:** you collect more data than you need. The **Data Privacy Act** (RA 10173) asks for consent, a clear purpose and security.
- **Bribery**, tax evasion, copied software.
- **Whistleblower:** a person who reports wrong acts. Protect this person.
A **code of ethics** helps only if the leaders follow it.

# 2.3 Social responsibility
**CSR** means that the company cares for people and nature, not only for profit.
!csr | Pyramid of social responsibility (Carroll). | 460
@Triple bottom line
**Stakeholders** are all who are touched by the company: customers, workers, suppliers, community, government, investors. **Shareholders** are only the owners.
A **social enterprise** has a social goal **and** earns money to stay alive.
@Social return on investment
ex: a digital class
A class costs ₱200,000 and raises the income of its students by ₱700,000.
$ SROI&=\frac{700\,000}{200\,000}=3.5
ans: ₱3.50 of social value for each peso

# 2.4 Globalization
**Globalization** joins markets, people, money and ideas over the world.
| Good side | Risk
| larger market | stronger rivals
| cheaper parts | long supply chains can break
| new skills and partners | exchange rate, politics, culture
!entry | Ways to enter a foreign market. | 520
| Way | Meaning
| Exporting | make here, sell there
| Licensing | another firm pays a royalty to use your technology
| Franchising | another firm uses your brand and system
| Joint venture | two firms own a new company together
| Direct investment | your own factory or office there
**Outsourcing:** another company does the work. **Offshoring:** the work moves to another country.
A **born global** startup sells to many countries from the first years, such as an app.
**ASEAN** has a free trade area, so many goods move with low or no duty between its members.

# 2.5 Cost of an import
@Price in another currency
@Landed cost
VAT in the Philippines is 12%. The duty depends on the type of goods.
**Adapt** the product: language, plug, voltage (220 V, 60 Hz in the Philippines), color, law and way of payment.

tip: Key ideas
- Legal is the minimum, ethical is more.
- Stakeholders are more than shareholders.
- Export has the lowest risk and control, direct investment the highest.

trap:
- CSR as only a photo of tree planting.
- Duty and VAT simply added. The VAT is also on the duty.
- Franchising (brand and system) mixed up with licensing (technology).
""", r"""
What does ethics add to the law? :: What you should do :: What you must do :: What you can hide :: What costs least :: More than the minimum.
"Would I be fine to read this in the news?" is the :: front page test :: mirror test :: market test :: unit test :: Quick check.
The view that asks for the most good for the most people is :: utility :: justice :: rights :: virtue :: Utilitarian.
You buy from your brother's company and tell nobody. This is a :: conflict of interest :: joint venture :: franchise :: trade secret :: Tell the partners.
Which law protects personal data in the Philippines? :: RA 10173 :: RA 8293 :: RA 9003 :: RA 7394 :: Data Privacy Act of 2012.
What does good data practice ask for? :: Consent and a clear purpose :: As much data as possible :: Sale of the data :: No password :: Collect only what you need.
A worker who reports illegal acts of the company is a :: whistleblower :: shareholder :: freerider :: franchisee :: Protect this person.
Who are the stakeholders? :: All who are touched by the company :: Only the owners :: Only the bank :: Only the staff :: Customers, workers, community.
Which one is at the base of Carroll's pyramid? :: Economic: be profitable :: Legal: obey the law :: Ethical: be fair :: Philanthropic: give :: The company must survive.
Which one is at the top of Carroll's pyramid? :: Philanthropic: give to the community :: Economic: be profitable :: Legal: obey the law :: Ethical: be fair :: Desired.
What is the triple bottom line? :: People, planet, profit :: Price, place, product :: Plan, do, check :: Past, present, future :: Three results.
A company with a social goal that also earns money is a :: social enterprise :: charity only :: cartel :: holding company :: Mission and income.
Making goods here and selling them abroad is :: exporting :: franchising :: licensing :: offshoring :: Lowest risk.
A firm abroad pays a royalty to use your patent. This is :: licensing :: exporting :: franchising :: direct investment :: Technology.
A partner uses your brand and your whole system. This is :: franchising :: exporting :: crowdfunding :: outsourcing :: As with fast food.
Two firms create one new company together. This is a :: joint venture :: franchise :: license :: merger of banks :: Shared ownership.
Which way of entry gives the most control? :: Direct investment :: Licensing :: Exporting :: Franchising :: Also the most risk.
Moving the work to another country is :: offshoring :: reshoring :: insourcing :: benchmarking :: Location changes.
Giving a task to another company is :: outsourcing :: insourcing :: exporting :: dumping :: Such as payroll.
A startup that sells to many countries from the start is :: born global :: a sole branch :: a cartel :: a local monopoly :: Often software.
If the peso becomes weaker, imported parts become :: more expensive :: cheaper :: free of duty :: the same in pesos :: More pesos for a dollar.
If the peso becomes weaker, Philippine exports become :: cheaper for foreign buyers :: more expensive for foreign buyers :: illegal :: free of tax :: Good for exporters.
What is the usual VAT rate in the Philippines? :: 12% :: 5% :: 8% :: 25% :: Value-added tax.
Which change fits a product for the Philippine market? :: 220 V at 60 Hz :: 110 V at 50 Hz :: 400 V only :: No plug :: Adapt the design.
A video that shows a feature that does not exist is :: a false claim :: good marketing :: a trade secret :: a pivot :: Not ethical, and often illegal.
What makes a code of ethics work? :: Leaders who follow it :: A nice cover :: Many pages :: Keeping it secret :: Example from the top.
""")
@c.t(2)
def landed(r):
    p, f, d_ = r.choice([20, 50, 80, 100, 250]) * 1000, r.choice([2, 4, 5, 8]) * 1000, r.choice([0, 3, 5, 10, 15]); b = p + f; v = b * (1 + d_ / 100) * 1.12; return Pm(r"Imported parts cost ₱‹cm(p)›, with ₱‹cm(f)› for freight and insurance. The duty is ‹d_›%, and the VAT is 12% on the value with the duty. Find the landed cost.", v, [b * (1 + (d_ + 12) / 100) if d_ else b, b * (1 + d_ / 100) if d_ else p * 1.12, p * (1 + d_ / 100) * 1.12 * .9, b * 1.3], r"\((‹gr(p)›+‹gr(f)›)(‹1+d_/100›)(1.12)\). The answer is ‹ANS›.", gap=.003)
@c.t(2)
def fx(r):
    u, a, b, n_ = r.choice([12, 25, 40, 60, 85]), r.choice([54, 55, 56, 57]), r.choice([58, 59, 60, 61]), r.choice([100, 200, 500]); k = r.random() < .5; return Pm(r"A module costs US$‹u›. The rate is ₱‹a› for one dollar. Find the cost of ‹n_› modules in pesos.", u * a * n_, [u * n_, u * n_ / a * 100, u * a, a * n_], r"\(‹n_›(‹u›)(‹a›)\). The answer is ‹ANS›.") if k else Pm(r"You buy ‹n_› modules at US$‹u› each. The rate moves from ₱‹a› to ₱‹b› for one dollar before you pay. How much more do you pay?", u * n_ * (b - a), [u * n_ * b, u * (b - a), n_ * (b - a), u * n_ * (b - a) * 2], r"\(‹n_›(‹u›)(‹b›-‹a›)\). The answer is ‹ANS›.")
@c.t(2)
def sroi(r): i, n_, g = r.choice([100, 200, 250, 400, 500]) * 1000, r.choice([20, 40, 50, 80]), r.choice([6, 9, 12, 15, 20]) * 1000; return N(r"A training program costs ₱‹cm(i)›. ‹n_› graduates each earn ₱‹cm(g)› more in a year. Find the social return on investment for one year.", n_ * g / i, [i / (n_ * g), g / i * 10, (n_ * g - i) / i if n_ * g > i * 1.1 else n_ * g / i * 2], "", r"\(\frac{‹n_›(‹gr(g)›)}{‹gr(i)›}\). The answer is ‹ANS›.")
c.cases(2, "Which way to enter a foreign market is this: {}?", {"Exporting": "a company in Laguna ships its sensors to Japan|a shop sells its crafts to buyers in Canada", "Licensing": "a firm in Korea pays a royalty to use your patent", "Franchising": "a partner in Dubai opens a store with your brand, menu and training", "Joint venture": "your company and a Thai firm own a new company together", "Direct investment": "your company builds its own factory in Vietnam"}, "The way is: {k}.")
c.cases(2, "Which level of Carroll's pyramid is this: {}?", {"Economic": "the company earns enough to pay its workers and owners", "Legal": "the company pays its taxes and follows the labor code", "Ethical": "the company pays more than the minimum because it is fair|the firm refuses a legal but unfair contract", "Philanthropic": "the company gives scholarships to the town"}, "The level is: {k}.")
c.cases(2, "Which ethical problem is this: {}?", {"Conflict of interest": "the head of purchasing owns a part of the supplier", "Breach of privacy": "an app sells the location of its users without consent", "False claim": "an ad says \"100% waterproof\" but the test failed", "Bribery": "a founder pays an official to get a permit faster", "Copyright infringement": "the team uses cracked design software"}, "The problem is: {k}.")
c.cases(2, "Which ethical view is used here: {}?", {"Utility": "\"Most people will be better off, so we do it\"", "Rights": "\"Each user must be free to say no\"", "Justice": "\"The same work must get the same pay\"", "Virtue": "\"An honest engineer would tell the client\""}, "The view is: {k}.")

c.module(3, "Market identification and analysis", "Market analysis", "Open entrepreneurship and marketing course notes", r"""
Estimate the size of a market from the top and from the bottom
Segment a market and choose a beachhead
Plan a survey and its sample size
Compute growth and the share that you need
""", r"""
Market size (bottom-up) :: M=\text{customers}\times\text{units in a year}\times\text{price}
Nested markets :: TAM\supset SAM\supset SOM
Yearly growth :: CAGR=\left(\frac{V_n}{V_0}\right)^{1/n}-1
Sample size for a proportion :: n=\frac{z^2\,p(1-p)}{e^2}
Small population correction :: n'=\frac{n}{1+\frac{n-1}{N}}
Break-even share :: s=\frac{\text{break-even sales}}{\text{market}}\times100
""", r"""
# 3.1 Who and how many?
A **market** is all people or companies with the need, the money and the will to buy.
!tam | Total, serviceable and obtainable market. | 440
@Nested markets
| Name | Meaning | Example: a sensor for fish cages
| **TAM** | total market for the need | all fish farms of Asia
| **SAM** | the part that your product and channel can serve | fish cages in the Philippines
| **SOM** | the part that you can win in the first years | 5% of the cages in Laguna and Batangas
- **Top-down:** start with a large number from a report and take a part.
- **Bottom-up:** count the customers and multiply. Investors trust this more.
@Market size (bottom-up)
ex: from the bottom
4000 cages, 2 sensors each, ₱3000 for a sensor.
$ M&=4000(2)(3000)=24\,000\,000
ans: ₱24 million a year if they buy each year

# 3.2 Choose the first market
A **niche** is a small group with a special need. A **beachhead** is the first niche that you win before you go wider. A good beachhead has:
- customers with a strong pain and money
- customers who talk to each other
- few strong rivals
- a way for you to reach them

# 3.3 Research
| Type | Source | Example
| Primary | you collect it | interview, survey, test sale
| Secondary | others collected it | PSA data, reports, papers
**Qualitative** research asks why (interviews, focus groups). **Quantitative** research asks how many (surveys, sales data).
A good survey has short questions, no leading words, and a **random** sample.
@Sample size for a proportion
where: z = 1.96 for 95% confidence ; p = expected part, 0.5 if unknown ; e = margin of error, as a decimal
@Small population correction
where: N = number of people in the whole group
The best proof is not an answer but an **action**: a pre-order, a deposit, a signed letter.

# 3.4 Growth and trends
@Yearly growth
where: V_0 = first value ; V_n = value after n years
**PESTEL** checks the surroundings: political, economic, social, technological, environmental, legal.
@Break-even share
If you need 60% of the market only to survive, the plan is too weak.

# 3.5 Competitors
- **Direct:** same product for the same customers.
- **Indirect:** another way to solve the same problem.
- **Substitute:** also "do nothing" or a notebook.
"We have no competitors" is a warning sign: maybe there is no market.

tip: Key ideas
- TAM > SAM > SOM.
- Bottom-up beats top-down.
- Half the margin of error needs four times the sample.

trap:
- "If we get only 1% of China…"
- Growth divided by the years. Use the root.
- Friends as the survey sample.
""", r"""
Which market is the largest? :: TAM :: SAM :: SOM :: Beachhead :: Total addressable market.
Which market can you really win in the first years? :: SOM :: TAM :: SAM :: GDP :: Serviceable obtainable market.
Counting customers one group at a time is an estimate that is :: bottom-up :: top-down :: random :: secondary :: More trusted.
Why do investors distrust "1% of a huge market"? :: It does not say how you get the customers :: 1% is illegal :: The market is too small :: It is a bottom-up estimate :: Top-down guess.
A small group with a special need is a :: niche :: persona :: monopoly :: pivot :: Good first target.
The first niche that you win before you grow is the :: beachhead :: cash cow :: exit :: runway :: Like a landing.
Data that you collect yourself is :: primary :: secondary :: tertiary :: public :: Interviews, surveys.
Data from the Philippine Statistics Authority is for you :: secondary :: primary :: a trade secret :: a sample error :: Others collected it.
Which method answers "why"? :: Interview :: Census count :: Sales report :: Traffic counter :: Qualitative.
Which question is leading? :: "Do you agree that our great app helps?" :: "How do you go to work?" :: "How old are you?" :: "How many phones do you own?" :: It pushes the answer.
If the margin of error is cut in half, the sample must be :: 4 times as large :: 2 times as large :: half as large :: the same :: n ~ 1/e².
Which p is used when nothing is known? :: 0.5 :: 0.1 :: 0.05 :: 1 :: It gives the largest sample.
Which z belongs to 95% confidence? :: 1.96 :: 1.00 :: 2.58 :: 3.00 :: Normal curve.
What is the strongest proof of demand? :: A paid pre-order :: A like :: A smile :: "Maybe later" :: Action with money.
What does CAGR show? :: Yearly growth with compounding :: Total sales :: Number of rivals :: Cost of ads :: Compound annual growth rate.
What does the P in PESTEL mean? :: Political :: Price :: Patent :: Personal :: Six factors.
A new law on drones belongs to which part of PESTEL? :: Legal :: Social :: Economic :: Environmental :: The law.
More people work from home. Which part of PESTEL is this? :: Social :: Legal :: Political :: Environmental :: Habits.
A bus is for a taxi app a competitor that is :: indirect :: direct :: legal :: internal :: Another way to move.
"We have no competitors" often means that :: there may be no market :: success is sure :: the patent is granted :: the price is right :: Look again.
Which sample is best? :: Random people from the target group :: Your classmates :: Your family :: People who like you :: Not biased.
Which segment is best for a start? :: Strong pain, money, easy to reach :: Very large and very rich rivals :: No money at all :: No need for the product :: Beachhead rules.
A test sale on one street is a kind of :: primary research :: secondary research :: patent search :: audit :: You collect it.
A focus group is :: a guided talk with a few customers :: a team of engineers :: a list of patents :: a group of investors :: Qualitative.
What are the parts of a market? :: Need, money and will to buy :: Price, place, product :: Land, air, sea :: Law, tax, bank :: Without money it is no market.
What does "SAM" depend on? :: What your product and channel can serve :: The weather :: The number of founders :: Your bank account only :: Serviceable market.
""")
@c.t(3)
def bup(r):
    n_, u, p, s = r.choice([2000, 4000, 5000, 12000, 30000]), r.choice([1, 2, 4, 12]), r.choice([150, 500, 800, 1500, 3000]), r.choice([2, 4, 5, 8, 10]); M = n_ * u * p; k = r.random() < .5; w = "piece" if u == 1 else "pieces"; return Pm(r"‹cm(n_)› farms could each buy ‹u› ‹w› a year at ₱‹cm(p)›. Find the size of the market in one year.", M, [n_ * p if u > 1 else n_ * p * 2, u * p, M / 10, M * 12 if u < 12 else M / 12 * 2], r"\(‹gr(n_)›(‹u›)(‹gr(p)›)\). The answer is ‹ANS›.") if k else Pm(r"‹cm(n_)› farms could each buy ‹u› ‹w› a year at ₱‹cm(p)›. You plan to win ‹s›% of them. Find your yearly sales.", M * s / 100, [M, M * s / 1000, n_ * p * s / 100 if u > 1 else M * s / 50, M * (100 - s) / 100], r"\(‹gr(n_)›(‹u›)(‹gr(p)›)(‹s/100›)\). The answer is ‹ANS›.")
@c.t(3)
def cagr(r):
    a, g, n_ = r.choice([20, 40, 50, 80, 120]), r.choice([8, 10, 12, 15, 20, 25, 30]), r.randint(2, 6); b = round(a * (1 + g / 100) ** n_, 1); v = ((b / a) ** (1 / n_) - 1) * 100; k = r.random() < .6; return N(r"A market grew from ₱‹a› million to ₱‹b› million in ‹n_› years. Find the yearly growth (CAGR).", v, [(b / a - 1) * 100 / n_, (b / a - 1) * 100, v / 2], r"\%", r"\(\left(\frac{‹b›}{‹a›}\right)^{1/‹n_›}-1=‹v/100›\). In percent, this is ‹ANS›.", 3) if k else N(r"A market of ₱‹a› million grows ‹g›% a year. Find its size after ‹n_› years, in million pesos.", a * (1 + g / 100) ** n_, [a * (1 + g / 100 * n_), a * (1 + g / 100), a * g / 100 * n_], "", r"\(‹a›(‹1+g/100›)^{‹n_›}\). The answer is ‹ANS›.")
@c.t(3)
def smp(r):
    e, p = r.choice([3, 4, 5, 6, 8, 10]), r.choice([.5, .5, .5, .3, .2]); n0 = 1.96 ** 2 * p * (1 - p) / (e / 100) ** 2; v = math.ceil(n0 - 1e-9); T = r.choice([500, 1000, 2000, 5000]); k = r.random() < .6; w = math.ceil(n0 / (1 + (n0 - 1) / T) - 1e-9); return I(r"You want to know the part of students who would use your app, with 95% confidence and an error of ±‹e›%. The expected part is ‹p›. How many answers do you need?", v, [math.ceil(1.96 * p * (1 - p) / (e / 100) ** 2), math.ceil(n0 / 4), v * 2, math.ceil(p * (1 - p) / (e / 100) ** 2)], "answers", r"\(\frac{1.96^2(‹p›)(‹1-p›)}{‹e/100›^2}=‹n0›\), rounded up. The answer is ‹ANS›.") if k else I(r"The sample size for a large population is ‹v›. Your school has only ‹cm(T)› students. Find the corrected sample size.", math.ceil(v / (1 + (v - 1) / T) - 1e-9), [v, math.ceil(v * T / 1000) + 5, math.ceil(v / 2) - 3, v + T // 100], "answers", r"\(\frac{‹v›}{1+\frac{‹v-1›}{‹T›}}\), rounded up. The answer is ‹ANS›.")
@c.t(3)
def bes(r):
    M, F_, m, p = r.choice([20, 40, 60, 100, 150]), r.choice([.6, .9, 1.2, 2.4, 3]), r.choice([.2, .25, .3, .4, .5]), 0; B = F_ / m; assert B / M < .6; return N(r"Your fixed costs are ₱‹F_› million a year, and ‹round(m*100)›% of each peso of sales is left after the variable costs. The market is ₱‹M› million a year. Find the share that you need to break even.", B / M * 100, [F_ / M * 100, F_ * m / M * 100, m * 100 * .9], r"\%", r"Break-even sales: \(\frac{‹F_›}{‹m›}=‹B›\) million pesos. \(\frac{‹B›}{‹M›}\times100\). The answer is ‹ANS›.")
@c.t(3)
def tds(r):
    T, a, b = r.choice([200, 500, 800, 1000, 2000]), r.choice([10, 15, 20, 25, 30, 40]), r.choice([2, 4, 5, 8, 10]); return N(r"The total market is ₱‹T› million. Your product can serve ‹a›% of it, and you can win ‹b›% of that part. Find the SOM in million pesos.", T * a * b / 1e4, [T * a / 100, T * b / 100, T * (a + b) / 100], "", r"\(‹T›(‹a/100›)(‹b/100›)\). The answer is ‹ANS›.")
c.cases(3, "Which market is this for an app that helps Manila commuters: {}?", {"TAM": "all people in the world who use public transport", "SAM": "all smartphone users who commute in Metro Manila", "SOM": "20,000 students near your campus in the first two years", "Beachhead": "the first small group, the students of one university, whom you win before all others"}, "It is the {k}.")
c.cases(3, "Which kind of research is this: {}?", {"Primary, qualitative": "you interview ten nurses about their problems|you lead a focus group", "Primary, quantitative": "you send a survey to 400 farmers and count the answers|you count the buyers in a test sale", "Secondary": "you read the census of the PSA|you use a market report of a bank"}, "It is: {k}.", extra=("Patent search",))
c.cases(3, "Which factor of PESTEL is this: {}?", {"Political": "a new government supports local makers", "Economic": "inflation makes people buy less", "Social": "more families cook at home", "Technological": "5G reaches the provinces", "Environmental": "stronger typhoons damage equipment", "Legal": "a new rule asks for a license for drones"}, "The factor is: {k}.")
c.cases(3, "What kind of competitor is this for your ride-hailing app: {}?", {"Direct": "another ride-hailing app in the same city", "Indirect": "the bus and the train", "Substitute (do nothing)": "working from home, so no trip is needed", "Not a competitor": "a shop that sells fishing nets"}, "It is: {k}.")

c.module(4, "Competitive advantage", "Competitive advantage", "Open strategy course notes", r"""
Analyze an industry with the five forces
Test a resource with VRIO
Choose a strategy and protect it with a moat
Measure concentration and the experience effect
""", r"""
Concentration index :: HHI=\sum s_i^2
Experience curve :: C_n=C_1\left(\frac{Q_n}{Q_1}\right)^{\log_2 r}
Weighted score :: S=\sum w_i\,s_i
Cost advantage :: CA=\frac{C_{rival}-C_{own}}{C_{rival}}\times100
Possible links in a network :: L=\frac{n(n-1)}{2}
""", r"""
# 4.1 What is it?
A **competitive advantage** is a reason why customers choose you that rivals **cannot copy soon**.
A low price alone is not an advantage. A low **cost** can be one.

# 4.2 Five forces (Porter)
!forces | The five forces of an industry. | 500
| Force | It is strong when
| Rivalry | many equal rivals, slow growth
| New entrants | it is easy and cheap to start
| Substitutes | another product solves the same problem
| Power of buyers | few large buyers, easy to switch
| Power of suppliers | few suppliers, no other part
Strong forces mean low profit for all.
**Barriers to entry:** patents, licenses, large investment, brand, network, scale.

# 4.3 Generic strategies
- **Cost leadership:** the lowest cost in the industry.
- **Differentiation:** something special that people pay for.
- **Focus:** one narrow group, with cost or difference.
A company "in the middle" has neither a low cost nor a difference.
**Blue ocean:** make a new market space in place of a fight in a crowded one (red ocean).

# 4.4 Is it a real advantage? VRIO
| Question | If the answer is no
| **V**aluable? | disadvantage
| **R**are? | equal to the others
| hard to **I**mitate? | short advantage
| **O**rganized to use it? | unused advantage
Four times yes gives a **sustained** advantage.
!vrio | VRIO test. | 540
A **core competence** is something that the company does very well and uses in many products.

# 4.5 Moats
| Moat | Example
| Network effect | more users make the product better for each user
| Switching cost | all your data is in the system
| Patent, secret | a protected method
| Scale | large volume makes each unit cheap
| Brand | trust
@Possible links in a network
where: n = number of users
**First mover** wins users and patents early, but pays for the errors. A **fast follower** learns from these errors.

# 4.6 Numbers
@Concentration index
where: s_i = market share of firm i in percent
A monopoly has 10,000. A higher number means that fewer firms control the market.
@Experience curve
where: C_1 = cost at quantity Q_1 ; r = experience rate, such as 0.8 ; Q_n = total quantity made until now
Each time the **total** output doubles, the cost falls to r of the old one.
@Cost advantage
@Weighted score
ex: a small market
Four firms have 40%, 30%, 20% and 10%.
$ HHI&=40^2+30^2+20^2+10^2=3000
ans: 3000, a concentrated market

tip: Key ideas
- Advantage = value that rivals cannot copy soon.
- Four times yes in VRIO.
- Network effect: users bring users.

trap:
- A feature that a rival copies in a month is not a moat.
- Shares as decimals in the HHI. Use percent.
- "First" thought to mean "winner".
""", r"""
What is a competitive advantage? :: A reason to choose you that is hard to copy :: Any new feature :: A nice office :: A high price :: It must last.
Who made the five forces model? :: Michael Porter :: Peter Drucker :: Henri Fayol :: Steve Blank :: 1979.
Which one is NOT one of the five forces? :: Weather :: Rivalry :: Substitutes :: New entrants :: Also buyers and suppliers.
A plant depends on one maker of a special chip. Which force is strong? :: Power of suppliers :: Power of buyers :: New entrants :: Substitutes :: No other source.
Three large stores buy all your products. Which force is strong? :: Power of buyers :: Power of suppliers :: New entrants :: Substitutes :: They press the price.
Anyone can open the same shop with little money. Which force is strong? :: Threat of new entrants :: Power of suppliers :: Substitutes :: No force at all :: Low barriers.
Video calls in place of flights are a threat of :: substitutes :: suppliers :: new entrants in air travel :: buyers :: Other way, same need.
Which one is a barrier to entry? :: A patent :: A low price of machines :: Free software :: Many suppliers :: Keeps rivals out.
What does the R in VRIO mean? :: Rare :: Rich :: Real :: Ready :: Valuable, rare, inimitable, organized.
A resource is valuable but every rival has it. The result is :: equality :: a sustained advantage :: a monopoly :: a disadvantage :: Not rare.
A resource passes V, R, I and O. The result is :: a sustained advantage :: a short advantage :: equality :: a loss :: Four times yes.
A new feature that rivals copy in two months gives :: a short advantage :: a sustained advantage :: a monopoly :: a patent :: Easy to imitate.
Which moat grows with each new user? :: Network effect :: Patent :: Low rent :: A long name :: As in chat apps.
Why is it hard to leave a system with all your data in it? :: Switching cost :: Low barrier :: Weak brand :: Substitutes :: Time, money, risk.
Which strategy serves one narrow group? :: Focus :: Cost leadership :: Diversification :: Liquidation :: Niche.
"The lowest cost in the industry" is the strategy of :: cost leadership :: differentiation :: focus on service :: blue ocean only :: Scale and efficiency.
What is a blue ocean? :: A new market space without strong rivals :: A crowded market :: A shipping company :: A market with only price wars :: Kim and Mauborgne.
What is a red ocean? :: A market full of rivals :: A new market :: A market without buyers :: A legal term :: Hard fight.
What is an advantage of the first mover? :: Early users and patents :: Learning from the errors of others :: No cost of teaching the market :: No risk :: But the errors are its own.
What is an advantage of the fast follower? :: It learns from the errors of the first :: It gets the patent of the first :: It has all early users :: It has no rivals :: Lower risk.
What is the HHI of a monopoly? :: 10,000 :: 100 :: 1,000 :: 1 :: 100².
A low HHI means that the market has :: many small firms :: one firm :: two equal firms :: no buyers :: Not concentrated.
Something that a company does very well and uses in many products is a :: core competence :: cash cow :: raw material :: liability :: Prahalad and Hamel.
On an 80% experience curve, when the total output doubles, the unit cost :: falls by 20% :: falls by 80% :: doubles :: stays equal :: To 80%.
A company with neither a low cost nor a difference is :: stuck in the middle :: a leader :: a monopoly :: a blue ocean :: Porter.
A strong brand is a moat because it gives :: trust :: a lower tax :: free parts :: more suppliers :: People choose it again.
""")
@c.t(4)
def hhi(r):
    S = r.choice([[40, 30, 20, 10], [50, 30, 20], [35, 25, 25, 15], [60, 25, 15], [30, 30, 20, 20], [70, 20, 10], [25, 25, 25, 25], [45, 35, 20], [20, 20, 20, 20, 20]]); v = sum(s * s for s in S); T = ", ".join(map(str, S[:-1])) + f" and {S[-1]}"; e = "+".join(f"{s}^2" for s in S); k = r.random() < .6; a, b = S[-2], S[-1]; return I(r"The firms of a market have shares of ‹T› percent. Find the HHI.", v, [100, max(S) ** 2, v * 2, sum(S) * len(S)], "", r"\(‹e›\). The answer is ‹ANS›.") if k else I(r"The firms of a market have shares of ‹T› percent. The two last firms merge. By how much does the HHI rise?", 2 * a * b, [a * b, (a + b) ** 2, a * a + b * b + 1, v], "", r"\((‹a›+‹b›)^2-‹a›^2-‹b›^2=2(‹a›)(‹b›)\). The answer is ‹ANS›.")
@c.t(4)
def expc(r):
    C, q, d_, R = r.choice([200, 400, 500, 800, 1000]), r.choice([1000, 2000, 5000]), r.choice([1, 2, 3, 4]), r.choice([70, 75, 80, 85, 90]); return Pm(r"A unit costs ₱‹cm(C)› when ‹cm(q)› units are made in total. The experience curve is ‹R›%. Find the cost when ‹cm(q*2**d_)› units are made in total.", C * (R / 100) ** d_, [C / 2 ** d_, C * R / 100 if d_ > 1 else C * .5, C * (1 - d_ * (100 - R) / 100), C * (R / 100) ** (d_ + 1)], r"The output doubles ‹d_› ‹'time' if d_ == 1 else 'times'›. \(‹C›(‹R/100›)^{‹d_›}\). The answer is ‹ANS›.")
@c.t(4)
def wsc4(r):
    W = r.choice([[.4, .3, .3], [.5, .3, .2], [.4, .4, .2]]); P = [[r.randint(4, 10) for _ in range(3)] for _ in range(2)]; a, b = [sum(w * s for w, s in zip(W, p)) for p in P]; assert abs(a - b) > .25; g = a > b; return Mc(r"Customers rate price, quality and service with weights ‹W[0]›, ‹W[1]› and ‹W[2]›. You get ‹', '.join(map(str, P[0]))›, and your rival gets ‹', '.join(map(str, P[1]))›. Who is ahead?", ["‹'You' if g else 'The rival'›, with a score of ‹f'{max(a,b):.3g}'›", "‹'The rival' if g else 'You'›, with a score of ‹f'{max(a,b):.3g}'›", "‹'The rival' if g else 'You'›, with a score of ‹f'{min(a,b):.3g}'›", "Both have the same score"], r"\[\begin{gathered}S_1=‹W[0]›(‹P[0][0]›)+‹W[1]›(‹P[0][1]›)+‹W[2]›(‹P[0][2]›)=‹a›\\[3pt] S_2=‹W[0]›(‹P[1][0]›)+‹W[1]›(‹P[1][1]›)+‹W[2]›(‹P[1][2]›)=‹b›\end{gathered}\]")
@c.t(4)
def nwk(r):
    a, m = r.choice([10, 20, 50, 100, 200, 500]), r.choice([2, 3, 5]); f = lambda n: n * (n - 1) // 2; k = r.random() < .5; return I(r"A chat network has ‹a› users. How many pairs of users can talk to each other?", f(a), [a * a, a * (a - 1), a * 2, a * (a + 1) // 2], "pairs", r"\(\frac{‹a›(‹a-1›)}{2}\). The answer is ‹ANS›.") if k else N(r"A chat network grows from ‹a› to ‹a*m› users. How many times as large is the number of possible pairs?", f(a * m) / f(a), [m, m * 2 if m > 2 else 3, (m * m) / 2 if m > 2 else 1.5], "", r"\(\frac{‹a*m›(‹a*m-1›)}{‹a›(‹a-1›)}\). The answer is ‹ANS›.")
@c.t(4)
def cadv(r): a, d_ = r.choice([200, 250, 400, 500, 800, 1200]), r.choice([8, 10, 12, 15, 20, 25]); b = a * (100 - d_) / 100; return N(r"Your rival makes a unit for ₱‹cm(a)›. You make it for ₱‹f'{b:,g}'›. Find your cost advantage.", d_, [a / b * 100 - 100 if d_ > 12 else d_ * 2, b / a * 100, a - b if a - b != d_ else 50], r"\%", r"\(\frac{‹a›-‹b›}{‹a›}\times100\). The answer is ‹ANS›.")
c.cases(4, "Which of the five forces is this: {}?", {"Power of suppliers": "only one company sells the chip that you need", "Power of buyers": "one big chain buys 80% of your output and asks for a discount", "Threat of new entrants": "a student can copy your business in one week", "Threat of substitutes": "people use free messages in place of paid SMS", "Rivalry": "ten equal stores on one street cut their prices each week"}, "The force is: {k}.")
c.cases(4, "Which moat is this: {}?", {"Network effect": "a chat app gets better with each new user|sellers go where the buyers are, and buyers go where the sellers are", "Switching cost": "a hospital has ten years of records in one system", "Patent": "no one else may use the method for 20 years", "Scale": "a plant with ten times the volume pays half for each part", "Brand": "parents trust one name for baby products"}, "The moat is: {k}.")
c.cases(4, "What does VRIO say about this resource: {}?", {"Competitive disadvantage": "it has no value for the customers", "Equality": "it has value, but all rivals have it too", "Short advantage": "it has value and is rare, but rivals can copy it soon", "Sustained advantage": "it has value, is rare, hard to copy, and the company is ready to use it"}, "The result is: {k}.")
c.cases(4, "Which strategy is this: {}?", {"Cost leadership": "make one simple model in huge numbers at the lowest cost", "Differentiation": "sell a special design that people pay more for", "Focus": "make keyboards only for left-handed gamers", "Blue ocean": "create a new kind of show in place of a fight with other circuses"}, "The strategy is: {k}.")
