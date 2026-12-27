from techno_core import *

c.module(5, "Business models", "Business models", "Open entrepreneurship course notes", r"""
Fill in the nine blocks of the business model canvas
Compare ways to earn
Compute the value and the cost of a customer
Decide when to pivot
""", r"""
Lifetime value :: LTV=\frac{ARPU\times\text{margin}}{\text{churn}}
Customer acquisition cost :: CAC=\frac{\text{sales and marketing cost}}{\text{new customers}}
Healthy ratio :: \frac{LTV}{CAC}\ge3
Payback of a customer :: T=\frac{CAC}{ARPU\times\text{margin}}
Mean lifetime :: T_L=\frac{1}{\text{churn}}
Monthly recurring revenue :: MRR=\text{customers}\times ARPU
Contribution of one unit :: CM=p-v
Commission of a platform :: R=\text{sales on the platform}\times\text{take rate}
""", r"""
# 5.1 What is a business model?
A **business model** shows how a company **creates**, **delivers** and **captures** value: who pays, for what, and why money is left.

# 5.2 Business model canvas
!bmc | Nine blocks of the business model canvas (Osterwalder). | 560
| Block | Question
| Customer segments | For whom?
| Value proposition | Which problem do we solve?
| Channels | How do we reach them?
| Customer relationships | How do we keep them?
| Revenue streams | How do they pay?
| Key resources | What do we need to have?
| Key activities | What must we do well?
| Key partners | Who helps us?
| Cost structure | What do we pay for?
The **right** side is about the customer and income. The **left** side is about the work and cost.
The **lean canvas** puts problem, solution, key metrics and unfair advantage in place of four of the blocks.

# 5.3 Ways to earn
| Model | How it earns | Example
| Direct sale | one price, one time | a sensor
| Subscription | each month | cloud software
| Freemium | basic free, extra paid | a photo app
| Marketplace | part of each sale | an online shop for many sellers
| Advertising | companies pay for attention | search, video
| Razor and blade | cheap base, paid refills | printer and ink
| Licensing | royalty for a patent | a chip design
| Pay per use | by hour or unit | cloud server, e-bike
| Leasing | rent for a time | machines
@Commission of a platform

# 5.4 Unit economics
Does one customer bring more than it costs?
@Contribution of one unit
where: p = price ; v = variable cost of one unit
@Monthly recurring revenue
where: ARPU = mean revenue from one user in a month
@Mean lifetime
where: \text{churn} = part of the customers who leave each month
@Lifetime value
@Customer acquisition cost
@Healthy ratio
@Payback of a customer
ex: a cloud service
ARPU = ₱500, margin 80%, churn 4% a month, CAC = ₱2500.
$ LTV&=\frac{500(0.8)}{0.04}=10\,000
$ \frac{LTV}{CAC}&=\frac{10\,000}{2500}=4
ans: 4, a healthy model. The customer pays back in 2500/400 = 6.25 months

# 5.5 Test and change
All blocks are **guesses** until customers prove them. The **lean startup** loop (Eric Ries) is **build → measure → learn**.
!lean | Build, measure, learn. | 420
- **MVP** (minimum viable product): the smallest version that lets you learn from real users.
- **Pivot:** change one part of the model but keep what you learned, such as a new customer group.
- **Persevere:** go on, because the numbers grow.
- **Vanity metric:** a number that looks good but decides nothing, such as total downloads. Look at active and paying users.

tip: Key ideas
- Right side: customer. Left side: work.
- LTV at least 3 times CAC.
- An MVP is for learning, not for show.

trap:
- Churn in percent put in the formula. Use the decimal.
- LTV with revenue in place of margin.
- A pivot is not a failure.
""", r"""
What does a business model show? :: How a company creates, delivers and captures value :: Only the logo :: Only the tax form :: The rank of workers :: How money is made.
How many blocks does the business model canvas have? :: 9 :: 5 :: 7 :: 12 :: Osterwalder.
Which block answers "for whom?" :: Customer segments :: Channels :: Key partners :: Cost structure :: The customer groups.
Which block has the store and the website? :: Channels :: Key resources :: Revenue streams :: Key activities :: How you reach them.
Which block has patents, people and machines? :: Key resources :: Channels :: Customer segments :: Revenue streams :: What you need to have.
Which side of the canvas is about the customer? :: The right side :: The left side :: The top :: None :: Left: work and cost.
A free basic version with paid extras is :: freemium :: licensing :: leasing :: razor and blade :: Free + premium.
A cheap printer with expensive ink is the model called :: razor and blade :: marketplace :: freemium :: pay per use :: Money from the refills.
A site that takes 10% of each sale between others is a :: marketplace :: subscription :: direct sale :: license :: Commission.
Cloud servers billed by the hour are :: pay per use :: freemium :: advertising :: razor and blade :: Metered.
What does churn mean? :: Part of the customers who leave :: Part of the customers who join :: Cost of ads :: Profit of one unit :: Each month or year.
What happens to the LTV when churn falls? :: It rises :: It falls :: It stays equal :: It becomes zero :: LTV = margin/churn.
What is a healthy LTV to CAC ratio? :: 3 or more :: 1 or less :: 0.5 :: Exactly 0 :: Rule of thumb.
If LTV is smaller than CAC, each new customer :: loses money :: earns money :: is free :: changes nothing :: The model fails.
What is CAC? :: Cost to win one new customer :: Cost of all cables :: Yearly rent :: Cash at closing :: Sales and marketing.
Churn is 5% a month. How long does a customer stay on average? :: 20 months :: 5 months :: 50 months :: 95 months :: 1/0.05.
What is an MVP? :: The smallest version that lets you learn :: The final product with all features :: The most valuable partner :: A long business plan :: Minimum viable product.
What is a pivot? :: A change of one part of the model after learning :: Closing the company :: A new logo :: A bank loan :: Keep what you learned.
The lean startup loop is :: build, measure, learn :: plan, pay, print :: buy, sell, close :: hire, train, fire :: Eric Ries.
Which one is a vanity metric? :: Total downloads :: Paying users :: Churn :: Income for each user :: Looks good, decides nothing.
Which metric helps to decide? :: Users who pay each month :: Number of posters :: Likes from friends :: Size of the office :: It shows real use.
Payroll and rent belong to which block? :: Cost structure :: Revenue streams :: Channels :: Value proposition :: What you pay for.
Which block has a supplier who builds your boards? :: Key partners :: Customer segments :: Channels :: Revenue streams :: Outside help.
What does the lean canvas add? :: Problem and unfair advantage :: Tax numbers :: Names of the staff :: The weather :: Ash Maurya.
For a paid subscription, the income is :: repeated each month :: only once :: from ads only :: never sure for one day :: Recurring.
Who pays in the advertising model? :: The companies that want attention :: The users :: The government :: The founders :: Users give time.
""")
@c.t(5)
def ltv(r):
    A, m, ch, C = r.choice([200, 300, 400, 500, 800, 1200]), r.choice([50, 60, 70, 75, 80]), r.choice([2, 2.5, 4, 5, 8, 10]), r.choice([500, 800, 1200, 1500, 2000, 3000]); L = A * m / ch; k = r.randint(0, 2); Q_ = r"Each customer pays ₱‹cm(A)› a month with a margin of ‹m›%. The churn is ‹ch›% a month. "; return [Pm(Q_ + "Find the lifetime value.", L, [A * 100 / ch, A * m / 100, A * m / 100 * ch, L / 2], r"\(\frac{‹A›(‹m/100›)}{‹ch/100›}\). The answer is ‹ANS›."), N(Q_ + r"To win a customer costs ₱‹cm(C)›. Find the ratio LTV/CAC.", L / C, [A * 100 / ch / C, C / L, L / C / 2], "", r"\(LTV=\frac{‹A›(‹m/100›)}{‹ch/100›}=‹L›\). \(\frac{‹L›}{‹C›}\). The answer is ‹ANS›."), N(r"Each customer pays ₱‹cm(A)› a month with a margin of ‹m›%. To win a customer costs ₱‹cm(C)›. After how many months is this cost paid back?", C / (A * m / 100), [C / A, A * m / 100 / C, C / (A * m / 100) * 2], "months", r"\(\frac{‹C›}{‹A›(‹m/100›)}\) months. The answer is ‹ANS›.")][k]
@c.t(5)
def cac(r): a, s, n_ = r.choice([40, 60, 90, 120, 200]) * 1000, r.choice([20, 30, 50, 80]) * 1000, r.choice([50, 80, 100, 125, 200, 250]); return Pm(r"In one month a startup spends ₱‹cm(a)› on ads and ₱‹cm(s)› on sales staff. It wins ‹n_› new customers. Find the customer acquisition cost.", (a + s) / n_, [a / n_, s / n_, (a + s) / n_ * 2, (a - s) / n_ if a > s * 1.1 else (a + s) / n_ / 2], r"\(\frac{‹gr(a)›+‹gr(s)›}{‹n_›}\). The answer is ‹ANS›.")
@c.t(5)
def mrr(r):
    n_, A, new, ch = r.choice([200, 400, 500, 800, 1000]), r.choice([150, 250, 300, 500]), r.choice([20, 40, 50, 60, 100]), r.choice([2, 4, 5, 10]); o = n_ * ch // 100; assert n_ * ch % 100 == 0; v = n_ + new - o; k = r.random() < .5; return Pm(r"A service starts the month with ‹cm(n_)› customers. It wins ‹new› and loses ‹ch›% of the old ones. Each pays ₱‹A› a month. Find the monthly recurring revenue at the end.", v * A, [n_ * A, (n_ + new) * A, (n_ + new + o) * A, (n_ - o) * A], r"\(‹n_›+‹new›-‹o›=‹v›\) customers. \(‹v›(‹A›)\). The answer is ‹ANS›.", gap=.004) if k else I(r"A service starts the month with ‹cm(n_)› customers. It wins ‹new› and loses ‹ch›% of the old ones. How many customers does it have at the end?", v, [n_ + new, n_ - o, n_ + new + o, n_ + new - ch], "customers", r"\(‹n_›+‹new›-‹ch/100›(‹n_›)\). The answer is ‹ANS›.")
@c.t(5)
def take(r): S, t, n_ = r.choice([200, 500, 800, 1500, 3000]), r.choice([5, 8, 10, 12, 15, 20]), r.choice([400, 1000, 2500, 6000]); return Pm(r"A marketplace has ‹cm(n_)› orders a month with a mean of ₱‹cm(S)›. Its take rate is ‹t›%. Find its income in one month.", n_ * S * t / 100, [n_ * S, n_ * t, S * t / 100 * n_ / 10, n_ * S * (100 - t) / 100], r"\(‹n_›(‹S›)(‹t/100›)\). The answer is ‹ANS›.")
@c.t(5)
def frm(r): U, p, A = r.choice([10000, 20000, 50000, 80000]), r.choice([1, 2, 2.5, 4, 5]), r.choice([99, 149, 199, 299]); return Pm(r"A freemium app has ‹cm(U)› users. ‹p›% of them pay ₱‹A› a month. Find the income in one month.", U * p / 100 * A, [U * A, U * p / 100, U * p * A / 1000, U * (100 - p) / 100 * A], r"\(‹gr(U)›(‹p/100›)(‹A›)\). The answer is ‹ANS›.")
c.cases(5, "Which block of the business model canvas is this: {}?", {"Customer segments": "small fish farms in Laguna", "Value proposition": "\"fewer dead fish, with an alarm on your phone\"", "Channels": "the farm supply store and a website", "Customer relationships": "a chat line and free training for users", "Revenue streams": "₱300 a month for each pond", "Key resources": "a patent and two firmware engineers", "Key activities": "development and repair of sensors", "Key partners": "a PCB maker and a telecom company", "Cost structure": "salaries, parts and server rent"}, "The block is: {k}.")
c.cases(5, "Which way to earn is this: {}?", {"Subscription": "users pay ₱199 each month for music", "Freemium": "the basic app is free, and the pro version costs money", "Marketplace commission": "the site keeps 8% of each sale between users", "Advertising": "the app is free because companies pay to show banners", "Razor and blade": "the coffee machine is cheap, but the capsules are not", "Licensing": "a phone maker pays a royalty for each chip design", "Pay per use": "riders pay ₱5 for each minute on an e-bike"}, "The model is: {k}.")
c.cases(5, "What does the team do here: {}?", {"Pivot": "users ignore the game but love its chat, so the team sells only the chat|the team keeps the sensor but sells it to hospitals in place of schools", "Persevere": "paying users grow 15% each month, so the team goes on", "Build an MVP": "the team makes a one-page site and does the service by hand to learn", "Scale": "the model works, so the team opens in ten new cities"}, "The team does this: {k}.")

c.module(6, "Intellectual property", "Intellectual property", "IP Code of the Philippines, RA 8293 as amended (overview)", r"""
Choose the right protection for an idea, a name, a design or a text
State what can be patented and for how long
Read who owns a work made on the job
Compute expiry and royalties
""", r"""
Term of a patent :: 20\ \text{years from filing, not renewable}
Term of a utility model :: 7\ \text{years from filing, not renewable}
Term of an industrial design :: 5+5+5=15\ \text{years at most}
Term of a trademark :: 10\ \text{years, renewable again and again}
Term of copyright :: \text{life of the author}+50\ \text{years}
Royalty :: R=\text{sales}\times\text{royalty rate}
""", r"""
# 6.1 Kinds of protection
**Intellectual property** (IP) is a creation of the mind that the law protects. In the Philippines the law is **RA 8293** (in force since 1998), and the office is **IPOPHL**.
| Kind | Protects | How
| Patent | a technical solution | file and pass the examination
| Utility model | a new, useful technical solution; no inventive step needed | register
| Industrial design | the look of a product | register
| Trademark | a name, logo or sign | register
| Copyright | the form of a text, code, song, picture | **automatic** from the moment of creation
| Trade secret | a secret recipe or method | keep it secret
| Layout design | the layout of an integrated circuit | register, 10 years
!ipmap | One phone, many kinds of protection. | 520

# 6.2 Patents
An invention must be:
- **New:** not known anywhere in the world before the filing date.
- An **inventive step:** not obvious to a person skilled in the field.
- **Industrially applicable:** it can be made and used.
These cannot be patented: discoveries, scientific theories, mathematical methods, schemes for games or business, **computer programs as such**, methods of medical treatment, plant varieties and animal breeds, artistic works, things against public order or morals.
A patent is not forever. It lasts:
@Term of a patent
@Term of a utility model
@Term of an industrial design
A patent holds **only in the countries where it is granted**. The **PCT** (Patent Cooperation Treaty) lets you ask for protection in many countries with one first application.
The Philippines uses the **first-to-file** rule: the first who files gets the right. If you show the invention in public first, it may lose its novelty. The law gives a grace period of 12 months for a disclosure by the inventor, but many other countries do not.
!patent | From the idea to the patent. | 540
**Claims** are the most important part of a patent. They say exactly what is protected.
A **prior art search** looks for older patents and papers before you spend money.

# 6.3 Trademarks
@Term of a trademark
A good mark is **distinctive**. Made-up words are strong. Words that only describe the product ("Fast Charger") are weak and may be refused. The owner must file proof that the mark is **used**.

# 6.4 Copyright
@Term of copyright
Copyright protects the **expression**, not the idea. You may write your own app with the same idea, but you may not copy the code.
**Software** is protected by copyright as a literary work. **Open source** software is free to use, but its license has rules. Read it.
**Fair use** allows small parts for comment, teaching or news.

# 6.5 Who owns it?
| Case | Patent belongs to
| the invention is part of your regular duties | the **employer**, unless you agreed otherwise
| not part of your duties, even with the time and tools of the employer | the **employee**
| commissioned work | the person who paid, unless you agreed otherwise
For **copyright** of commissioned work, the one who paid owns the **work**, but the creator keeps the **copyright**, unless a contract says otherwise. So founders should sign an agreement that gives the IP to the company.
An **NDA** (non-disclosure agreement) keeps a secret between partners.

# 6.6 Earn from IP
@Royalty
You can use it yourself, **license** it (keep the ownership) or **assign** it (sell the ownership).
**Infringement** is use without permission.
ex: a license
A maker sells 20,000 units at ₱500 and pays a royalty of 3%.
$ R&=20\,000(500)(0.03)=300\,000
ans: ₱300,000

tip: Key ideas
- Patent: how it works. Design: how it looks. Mark: who made it. Copyright: how it is expressed.
- File first, then talk.
- 20, 7, 15, 10 again and again, life + 50.

trap:
- Copyright on an idea. There is none.
- A Philippine patent used in Japan. It does not hold there.
- Counting the 20 years from the grant. It is from the filing.
""", r"""
Which office handles patents in the Philippines? :: IPOPHL :: SEC :: DTI :: NTC :: Intellectual Property Office.
Which law is the Intellectual Property Code? :: RA 8293 :: RA 10173 :: RA 9184 :: RA 7394 :: As amended.
How long does a patent last? :: 20 years from filing :: 20 years from the grant :: 10 years from filing :: 50 years :: Not renewable.
How long does a utility model last? :: 7 years :: 20 years :: 10 years :: 15 years :: No renewal.
How long can an industrial design last at most? :: 15 years :: 5 years :: 20 years :: 50 years :: 5 + 5 + 5.
How long does a trademark last? :: 10 years, renewable :: 20 years, not renewable :: 7 years :: Life plus 50 years :: Again and again.
How long does copyright normally last? :: Life of the author plus 50 years :: 20 years :: 10 years :: 7 years :: RA 8293.
Which right begins without any registration? :: Copyright :: Patent :: Trademark :: Industrial design :: At creation.
Which protection fits a brand name? :: Trademark :: Patent :: Copyright :: Utility model :: Sign of origin.
Which protection fits the shape of a chair? :: Industrial design :: Patent :: Trade secret only :: Utility model :: The look.
Which protection fits the source code of an app? :: Copyright :: Trademark :: Industrial design :: Utility model :: Literary work.
A secret recipe is best kept as a :: trade secret :: trademark :: copyright :: utility model :: No filing.
Which condition is NOT needed for a utility model? :: Inventive step :: Novelty :: Industrial use :: Registration :: A lower bar.
Which one can be patented? :: A new circuit that saves power :: A theory of gravity :: A formula :: A business scheme :: Technical solution.
Which one can NOT be patented? :: A mathematical method :: A new antenna :: A new battery :: A new pump :: Excluded.
"Not obvious to a person skilled in the field" means :: inventive step :: novelty :: industrial use :: fair use :: Third condition.
Which part of a patent says what is protected? :: The claims :: The title :: The drawing only :: The abstract :: Read them first.
A Philippine patent is valid in :: the Philippines only :: all of ASEAN :: the whole world :: the United States :: Territorial.
Which treaty helps you file in many countries? :: PCT :: Kyoto Protocol :: Basel Convention :: Montreal Protocol :: Patent Cooperation Treaty.
Two people invent the same thing. Who gets the right here? :: The first who files :: The older one :: The first who told friends :: Both always :: First to file.
Copyright protects :: the expression, not the idea :: the idea only :: the price :: the brand :: You may use the idea in your own way.
An engineer invents something as part of the regular job. Who owns the patent? :: The employer, unless agreed otherwise :: The engineer always :: The government :: Nobody :: Sec. 30.
To let others use your patent for a fee, but keep it, is to :: license it :: assign it :: abandon it :: infringe it :: Royalty.
To sell the ownership of a patent is to :: assign it :: license it :: renew it :: search it :: Full transfer.
What does an NDA do? :: Keeps shared information secret :: Gives a patent :: Registers a brand :: Pays a tax :: Non-disclosure agreement.
What should you do before showing an invention in public? :: File an application :: Post a video :: Send it to a rival :: Wait 20 years :: Novelty.
What is a prior art search? :: A look for older similar inventions :: A tour of museums :: A test of the product :: A survey of customers :: Before filing.
Which name is the strongest trademark? :: A made-up word :: "Good Phone" :: "Fast Charger" :: "Manila Water Pump" :: Distinctive.
""")
@c.t(6)
def exp(r):
    y = r.randint(2012, 2027); w, n_, W = r.choice([("a patent", 20, [7, 10, 15, 50]), ("a utility model", 7, [20, 10, 15, 5]), ("an industrial design that is renewed as often as allowed", 15, [5, 20, 10, 7])]); return Mc(r"An application for ‹w› was filed in ‹str(y)›. In which year does the protection end?", ["‹str(y+n_)›", "‹str(y+W[0])›", "‹str(y+W[1])›", "‹str(y+W[2])›"], r"The term is ‹n_› years from the filing. The answer is <span class='ans'>‹str(y+n_)›</span>.")
@c.t(6)
def cpy(r):
    b = r.randint(1930, 1985); a = r.randint(45, 90); d_ = b + a; w = d_ - r.randint(3, 30); return Mc(r"An author was born in ‹str(b)›, wrote a book in ‹str(w)› and died in ‹str(d_)›. Until the end of which year does the Philippine copyright normally last?", ["‹str(d_+50)›", "‹str(w+50)›", "‹str(d_+20)›", "‹str(d_+70)›"], r"The term is the life of the author and 50 years after the death. The answer is <span class='ans'>‹str(d_+50)›</span>.")
@c.t(6)
def roy(r):
    n_, p, t, F_ = r.choice([2000, 5000, 8000, 12000, 20000]), r.choice([200, 350, 500, 800, 1500]), r.choice([2, 3, 4, 5]), r.choice([50, 100, 200]) * 1000; k = r.random() < .5; v = n_ * p * t / 100; return Pm(r"A maker sells ‹cm(n_)› units at ₱‹cm(p)› and pays a royalty of ‹t›% of the sales. Find the royalty.", v, [n_ * t, n_ * p, v / 10, v * 2], r"\(‹gr(n_)›(‹p›)(‹t/100›)\). The answer is ‹ANS›.") if k else Pm(r"A license costs ₱‹cm(F_)› at the start and ‹t›% of the sales. The maker sells ‹cm(n_)› units at ₱‹cm(p)›. Find the total that the inventor receives.", F_ + v, [v, F_, F_ + n_ * t, F_ + v * 2], r"\(‹gr(F_)›+‹gr(n_)›(‹p›)(‹t/100›)\). The answer is ‹ANS›.")
c.cases(6, "Which protection fits best: {}?", {"Patent": "a new way to cancel echo in a radio circuit|a new battery chemistry that is not obvious", "Utility model": "a small, new and useful change of a clamp, with no inventive step", "Industrial design": "the special curved look of a lamp|the outer shape of a new speaker", "Trademark": "the logo of your startup|the name of your phone", "Copyright": "the source code of your app|a training video|the user manual", "Trade secret": "a list of process settings that nobody can see from the product", "Layout design": "the topography of a new integrated circuit"}, "The best fit is: {k}.")
c.cases(6, "Which condition of a patent fails here: {}?", {"Novelty": "the same device was described in a journal five years ago|a rival sold the same product last year", "Inventive step": "any engineer would do the same change without thinking", "Industrial applicability": "the machine needs more energy out than in and can never work", "Patentable subject matter": "the claim is only a mathematical formula|the claim is a new way to play a card game"}, "The problem is: {k}.")
c.cases(6, "What is this act: {}?", {"Licensing": "you let a factory use your patent for 3% of its sales", "Assignment": "you sell your patent to a company forever", "Infringement": "a shop copies your patented pump and sells it without asking", "Fair use": "a teacher shows two lines of a book in class to discuss them", "Non-disclosure agreement": "a partner signs a promise to keep your design secret"}, "This is: {k}.")
c.cases(6, "Who normally owns the right: {}?", {"The employer": "an engineer hired to design antennas invents an antenna at work|a staff programmer writes the code that is part of the job", "The employee": "a cashier invents a new pump at home", "The creator keeps the copyright": "a freelance artist draws a paid picture with no written agreement on copyright", "The person who paid": "a company pays an outside inventor to make an invention, and that inventor gets a patent under this contract"}, "The answer is: {k}.")

c.module(7, "Business plan and execution", "Business plan", "Open entrepreneurship course notes; DTI, SEC, BIR steps (overview)", r"""
Write the parts of a business plan and a short pitch
Choose a legal form and list the steps of registration
Build a team and share the equity
Compute burn rate, runway and vesting
""", r"""
Burn rate :: B=\text{money out}-\text{money in}
Runway :: T=\frac{\text{cash}}{B}
Vested shares :: V=\text{grant}\times\frac{\text{months worked}}{\text{total months}}
Tasks done :: P=\frac{\text{done}}{\text{planned}}\times100
Break-even month :: n=\frac{\text{start cost}}{\text{net cash for one month}}
""", r"""
# 7.1 The business plan
A plan makes you think and helps others to trust you. Keep it short and true.
| Part | Content
| Executive summary | the whole plan on one page. Write it **last**, put it first
| Company | mission, legal form, team
| Problem and product | what it does, state of the prototype, IP
| Market | customers, size, competitors
| Marketing and sales | price, channel, promotion
| Operations | how it is made and delivered
| Team | who does what, who is missing
| Finance | sales forecast, cash flow, break-even, money needed
| Risks | what can go wrong, and the plan for it
A **pitch deck** has about 10 slides. An **elevator pitch** takes 30 to 60 seconds: problem, solution, for whom, why you, what you ask for.

# 7.2 Legal forms in the Philippines
| Form | Register with | Owners | Debts of the business
| Sole proprietorship | DTI | one | the owner pays with **personal** property too
| Partnership | SEC | two or more | general partners are liable too
| Corporation | SEC | two to 15 incorporators | only the money put in (**limited liability**)
| One person corporation (OPC) | SEC | **one** | limited; a nominee is named
| Cooperative | CDA | 15 or more members | limited
The Revised Corporation Code (RA 11232) allows an OPC and gives a corporation a perpetual life, unless its papers say otherwise.
!register | Usual steps to register a business. | 540
Employers also register with **SSS, PhilHealth and Pag-IBIG**. Some products need more: NTC for radio devices, FDA for medical devices. Rules and fees change, so check with the offices.

# 7.3 Help for startups
- **RA 11337**, the Innovative Startup Act (2019): grants and help from DOST, DTI and DICT, startup visas.
- **RA 9178**, BMBE law: a business with assets up to ₱3 million (without land) can be free of income tax on its operations.
- **Incubator:** space, mentors and time for early teams. **Accelerator:** a short, hard program with a group of startups, often for a small share.
- **Technology business incubators** at universities.

# 7.4 The team
Good teams mix skills: one who **builds**, one who **sells**, one who **manages**. Write a **founders' agreement**: roles, shares, IP, what happens if one leaves.
@Vested shares
**Vesting** gives the shares over time, often **4 years with a one-year cliff**: who leaves in the first year gets nothing.
ex: a founder leaves
2,000,000 shares, 48 months, 1-year cliff. She leaves after 18 months.
$ V&=2\,000\,000\left(\frac{18}{48}\right)=750\,000
ans: 750,000 shares

# 7.5 Execution
Break the plan into **milestones** with dates, one owner for each task, and money to the next milestone. Many teams work in **sprints** of two weeks (agile).
@Tasks done
@Burn rate
@Runway
!runway | Cash falls until new money or profit comes. | 480
Look for new money when 6 to 9 months of runway are left, because raising money takes time.
@Break-even month

tip: Key ideas
- Summary: written last, read first.
- Corporation: the owners risk only what they put in.
- Runway = cash ÷ net burn.

trap:
- Using all spending as the burn rate when there is income.
- Equal shares without vesting.
- Registering the name with DTI and thinking that it is a trademark.
""", r"""
Which part of a business plan is written last but read first? :: Executive summary :: Market :: Finance :: Risks :: One page.
How long is an elevator pitch? :: 30 to 60 seconds :: 10 minutes :: 1 hour :: 1 day :: Short.
Which part shows the money needed? :: Finance :: Operations :: Company :: Market :: Forecast and cash flow.
Where do you register the name of a sole proprietorship? :: DTI :: SEC :: CDA :: IPOPHL :: Department of Trade and Industry.
Where do you register a corporation? :: SEC :: DTI :: CDA :: LTO :: Securities and Exchange Commission.
Where do you register a cooperative? :: CDA :: SEC :: DTI :: BIR :: Cooperative Development Authority.
Which office gives the tax number and the authority to print receipts? :: BIR :: SSS :: DTI :: SEC :: Bureau of Internal Revenue.
Which form has one owner and limited liability? :: One person corporation :: Sole proprietorship :: Partnership :: Cooperative :: RA 11232.
In a sole proprietorship, the owner pays the debts :: with personal property too :: only with the shop :: never :: with public money :: Unlimited liability.
What does limited liability mean? :: Owners lose at most what they put in :: The company pays no debt :: The company has few products :: Owners pay all debts :: Corporation.
Who gives the mayor's permit? :: The city or municipality :: The DTI :: The SEC :: The IPOPHL :: Local government.
Which office approves radio devices? :: NTC :: FDA :: CDA :: SSS :: National Telecommunications Commission.
Which law is the Innovative Startup Act? :: RA 11337 :: RA 8293 :: RA 9003 :: RA 11232 :: 2019.
What is the asset limit of a BMBE (without land)? :: ₱3 million :: ₱100,000 :: ₱15 million :: ₱100 million :: RA 9178.
A short, hard program for a group of startups is an :: accelerator :: incubator :: auditor :: exchange :: Often for a small share.
What does vesting do? :: Gives the shares over time :: Doubles the shares :: Sells the shares :: Ends the company :: Protects the team.
With a one-year cliff, a founder who leaves after 8 months gets :: nothing :: 8/48 of the shares :: half :: all shares :: Before the cliff.
What should a founders' agreement say? :: Roles, shares, IP, what if one leaves :: The color of the logo :: The names of customers only :: Nothing about money :: Before problems come.
What is the burn rate? :: Net cash that goes out each month :: Sales of each month :: Heat of a chip :: Number of new users :: Money out − money in.
What is the runway? :: Months until the cash is gone :: The way to the customer :: The length of the pitch :: The time for a patent :: Cash ÷ burn.
A company has positive cash flow each month. Its runway is :: endless at this rate :: zero :: one month :: twelve months :: No burn.
What is a milestone? :: A result with a date :: A daily task :: A type of loan :: A kind of share :: Such as "first 100 paying users".
Is a DTI business name the same as a trademark? :: No, you register the mark with IPOPHL :: Yes, always :: Yes, for ten years :: Only in Manila :: Two different rights.
Which team is strongest? :: One builds, one sells, one manages :: Three people with the same skill :: Only friends :: Only investors :: Mixed skills.
A two-week cycle of work in agile is a :: sprint :: cliff :: runway :: pivot :: Then review.
What should the risk part of a plan have? :: The risks and what you will do :: Nothing, to look strong :: Only the weather :: Only the names of rivals :: Honest.
""")
@c.t(7)
def run(r):
    C, o, i = r.choice([600, 900, 1200, 1800, 2400, 3000, 4500]), r.choice([150, 200, 250, 300, 350]), r.choice([40, 50, 60, 80, 100]); B = o - i; return N(r"A startup has ₱‹cm(C*1000)› in the bank. It spends ₱‹o›,000 a month and earns ₱‹i›,000 a month. Find its runway.", C / B, [C / o if i else C / o / 2, C / (o + i) if i else C / o * 1.5, C / max(i, 40)], "months", r"The burn is \(‹o›-‹i›=‹B›\) thousand pesos a month. \(\frac{‹C›}{‹B›}\) months. The answer is ‹ANS›.")
@c.t(7)
def cut(r):
    C, o, i, p = r.choice([1200, 1800, 2400, 3600]), r.choice([240, 300, 400]), r.choice([40, 60, 100]), r.choice([10, 20, 25]); a, b = C / (o - i), C / (o * (1 - p / 100) - i); return N(r"A startup has ₱‹cm(C*1000)›, spends ₱‹o›,000 and earns ₱‹i›,000 a month. It cuts the spending by ‹p›%. How many months of runway does it gain?", b - a, [b, a, a * p / 100], "months", r"Before: \(\frac{‹C›}{‹o-i›}=‹a›\). After: \(\frac{‹C›}{‹o*(1-p/100)›-‹i›}=‹b›\). The difference is ‹ANS›.")
@c.t(7)
def vst(r):
    G, m = r.choice([400, 600, 1000, 1200, 2400]) * 1000, r.choice([6, 9, 11, 15, 18, 24, 30, 36, 42]); v = G * m // 48 if m >= 12 else 0; return I(r"A founder gets ‹cm(G)› shares that vest each month over 48 months with a 12-month cliff. She leaves after ‹m› months. How many shares does she keep?", v, [G * m // 48 if m < 12 else G * (m - 12) // 48, G, G // 4, G * m // 36], "shares", r"\(‹gr(G)›\left(\frac{‹m›}{48}\right)\). The answer is ‹ANS›." if m >= 12 else r"She leaves before the cliff of 12 months. The answer is ‹ANS›.")
@c.t(7)
def bem(r):
    S, a, b = r.choice([240, 300, 480, 600, 900]), r.choice([80, 100, 120, 150, 200]), r.choice([30, 40, 50, 60]); return N(r"A project costs ₱‹S›,000 to start. Then it brings ₱‹a›,000 a month and costs ₱‹b›,000 a month. After how many months is the start cost paid back?", S / (a - b), [S / a, S / b, S / (a + b)], "months", r"\(\frac{‹S›}{‹a›-‹b›}\) months. The answer is ‹ANS›.")
@c.t(7)
def mls(r): a, t, w = r.choice([40, 50, 60, 80, 120]), r.choice([.25, .3, .4, .5, .6]), r.choice([8, 10, 12, 16]); d_ = round(a * t); h = round(w * r.choice([.5, .6, .75])); v = d_ / h; return N(r"A sprint plan has ‹a› tasks for ‹w› weeks. After ‹h› weeks, ‹d_› tasks are done. At this speed, how many weeks does the whole plan take?", a / v, [w, a / v - h, h + (a - d_) / a * w], "weeks", r"The speed is \(\frac{‹d_›}{‹h›}=‹v›\) tasks a week. \(\frac{‹a›}{‹v›}\) weeks. The answer is ‹ANS›.")
c.cases(7, "Which legal form fits: {}?", {"Sole proprietorship": "one person opens a repair shop, registers with the DTI, and is liable with everything", "Partnership": "two engineers sign articles, share the profit, and are both liable", "Corporation": "five founders want limited liability and plan to sell shares to investors", "One person corporation": "one founder wants limited liability without partners", "Cooperative": "20 farmers own a store together, each with one vote"}, "The form is: {k}.")
c.cases(7, "Which office do you need: {}?", {"DTI": "register the business name of your one-man shop", "SEC": "register a new corporation", "BIR": "get a tax registration and receipts", "City hall": "get a mayor's permit", "IPOPHL": "protect the logo", "SSS": "register your first worker for social security", "NTC": "get type approval for a radio transmitter"}, "You go to: {k}.")
c.cases(7, "Which part of the business plan is this: {}?", {"Executive summary": "one page with the whole story", "Market": "number of customers, rivals and trends", "Marketing and sales": "price, channels and how people will hear about it", "Operations": "who makes the boards, how many a week, where they are tested", "Finance": "cash flow for three years and the money that you ask for", "Risks": "what you do if the main supplier fails", "Team": "the skills of the founders and the missing roles"}, "The part is: {k}.")

c.module(8, "Financial analysis, accounting basics and raising capital", "Finance and capital", "Open finance course notes; NIRC as amended by TRAIN and CREATE (overview)", r"""
Read an income statement, a balance sheet and a cash flow
Compute gross profit, break-even, tax and return
Compare the sources of money
Compute valuation and dilution
""", r"""
Gross profit :: GP=\text{sales}-\text{cost of goods sold}
Net income :: NI=GP-\text{operating cost}-\text{interest}-\text{tax}
Break-even quantity :: Q=\frac{FC}{p-v}
Return on investment :: ROI=\frac{\text{gain}-\text{cost}}{\text{cost}}\times100
Post-money valuation :: V_{post}=V_{pre}+I
Share of the investor :: s=\frac{I}{V_{post}}
Share after dilution :: s'=s\,(1-s_{new})
Ending cash :: C_1=C_0+\text{cash in}-\text{cash out}
Straight-line depreciation :: d=\frac{\text{cost}-\text{salvage}}{\text{years}}
""", r"""
# 8.1 Accounting basics
**Assets = Liabilities + Equity.** Each transaction changes at least two accounts, so the equation always holds (**double entry**).
| Rises with a debit | Rises with a credit
| assets, expenses | liabilities, equity, income
- **Cash basis:** write it when the money moves.
- **Accrual basis:** write it when it is earned or owed.
A sale on credit gives **income today** but **cash later**.

# 8.2 Income statement
@Gross profit
@Net income
!income | From sales to net income. | 480
@Straight-line depreciation
Depreciation is a cost, but no cash leaves the company in that year.
**Fixed costs** do not change with the output (rent). **Variable costs** do (parts).
@Break-even quantity
where: FC = fixed cost ; p = price ; v = variable cost of one unit

# 8.3 Cash flow
Three parts: **operating**, **investing**, **financing**.
@Ending cash
Startups die from lack of **cash**, not from lack of profit on paper.

# 8.4 Taxes in the Philippines (overview)
| Tax | Rule
| Self-employed, sales up to ₱3 million | may choose **8%** of the sales above ₱250,000
| Corporation | 25% of the taxable income
| Small corporation (taxable income up to ₱5 million, assets up to ₱100 million without land) | 20%
| VAT | 12%, if the yearly sales are above ₱3 million
Tax rules change. Ask an accountant or check the BIR before you decide.

# 8.5 Return
@Return on investment
ex: a small device company
Sales ₱5,000,000, cost of goods ₱3,000,000, operating cost ₱1,200,000, tax 20%.
In thousand pesos:
$ GP&=5000-3000=2000
$ \text{before tax}&=2000-1200=800
$ NI&=800(1-0.20)=640
ans: ₱640,000

# 8.6 Sources of money
| Source | You give | Stage
| Own money (**bootstrapping**) | nothing | idea
| Family and friends | trust | idea
| Grant (DOST and others) | reports | prototype
| Crowdfunding | product, reward or share | first sales
| **Angel investor** | share | seed
| **Venture capital** (VC) | a larger share, seat on the board | growth
| Bank loan | interest and collateral | steady income
| **IPO** | shares to the public | large company
**Debt** must be paid back, but you keep the company. **Equity** is not paid back, but you share the company.
A **convertible note** is a loan that turns into shares at the next round.
!rounds | Stages of funding. | 540

# 8.7 Valuation and dilution
@Post-money valuation
where: V_{pre} = value before the money ; I = investment
@Share of the investor
@Share after dilution
where: s = old share ; s_{new} = share sold in the new round
ex: a seed round
Pre-money ₱16 million, investment ₱4 million.
$ V_{post}&=16+4=20
$ s&=\frac{4}{20}=20\%
ans: the investor gets 20%. A founder with 50% now has 0.5(0.8) = 40%
Investors do a **due diligence** (a deep check) before they pay. The **term sheet** lists the main points of the deal. An **exit** is how investors get money back: a sale of the company or an IPO.

tip: Key ideas
- Profit is not cash.
- Investor share = investment ÷ post-money.
- Debt: pay back. Equity: share.

trap:
- Dividing by the pre-money value.
- Subtracting the new share from the old. Multiply by what is left.
- Counting a loan as income.
""", r"""
Which equation always holds? :: Assets = liabilities + equity :: Assets = sales − cost :: Cash = profit :: Equity = sales + tax :: Double entry.
Which account rises with a debit? :: Assets :: Liabilities :: Equity :: Income :: Also expenses.
In the accrual basis, a sale is recorded when :: it is earned :: the cash arrives :: the year ends :: the tax is paid :: Not when paid.
You sell on credit today. What do you get today? :: Income but no cash :: Cash but no income :: Both :: Neither :: Cash comes later.
Sales minus cost of goods sold is the :: gross profit :: net income :: equity :: cash flow :: First line of profit.
Which one is a fixed cost? :: Rent :: Resistors in each board :: Shipping of each unit :: Packaging of each unit :: Does not change with the output.
Which one is a variable cost? :: Parts of each unit :: Office rent :: Yearly license :: Salary of the president :: Grows with the output.
Why is depreciation special? :: It is a cost without cash going out :: It is a tax :: It is income :: It is a loan :: Spread over years.
Which cash flow is the purchase of a machine? :: Investing :: Operating :: Financing :: Taxing :: Long-term asset.
Which cash flow is a new bank loan? :: Financing :: Operating :: Investing :: Selling :: Money from lenders.
Why do many startups fail on paper with a profit? :: They run out of cash :: They have too many assets :: They pay no tax :: They have a patent :: Cash is king.
The regular income tax rate of a corporation in the Philippines is :: 25% :: 12% :: 8% :: 35% :: CREATE law.
A freelancer with sales below ₱3 million may choose a tax of :: 8% :: 12% :: 25% :: 1% :: On sales above ₱250,000.
The usual VAT rate is :: 12% :: 10% :: 20% :: 8% :: Philippines.
Money from your own savings and early sales is :: bootstrapping :: venture capital :: an IPO :: a bond :: No outside owner.
A rich person who puts own money in a young company is an :: angel investor :: auditor :: underwriter :: assessor :: Seed stage.
A fund that puts the money of others in fast-growing companies is a :: venture capital firm :: commercial bank :: cooperative :: pawnshop :: For a share.
Which money does not need to be paid back and takes no share? :: A grant :: A loan :: Venture capital :: A bond :: From DOST, for example.
Which money must be paid back with interest? :: Debt :: Equity :: Grant :: Own savings :: Loan.
A loan that turns into shares later is a :: convertible note :: grant :: patent :: dividend :: Common at the seed stage.
The first sale of shares to the public is an :: IPO :: MVP :: OPC :: NDA :: Initial public offering.
The value of a company after the investment is the :: post-money valuation :: pre-money valuation :: book value :: runway :: Pre + investment.
When new shares are sold, the percent of the old owners :: falls :: rises :: stays equal :: becomes zero :: Dilution.
What is due diligence? :: A deep check before the deal :: A payment of tax :: A late fee :: A kind of share :: By the investor.
What does a term sheet have? :: The main points of the deal :: The school grades :: All source code :: The daily sales :: Before the contract.
What is an exit for an investor? :: A sale of the company or an IPO :: Leaving a meeting :: A fire door :: A new loan :: Money back.
""")
@c.t(8)
def inc(r):
    S = r.choice([2000, 3000, 4000, 5000, 8000]); a, b, t = r.choice([.4, .5, .55, .6]), r.choice([.15, .2, .25, .3]), r.choice([20, 25]); C, O = round(S * a), round(S * b); G = S - C; B = G - O; k = r.randint(0, 2); Q_ = r"A company has sales of ₱‹cm(S*1000)›, a cost of goods sold of ₱‹cm(C*1000)› and operating costs of ₱‹cm(O*1000)›. "; return [Pm(Q_ + "Find the gross profit.", G * 1000, [B * 1000, C * 1000 + 1, (S - O) * 1000, S * 1000], r"\(‹gr(S*1000)›-‹gr(C*1000)›\). The answer is ‹ANS›."), Pm(Q_ + r"The tax rate is ‹t›%. Find the net income.", B * 1000 * (1 - t / 100), [B * 1000, G * 1000 * (1 - t / 100), B * 10 * t, G * 1000], r"In thousands, before tax: \(‹S›-‹C›-‹O›=‹B›\). \(‹gr(B*1000)›(1-‹t/100›)\). The answer is ‹ANS›."), N(Q_ + "Find the gross margin.", G / S * 100, [C / S * 100 if a != .5 else 25, B / S * 100, G / C * 100], r"\%", r"\(\frac{‹S›-‹C›}{‹S›}\times100\). The answer is ‹ANS›.")][k]
@c.t(8)
def valn(r):
    P, I_ = r.choice([(6, 2), (8, 2), (12, 3), (16, 4), (15, 5), (18, 2), (20, 5), (24, 6), (30, 10), (36, 4), (45, 5), (9, 1)]); s = I_ / (P + I_) * 100; k = r.randint(0, 2); f = r.choice([40, 50, 60, 70, 80, 100]); return [N(r"A startup has a pre-money valuation of ₱‹P› million. An investor puts in ₱‹I_› million. Find the share of the investor.", s, [I_ / P * 100, 100 - s, s / 2], r"\%", r"\(\frac{‹I_›}{‹P›+‹I_›}\times100\). The answer is ‹ANS›."), N(r"An investor pays ₱‹I_› million for ‹f'{s:.4g}'›% of a startup. Find the pre-money valuation in million pesos.", P, [P + I_, I_ * s / 100, P + 2 * I_], "", r"\(\frac{‹I_›}{‹s/100›}-‹I_›\). The answer is ‹ANS›."), N(r"A founder owns ‹f›% of a startup with a pre-money valuation of ₱‹P› million. An investor puts in ₱‹I_› million for new shares. Find the new share of the founder.", f * (1 - s / 100), [f - s if f - s > 0 else f / 2, f, f * s / 100], r"\%", r"The investor gets \(\frac{‹I_›}{‹P+I_›}=‹s/100›\). \(‹f›(1-‹s/100›)\). The answer is ‹ANS›.")][k]
@c.t(8)
def dil(r): a, b, c0 = r.choice([100, 60, 50, 40]), r.choice([10, 15, 20, 25]), r.choice([10, 20, 25, 30]); return N(r"A founder has ‹a›% of a company. Two funding rounds sell ‹b›% and then ‹c0›% as new shares. Find the share of the founder at the end.", a * (1 - b / 100) * (1 - c0 / 100), [a - b - c0 if a - b - c0 > 0 else a / 3, a * (1 - (b + c0) / 100) * .93, a * b * c0 / 1e4], r"\%", r"\(‹a›(1-‹b/100›)(1-‹c0/100›)\). The answer is ‹ANS›.")
@c.t(8)
def bev(r):
    F_, p, v = r.choice([60, 90, 120, 180, 300]) * 1000, r.choice([600, 800, 1000, 1500]), r.choice([200, 300, 400, 450]); X = r.choice([30, 60, 90]) * 1000; k = r.random() < .6; X = 0 if k else X; q = math.ceil((F_ + X) / (p - v) - 1e-9); return I(r"A device sells for ₱‹cm(p)› and has a variable cost of ₱‹v›. The fixed costs are ₱‹cm(F_)› a month. ‹'How many units are needed to break even?' if k else f'How many units give a profit of ₱{X:,}?'›", q, [math.ceil((F_ + X) / p), math.ceil((F_ + X) / v), math.ceil((F_ + X) / (p + v))], "units", r"\(\frac{‹gr(F_+X)›}{‹p›-‹v›}\), rounded up. The answer is ‹ANS›.")
@c.t(8)
def tax(r):
    S, k = r.choice([600, 850, 1000, 1250, 1500, 2000, 2400]) * 1000, r.random() < .6; B, big = r.choice([(800, 0), (2000, 0), (4000, 0), (6000, 1), (9000, 1), (12000, 1)]); return Pm(r"A freelance engineer has sales of ₱‹cm(S)› in a year and chooses the 8% tax on the sales above ₱250,000. Find the tax.", .08 * (S - 250000), [.08 * S, .12 * S, .25 * (S - 250000), .08 * 250000], r"\(0.08(‹gr(S)›-250\,000)\). The answer is ‹ANS›.") if k else Pm(r"A corporation has a taxable income of ₱‹cm(B*1000)› ‹'and total assets of ₱20 million without land (rate 20%)' if not big else '(rate 25%)'›. Find its income tax.", B * 1000 * (.25 if big else .2), [B * 1000 * (.2 if big else .25), B * 1000 * .12, B * 1000 * .08, B * 1000 * .3], r"\(‹gr(B*1000)›(‹.25 if big else .2›)\). The answer is ‹ANS›.")
@c.t(8)
def roi(r):
    C, g, y = r.choice([200, 400, 500, 800, 1000]), r.choice([1.15, 1.2, 1.4, 1.5, 1.8, 2.5]), r.choice([1, 2, 3]); G = round(C * g); return N(r"You invest ₱‹cm(C*1000)› and get back ₱‹cm(G*1000)›. Find the return on investment.", (G - C) / C * 100, [G / C * 100, (G - C) / G * 100, C / G * 100], r"\%", r"\(\frac{‹G›-‹C›}{‹C›}\times100\). The answer is ‹ANS›.")
@c.t(8)
def csh(r): c0, a, b, l, m = r.choice([50, 80, 120, 200]), r.choice([300, 400, 500]), r.choice([250, 330, 420]), r.choice([0, 100, 150]), r.choice([40, 60, 90]); v = c0 + a + l - b - m; assert v > 20; return Pm(r"A company starts the month with ₱‹c0›,000 in cash. Customers pay ₱‹a›,000. It pays ₱‹b›,000 for parts and salaries and ₱‹m›,000 for a machine‹f', and it gets a loan of ₱{l},000' if l else ''›. Find the cash at the end.", v * 1000, [(v + m) * 1000, (a - b) * 1000 if a > b else (a + b) * 1000, (v - c0) * 1000 if v > c0 * 1.1 else (v + c0) * 1000, (c0 + a - b - m) * 1000 if l else (v + b) * 1000], r"In thousands: \(‹c0›+‹a›‹f'+{l}' if l else ''›-‹b›-‹m›=‹v›\). The answer is ‹ANS›.")
c.cases(8, "Which source of money is this: {}?", {"Bootstrapping": "the founders use their savings and the first sales", "Grant": "a government agency pays for the prototype and asks only for reports", "Angel investor": "a retired engineer puts ₱1 million of her own money in the startup for 10%", "Venture capital": "a fund invests ₱50 million and takes a seat on the board", "Crowdfunding": "800 people on a website pay early for the first units", "Bank loan": "the company gets ₱2 million and gives its machine as collateral", "IPO": "the shares are sold on the stock exchange for the first time"}, "It is: {k}.")
c.cases(8, "Which part of the cash flow statement is this: {}?", {"Operating": "customers pay their bills|the company pays salaries", "Investing": "the company buys a pick-and-place machine|the company sells an old van", "Financing": "an investor buys new shares|the company pays back a loan"}, "It is the part: {k}.", extra=("Not a cash flow",))
c.cases(8, "What is this item in the books: {}?", {"Asset": "stock of finished sensors|money that customers owe you", "Liability": "a bill from a supplier that you have not paid|a bank loan", "Equity": "the money that the founders put in for shares", "Income": "sales of the month", "Expense": "the rent of the office|the electric bill of the month"}, "It is: {k}.")
