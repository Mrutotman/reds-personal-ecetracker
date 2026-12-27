from laws_core import *

c.module(4, "Practicing the ECE profession", "Practice", "RA 9292, Secs. 5, 28, 29; Civil Code, Arts. 1713 to 1731; RA 12009", r"""
Name the ways to practice and the services an engineer may offer
Compute professional fees by different methods
Follow a project from proposal to acceptance
Tell what must be signed, sealed and kept
""", r"""
Percentage fee :: \text{fee}=\text{rate}\times\text{project cost}
Cost plus a fee :: \text{fee}=S\,m+E+F
Per diem :: \text{fee}=\text{rate per day}\times\text{days}+\text{expenses}
Progress billing :: \text{amount due}=W-A-R
Retention money :: \text{retention}=\text{rate}\times\text{billing}
Value-added tax :: \text{VAT}=12\%\times\text{price before VAT}
""", r"""
A license is the start of a career, not the end. This module is about how engineers work: as employees, as consultants and as contractors, and the papers and fees that go with it.

# 4.1 Ways to practice
| Way | Works for | Remember
| Employment | one employer, for a salary | the company owns the work; labor laws protect you
| Consulting (private practice) | clients, for a fee | needs a **PECE** license, PTR and BIR registration
| Contracting | clients, for a contract price | the company needs a **PCAB** license for construction work
| Teaching and research | schools, institutes | also a practice under RA 9292
| Government service | the public | civil service rules and RA 6713 apply
| Business | customers | a technology start-up, sales, services
**Fields** include telecommunications, broadcast, semiconductor and board manufacturing, instrumentation and control, data centers, networks, biomedical equipment, security systems, avionics and software.

# 4.2 Professional services
1. **Consultation** and expert advice, also as an expert witness in court.
2. **Feasibility study**: is the project possible, and is it worth its cost?
3. **Design**: plans, specifications, bill of materials and estimate.
4. **Supervision** of installation, with testing and commissioning.
5. **Inspection and appraisal.**
6. **Management** of projects and operations.
!project | The normal life of a project. | 620

# 4.3 Professional fees
There are several fair ways to charge. The method and the amount are written in the contract.
**Percentage of the project cost.** Simple, for design work. The rate goes down when the project is larger.
@Percentage fee
**Cost plus.** Good when the size of the work is not yet clear.
@Cost plus a fee
where: S = salaries ; m = multiplier, often 2 to 3, that covers overhead and profit ; E = other expenses ; F = fixed fee
**Per diem** (by the day). For short visits, testimony and advice.
@Per diem
**Lump sum**: one price for a well-defined work. **Retainer**: a fixed amount each month, so that the engineer can be called at any time.
ex: comparing two offers
A design is offered at 6% of a ₱4,000,000 project, or at ₱9,000 a day for 25 days plus ₱20,000 of expenses.
$ \text{percentage}&=0.06(4\,000\,000)=240\,000
$ \text{per diem}&=9\,000(25)+20\,000=245\,000
ans: ₱240,000 and ₱245,000. The percentage fee is a little lower.
Fees must be fair. Offering a very low price only to take a project from a colleague is against the spirit of the code.

# 4.4 The contract for a project
**Contract for a piece of work** (Civil Code, Arts. 1713 to 1731): the contractor promises a **result** for a price. In an **employment contract** the person promises work under the **control** of the employer. The test of control tells them apart.
**Documents:** agreement, general and special conditions, plans, specifications, bill of quantities, schedule, bonds.
| Term | Meaning
| Bid bond | the bidder will sign if he wins
| Performance bond | the contractor will finish the work
| Surety bond for the advance | the advance payment will be returned if it is not used
| Warranty | defects will be repaired for a period after acceptance
| Variation (change) order | a written change of the work or of the price
| Liquidated damages | a fixed amount for each day of delay
Payments follow the work. A part is kept back until the work is accepted.
@Progress billing
where: W = value of the work done ; A = part of the advance that is recovered ; R = retention
@Retention money
@Value-added tax
ex: a progress billing
Work done this month is worth ₱600,000. The advance is recovered at 15% and the retention is 10%.
$ \text{advance}&=0.15(600\,000)=90\,000
$ \text{retention}&=0.10(600\,000)=60\,000
$ \text{due}&=600\,000-90\,000-60\,000=450\,000
ans: ₱450,000, before taxes
**Government projects** are awarded by public bidding under the procurement law. RA 9184 (2003) was replaced by the **New Government Procurement Act, RA 12009 (2024)**.

# 4.5 Plans, signature and seal
- Electronics plans, specifications and reports need the signature and **dry seal of a PECE**, with PTR and APO numbers on **every sheet** (RA 9292, Sec. 29).
- An ECE may prepare the plans, under the PECE who answers for them.
- Electrical plans need a **Professional Electrical Engineer** under RA 7920. Do not cross into another profession.
- After installation, draw the **as-built plans**.
- Keep an engineering **logbook**: dated, signed, in ink. It is good evidence for a patent or a dispute.

# 4.6 Intellectual property
RA 8293, the Intellectual Property Code:
| Right | Protects | Term
| Patent | a new and useful invention | 20 years from filing
| Utility model | a smaller, practical improvement | 7 years from filing
| Industrial design | the look of a product | 5 years, renewable twice
| Trademark | a brand or logo | 10 years, renewable
| Copyright | a work, including software | life of the author plus 50 years

tip: Key ideas
- Consulting and sealing need a PECE.
- Choose the fee method that fits how clear the work is.
- Every change of the work needs a written variation order.
- As-built plans show what was really installed.

trap:
- Starting work before the contract is signed.
- Taking the retention from the wrong amount.
- Forgetting VAT in the offer.
- Signing electrical plans as an electronics engineer.
""", r"""
Offering consulting services to the public needs a :: PECE license :: ECT license :: TESDA certificate :: board of directors :: RA 9292, Section 5.
In a contract for a piece of work, the contractor promises :: a result :: his time :: obedience :: a salary :: In employment, the worker is under the employer's control.
The main test for an employer-employee relationship is :: control :: age :: distance :: price :: Who decides how the work is done?
A study that answers "is this project possible and worth its cost?" is a :: feasibility study :: as-built plan :: progress report :: punch list :: It comes before design.
A fixed monthly amount that keeps an engineer available is a :: retainer :: retention :: bond :: royalty :: Do not mix it up with retention money.
Money kept back from each billing until the work is accepted is :: retention :: retainer :: advance payment :: a bid bond :: It protects the owner.
Which bond promises that the contractor will finish the work? :: Performance bond :: Bid bond :: Payment order :: Retainer :: It is posted before the work starts.
A written change of the scope or price of a contract is a :: variation order :: punch list :: warranty :: purchase request :: Never rely on a verbal change.
Drawings that show what was really installed are :: as-built plans :: concept sketches :: shop drawings :: bid plans :: They are made at the end.
A company that does construction work, such as installing cabling in new buildings, needs a license from :: PCAB :: NTC :: PRC only :: CHED :: The Philippine Contractors Accreditation Board.
The present procurement law for government projects is :: RA 12009 :: RA 9292 :: RA 7920 :: RA 8981 :: It replaced RA 9184 in 2024.
Under which law are electrical plans signed? :: RA 7920 :: RA 9292 :: RA 7925 :: RA 8293 :: By a Professional Electrical Engineer.
A patent lasts for :: 20 years from filing :: 50 years :: 10 years from grant :: the life of the inventor :: RA 8293.
Which right protects the source code of a program? :: Copyright :: Trademark :: Industrial design :: Franchise :: Software is a literary work under RA 8293.
A logo of a company is protected as a :: trademark :: patent :: utility model :: copyright only :: For 10 years, renewable.
Which fee method fits a project whose size is still unclear? :: Cost plus a fee :: Lump sum :: Percentage of the final cost, paid at once :: Royalty :: Lump sum needs a well-defined work.
The PECE's signature and seal must appear on :: every sheet :: the first sheet only :: the last sheet only :: the envelope :: RA 9292, Section 29.
The list of small defects to be fixed before final acceptance is the :: punch list :: bill of materials :: logbook :: bid form :: It is made at the inspection.
An amount fixed in advance for each day of delay is called :: liquidated damages :: retention :: value-added tax :: per diem :: It is a penal clause.
The document that lists all parts with their quantities is the :: bill of materials :: as-built plan :: bid bond :: retainer :: It is part of the design output.
The value-added tax rate in the Philippines is :: 12% :: 10% :: 5% :: 15% :: It is added to the price.
Why should an engineering logbook be dated and signed? :: It may be used as evidence :: To make it look formal :: The BIR requires it :: To compute the salary :: For example in patent and contract disputes.
Which is a proper service of an electronics engineer in court? :: Expert witness :: Judge :: Prosecutor :: Notary :: He gives an opinion in his field.
Unless a contract says otherwise, inventions made by an employee as part of his regular duties belong to :: the employer :: the employee :: the government :: IECEP :: RA 8293, Section 30.
Teaching electronics engineering subjects in a university is :: part of the practice of the profession :: outside RA 9292 :: allowed only to technicians :: consulting work :: Section 5 includes teaching.
Which bond protects the owner when a winning bidder refuses to sign the contract? :: Bid bond :: Performance bond :: Warranty bond :: Fire insurance :: It is given with the offer.
Testing a finished system before it is handed over to the owner is called :: commissioning :: bidding :: retention :: appraisal :: It shows that the system meets the specifications.
In a percentage fee, the rate usually :: goes down as the project gets larger :: goes up as the project gets larger :: is always 10% :: is set by the contractor :: Large projects do not need proportionally more design work.
A receipt that shows payment of the yearly professional tax is the :: PTR :: SALN :: CPD :: IRR :: Its number is written beside the seal.
Who should answer for the design work of an unlicensed junior engineer? :: The PECE who supervises and seals it :: The junior alone :: Nobody :: The client :: Responsibility goes with the seal.
""")
c.cases(4, "Which method of charging is this: {}?", {"Percentage fee": "the designer gets 5% of the cost of the project", "Per diem": "the consultant is paid ₱12,000 for each day on site", "Retainer": "the firm pays ₱30,000 a month so the engineer can be called at any time", "Lump sum": "the whole design is offered at one fixed price of ₱350,000", "Cost plus": "the client pays the salaries times 2.5, the expenses and a fixed fee"}, "This is the {k} method.")
c.cases(4, "Which form of intellectual property protects this: {}?", {"Patent": "a new method of canceling echo in a receiver", "Trademark": "the name and logo of a router brand", "Copyright": "the text of an engineering manual|the source code of an app", "Industrial design": "the special outer shape of a loudspeaker", "Utility model": "a small practical improvement of a cable clip"}, "It is protected by {k}.")
c.cases(4, "In which stage of a project does this belong: {}?", {"Feasibility study": "comparing the cost and the benefit of three possible sites", "Design": "making the bill of materials and the specifications", "Bidding": "comparing the sealed offers of contractors", "Installation": "pulling and terminating the cables", "Commissioning": "testing the whole system before it is turned over"}, "The stage is {k}.")
@c.t(4)
def pfee(r):
    C_, t = r.choice([800000, 1500000, 2500000, 4000000, 6000000, 12000000]), r.choice([3, 4, 5, 6, 8, 10]); v = C_ * t / 100; return P("An engineer designs a ‹peso(C_)› system for a fee of ‹t›% of the project cost. Find the fee.", v, [C_ - v, v / 10, v * 1.12], "\\(‹t/100›(‹C_›)=\\) ‹ANS›.")
@c.t(4)
def cplus(r):
    s, m, e, f = r.choice([60000, 80000, 120000, 150000]), r.choice([1.5, 2, 2.5, 3]), r.choice([10000, 25000, 40000]), r.choice([30000, 50000, 75000]); v = s * m + e + f; return P("Salaries for a project are ‹peso(s)›, the multiplier is ‹m›, other expenses are ‹peso(e)› and the fixed fee is ‹peso(f)›. Find the total charge.", v, [(s + e) * m + f, s + e + f, s * m + f], "\\(‹s›(‹m›)+‹e›+‹f›=\\) ‹ANS›. The multiplier is for the salaries only.")
@c.t(4)
def pdiem(r):
    d, n, e = r.choice([5000, 8000, 10000, 15000]), r.choice([3, 5, 8, 12, 20]), r.choice([0, 6000, 12500, 20000]); v = d * n + e; return P("A consultant charges ‹peso(d)› a day. The job takes ‹n› days, with expenses of ‹peso(e)›. Find the bill.", v, [(d + e) * n if e else d * (n - 1), d * n if e else d * (n + 1), d * (n + 1) + e], "\\(‹d›(‹n›)+‹e›=\\) ‹ANS›.")
@c.t(4)
def bill(r):
    w, a, t = r.choice([200000, 400000, 750000, 1000000, 1600000]), r.choice([10, 15, 20]), r.choice([5, 10]); v = w * (100 - a - t) / 100; return P("Work worth ‹peso(w)› was done this month. ‹a›% is taken to recover the advance, and the retention is ‹t›%. Find the amount due, before taxes.", v, [w * (1 - a / 100), w * (1 - t / 100), w * (a + t) / 100], "\\(‹w›(1-‹a/100›-‹t/100›)=\\) ‹ANS›.")
@c.t(4)
def vat(r):
    p, k = r.choice([25000, 60000, 150000, 480000, 900000]), r.random() < .5; tot = p * 1.12
    return P("A quotation of ‹peso(p)› does not include VAT. How much will the client pay?" if k else "A client paid ‹peso(tot)›, with 12% VAT included. What was the price before VAT?", tot if k else p, [p * .12, p * .88, p * 1.1] if k else [tot * .88, tot * .12, tot - 12000 if tot > 2e5 else tot * .9], "\\(‹p›(1.12)=\\) ‹ANS›." if k else "\\(\\frac{‹round(tot)›}{1.12}=\\) ‹ANS›. Do not take 12% off the total.")

# ---------------------------------------------------------------- M5
c.module(5, "Other ECE statutes: telecom, privacy, cybercrime and NTC rules", "ECE statutes", "RA 7925, RA 12234, Act 3846, RA 10173, RA 10175, RA 8792", r"""
Explain the telecom policy law and what the 2025 Konektadong Pinoy Act changed
State the rights of a data subject and the duties of a controller
Classify cybercrimes, and name the parts of the law that were struck down
Describe the work of the NTC and the licensing of radio stations
""", r"""
Public ownership of a telco (RA 7925, Sec. 21) :: T: at least 30% of the common stock is offered to the public within 5 years
First telephone line (RA 7925, Sec. 20) :: T: within 2 months from application, or 3 months after service starts in the barangay, whichever is later
Data privacy principles (RA 10173, Sec. 11) :: T: transparency, legitimate purpose and proportionality
Large-scale privacy offense (Sec. 35) :: T: when at least 100 persons are harmed, the maximum penalty applies
Cyber version of an ordinary crime (RA 10175, Sec. 6) :: T: the penalty is one degree higher
Preservation of traffic data (Sec. 13) :: T: at least 6 months, which may be extended once by 6 months
Disclosure of data with a warrant (Sec. 14) :: T: within 72 hours from the order
Cybersecurity certificate (RA 12234, Sec. 9) :: T: within 2 years of registration
""", r"""
Electronics engineers build the networks that carry everybody's calls, data and secrets. This is why several laws deal directly with their work.

# 5.1 Radio Control Law: Act 3846 (1931)
No one may build or operate a radio **transmitting** station without a **license**. The work under this law is now done by the **National Telecommunications Commission (NTC)**: it classifies stations, assigns call letters and frequencies, inspects, and prevents interference. Stations are given a permit to buy or possess, a construction permit, and then a station license.

# 5.2 Public Telecommunications Policy Act: RA 7925 (1995)
Its aim is a reliable and affordable network everywhere, built mainly by the **private sector** in fair competition. The radio **spectrum is a scarce public resource**, given to those who will use it well.
| Entity | What it does
| Local exchange operator | telephone service in an area
| Inter-exchange carrier | long distance inside the country
| International carrier | service to other countries; must also build local lines
| Mobile radio operator | cellular service; must also build local lines within 3 years
| Paging | open competition
| Value-added service (VAS) provider | enhanced services over the network of others
**Franchise and CPCN.** Under RA 7925 a public telecom company needed two things: a **franchise** from Congress and a **certificate of public convenience and necessity (CPCN)** from the NTC.
**Interconnection** between networks is required, so that any subscriber can call any other.
**No single franchise** may be used for both telecommunications and broadcasting.
**Rights of the user (Sec. 20):** equal and reliable service, correct bills, and prompt action on complaints.
@First telephone line (RA 7925, Sec. 20)
Big telecom companies must let the public own a part.
@Public ownership of a telco (RA 7925, Sec. 21)

# 5.3 What changed: RA 11659 and RA 12234
- **RA 11659 (2022)** amended the Public Service Act. Telecommunications is no longer treated as a "public utility", so the 40% limit on foreign ownership does not apply to it, although it is still critical infrastructure with safeguards.
- **RA 12234, the Konektadong Pinoy Act (August 2025)** opens the market for **data transmission**. Data transmission industry participants (DTIPs) **register with the NTC**; those with international gateways or core networks need a separate authorization. The parts of RA 7925 and Act 3846 on franchises no longer apply to them.
- It also covers infrastructure sharing, a "dig once" policy, spectrum review, and service standards for speed, packet loss, jitter and latency.
- It asks for an audited level of security.
@Cybersecurity certificate (RA 12234, Sec. 9)
note: older reviewers say that every telecom company needs a franchise from Congress. For data transmission this is no longer true.

# 5.4 Data Privacy Act: RA 10173 (2012)
| Term | Meaning
| Personal information | anything from which a person can be identified
| Sensitive personal information | race, marital status, age, religion, politics, health, education, cases in court, government numbers, tax returns
| Privileged information | such as talks between lawyer and client
| Data subject | the person whose data are processed
| Controller (PIC) | decides why and how data are processed
| Processor (PIP) | processes data for a controller
Every use of personal data must follow three principles.
@Data privacy principles (RA 10173, Sec. 11)
**Rights of the data subject:** to be informed, to object, to access, to correct, to erase or block, to be paid for damages, to data portability, and to complain. The heirs may use them after the person's death.
**Duties of a controller:** organizational, physical and technical security; a Data Protection Officer; and quick notice of a dangerous breach to the **National Privacy Commission (NPC)** and to the persons affected. The rules of the NPC set **72 hours** from knowledge of the breach.
| Offense | Prison | Fine (₱)
| Unauthorized processing, personal | 1 to 3 years | 500,000 to 2,000,000
| Unauthorized processing, sensitive | 3 to 6 years | 500,000 to 4,000,000
| Improper disposal, personal | 6 months to 2 years | 100,000 to 500,000
| Unauthorized access or intentional breach | 1 to 3 years | 500,000 to 2,000,000
| Hiding a breach | 1.5 to 5 years | 500,000 to 1,000,000
| Malicious disclosure | 1.5 to 5 years | 500,000 to 1,000,000
@Large-scale privacy offense (Sec. 35)

# 5.5 Cybercrime Prevention Act: RA 10175 (2012)
!cyber | The three groups of cybercrime offenses. | 600
**Aiding** and **attempting** are also punished, one degree lower.
@Cyber version of an ordinary crime (RA 10175, Sec. 6)
Service providers have duties when the authorities ask for data.
@Preservation of traffic data (Sec. 13)
@Disclosure of data with a warrant (Sec. 14)
The NBI and the PNP enforce the law; the DOJ has an Office of Cybercrime.
**Disini v. Secretary of Justice (2014).** The Supreme Court declared these parts **void**: Section 4(c)(3) on unsolicited commercial messages (spam), Section 12 on real-time collection of traffic data, and Section 19 on blocking of data by the DOJ alone. Online libel stays valid for the **original author**, not for those who only react or share.

# 5.6 Other laws to know
| Law | About
| RA 8792 (2000) | E-Commerce Act: electronic documents and signatures are valid; hacking is a crime
| RA 8293 (1997) | Intellectual Property Code
| RA 4200 (1965) | Anti-Wiretapping Act
| RA 8370 (1997) | Children's Television Act
| RA 10844 (2015) | created the DICT
| RA 11934 (2022) | SIM Registration Act
| RA 11930 (2022) | against online sexual abuse of children
**Amateur radio** is a hobby service with no pay. Operators pass an NTC exam and get a class of license and a call sign. The Philippine call signs begin with DU to DZ and 4D to 4I.

tip: Key ideas
- NTC: frequencies, licenses, quality of service. NPC: privacy. DICT: policy.
- Franchise from Congress, CPCN from the NTC; data-only services now register.
- Transparency, legitimate purpose, proportionality.
- An ordinary crime done with ICT: one degree higher.

trap:
- Studying the spam, Section 12 and Section 19 rules as if still valid.
- Mixing up the controller and the processor.
- Thinking that a public post is free of privacy rules.
- Buying a transmitter before getting a permit.
""".replace("note: older reviewers", "**Heads-up:** older reviewers"), r"""
Which agency assigns radio frequencies in the Philippines? :: NTC :: NPC :: DICT :: PRC :: National Telecommunications Commission.
The Radio Control Law is :: Act 3846 :: RA 7925 :: RA 4200 :: RA 8370 :: Of 1931.
RA 7925 is the :: Public Telecommunications Policy Act :: Electronics Engineering Law :: E-Commerce Act :: Public Service Act :: Of 1995.
Under RA 7925, a telecom franchise is granted by :: Congress :: the NTC :: the President alone :: the Supreme Court :: The CPCN comes from the NTC.
CPCN stands for :: Certificate of Public Convenience and Necessity :: Certificate of Private Carrier Network :: Commission on Public Communication Networks :: Certified Professional Communications Number :: Issued by the NTC.
Under RA 7925, telecom companies must offer to the public at least :: 30% of their common stock :: 10% of their common stock :: 51% of their common stock :: 60% of their common stock :: Within 5 years from the start of operations.
RA 7925 calls the radio spectrum :: a scarce public resource :: private property of the operators :: an unlimited resource :: a commercial product :: It must go to those who use it well.
Which law opened data transmission so that participants register with the NTC in place of a franchise? :: RA 12234 :: RA 7925 :: RA 10175 :: RA 8792 :: The Konektadong Pinoy Act of 2025.
What does RA 7925 say about one franchise for both telecommunications and broadcasting? :: It is not allowed :: It is required :: It is allowed for five years :: It is allowed for large companies :: Section 4.
The linking of networks so that subscribers of one can reach the other is :: interconnection :: bypass :: roaming only :: multiplexing :: It is required by RA 7925.
A company that offers enhanced services over the network of others is a :: value-added service provider :: local exchange operator :: international carrier :: paging operator :: VAS.
Who enforces the Data Privacy Act? :: National Privacy Commission :: National Telecommunications Commission :: Department of Labor :: IECEP :: The NPC.
Which is sensitive personal information? :: Health record :: Office telephone number :: Job title :: Name of the employer :: Section 3 of RA 10173.
The one who decides why and how personal data are processed is the :: controller :: processor :: data subject :: data custodian of the NTC :: The processor works for the controller.
The three data privacy principles are transparency, legitimate purpose and :: proportionality :: profitability :: portability :: publicity :: Section 11.
A company collects the blood type of customers who only buy a cable. Which principle is broken? :: Proportionality :: Transparency only :: Portability :: Accountability only :: The data are more than what is needed.
Under NPC rules, a serious data breach must be reported within :: 72 hours :: 15 days :: 24 days :: 30 days :: From knowledge of the breach.
The Cybercrime Prevention Act is :: RA 10175 :: RA 10173 :: RA 8792 :: RA 11934 :: Of 2012.
Registering a domain with another's trademark in bad faith is :: cyber-squatting :: phishing :: data interference :: illegal interception :: Section 4(a)(6).
Which section of RA 10175 was declared void in Disini v. Secretary of Justice? :: Section 19, blocking by the DOJ :: Section 6, one degree higher :: Section 4(a)(1), illegal access :: Section 4(b)(2), computer-related fraud :: Sections 4(c)(3), 12 and 19.
After the Disini ruling, who may be liable for online libel? :: The original author :: Everyone who clicked "like" :: The internet provider :: All readers :: The Court limited it.
An ordinary crime under the Revised Penal Code committed with ICT has a penalty :: one degree higher :: one degree lower :: that is the same :: of a fine only :: Section 6.
With a warrant, a service provider must disclose data within :: 72 hours :: 24 hours :: 15 days :: 6 months :: Section 14.
Electronic documents and signatures were given legal value by :: RA 8792 :: RA 4200 :: RA 7925 :: RA 9292 :: The E-Commerce Act of 2000.
Secretly recording a private phone call is against :: RA 4200 :: RA 8293 :: RA 7925 :: RA 8370 :: The Anti-Wiretapping Act of 1965.
The Department of Information and Communications Technology was created by :: RA 10844 :: RA 10173 :: RA 11934 :: RA 7925 :: In 2015.
Amateur radio may not be used for :: business with payment :: emergency messages :: experiments :: talking with foreign amateurs :: It is a non-commercial service.
Before a person may buy a radio transmitter he needs :: a permit from the NTC :: a franchise from Congress :: a PRC card :: nothing :: A permit to purchase or possess.
RA 11934 requires registration of :: SIM cards :: domain names :: radio towers :: electronics engineers :: Of 2022.
Privacy offenses get the maximum penalty when the number of persons harmed is at least :: 100 :: 10 :: 1,000 :: 50 :: RA 10173, Section 35.
""")
c.cases(5, "Which law covers this: {}?", {"RA 10173": "a clinic posts the test results of its patients|a school sells its student list", "RA 10175": "a person breaks into a server|someone spreads a virus|a fake online profile is used to steal", "RA 4200": "a private call is secretly recorded", "Act 3846": "a radio transmitter works without a license", "RA 9292": "a person practices electronics engineering without a license", "RA 8293": "a company copies a patented circuit"}, "It falls under {k}.")
c.cases(5, "Under RA 10175, what is this offense: {}?", {"Illegal access": "entering another's computer account without right", "Illegal interception": "capturing the private data traffic of others with technical means", "Data interference": "deleting or damaging the files of another without right|spreading a virus that alters files", "System interference": "flooding a server so that it stops working", "Cyber-squatting": "buying a domain with a famous brand's name in bad faith to sell it", "Computer-related identity theft": "using another person's identifying data without right"}, "The offense is {k}.")
c.cases(5, "Which agency should handle this: {}?", {"NTC": "interference with a licensed radio station|poor quality of mobile service", "NPC": "a leak of personal records|refusal to correct wrong personal data", "PRC": "renewal of a professional identification card", "DOLE": "unsafe working conditions in a factory", "IPOPHL": "registration of a trademark"}, "The agency is the {k}.")
c.cases(5, "Which right of the data subject is used here: {}?", {"Right to access": "a customer asks what data a company keeps about him", "Right to rectification": "a user asks for a wrong birth date to be fixed", "Right to erasure or blocking": "a former client asks that data no longer needed be removed", "Right to data portability": "a user asks for a copy of her data in a common electronic format", "Right to object": "a person refuses the use of his data for marketing"}, "It is the {k}.")
@c.t(5)
def stock(r):
    n, k = r.choice([20, 50, 80, 120, 200, 400]), r.random() < .5; v = n * .3
    return Mc("A telecom company has ‹n› million shares of common stock. How many must be offered to the public under Section 21 of RA 7925, at least?", [f"{v:g} million", f"{n * .1:g} million", f"{n * .4:g} million", f"{n * .6:g} million"], "\\(0.30(‹n›)=‹v›\\) million.")
@c.t(5)
def pub5(r):
    y, z = r.randint(2005, 2026), r.choice([3, 5]); return Mc("A telecom company started commercial operation in ‹y›. ‹'By what year must it offer stock to the public (RA 7925, Section 21)?' if z==5 else 'It is a mobile operator. By what year must it meet its local service obligation (Section 12)?'›", [f"{y + z}", *[f"{y + q}" for q in (1, 2, 3, 5, 10) if q != z][:3]], "The law gives ‹z› years: ‹y› + ‹z› = ‹y+z›.")
@c.t(5)
def breach(r):
    import datetime as d
    a = d.datetime(2026, r.randint(1, 11), r.randint(1, 25), r.choice([8, 9, 14, 16, 20])); f = lambda x: f"{x.day} {x:%B}, {x:%I %p}".replace(" 0", " "); k = r.random() < .5
    return Mc(("A company learned of a serious data breach on ‹f(a)›. By when must it notify the NPC (72-hour rule)?" if k else "A provider received a disclosure order with a warrant on ‹f(a)›. By when must it comply (RA 10175, Section 14)?"), [f(a + d.timedelta(3)), f(a + d.timedelta(1)), f(a + d.timedelta(7)), f(a + d.timedelta(2))], "72 hours are 3 days: ‹f(a+d.timedelta(3))›.")
@c.t(5)
def rng(r):
    q, lo, hi = r.choice([("unauthorized processing of personal information", 1, 3), ("unauthorized processing of sensitive personal information", 3, 6), ("unauthorized access or intentional breach", 1, 3)]); x = r.choice([.5, 2, 4, 5, 8]); a = "Inside the range" if lo <= x <= hi else "Too short" if x < lo else "Too long"
    return Mc("For ‹q›, a court gives ‹x› years of imprisonment. Compared with RA 10173, this is:", [a, *[z for z in ("Inside the range", "Too short", "Too long", "Not possible, only a fine is allowed") if z != a]], "The law gives ‹lo› to ‹hi› years.")
@c.t(5)
def valid(r):
    A = {"Still valid": ["Section 4(a)(1), illegal access", "Section 4(b)(2), computer-related fraud", "Section 6, penalty one degree higher", "Section 14, disclosure of data with a warrant", "Section 4(a)(6), cyber-squatting"], "Declared void": ["Section 4(c)(3), unsolicited commercial messages", "Section 12, real-time collection of traffic data", "Section 19, blocking of data by the DOJ"]}
    k = r.choice(list(A)); o = "Declared void" if k[0] == "S" else "Still valid"; return Mc("After Disini v. Secretary of Justice (2014), what is the status of this part of RA 10175: ‹r.choice(A[k])›?", [k, o, "Repealed by Congress in 2013", "Valid only for foreigners"], "The Court declared void Sections 4(c)(3), 12 and 19.")

# ---------------------------------------------------------------- M6
c.module(6, "Safety standards, PEC and the Philippine Electronics Code", "Safety & codes", "RA 11058 and DO 198-18; Philippine Electrical Code; Philippine Electronics Code 2017", r"""
State the rights of workers and the duties of employers under RA 11058
Apply the hierarchy of controls and lockout/tagout
Estimate the danger of a shock, and choose wires, breakers and extinguishers
Tell the Philippine Electrical Code from the Philippine Electronics Code
""", r"""
Current through the body :: I=\frac{V}{R_{body}}
Heat in a conductor :: P=I^2R
Continuous load rule :: I_{breaker}\ge1.25\,I_{continuous}
Fine for unsafe work (RA 11058) :: T: up to ₱100,000 for each day, counted from notice, until the violation is corrected
Grounding electrode, one rod :: R\le25\ \Omega
Risk rating :: \text{risk}=\text{likelihood}\times\text{severity}
""", r"""
Codes and safety laws are written after accidents. Following them protects your co-workers, the public and yourself.

# 6.1 Safety at work: RA 11058 (2018)
The **Occupational Safety and Health Law** and its rules (DOLE **Department Order 198-18**) cover private establishments, projects and sites.
**Rights of workers:** to **know** the hazards; to **refuse** unsafe work when there is imminent danger; to **report** accidents; and to get **personal protective equipment (PPE) free of charge**.
**Duties of employers:** a safe workplace, training, an OSH program and committee, a **safety officer**, first-aiders, and safety signs.
@Fine for unsafe work (RA 11058)

# 6.2 Hazards and controls
A **hazard** is a thing that can do harm. **Risk** also counts how likely the harm is.
@Risk rating
Controls are not equal. Start from the top.
!hoc | The hierarchy of controls. PPE is the last line, not the first. | 480
**Lockout/tagout (LOTO)** before repair: tell the people affected, shut down, isolate the source, lock and tag, release stored energy (capacitors!), and **test that it is dead**.

# 6.3 Electric shock
It is the **current** that harms. The body's resistance falls from about 100 kΩ when dry to about 1 kΩ when wet.
@Current through the body
| Current at 60 Hz | Effect
| 1 mA | just felt
| 5 mA | highest harmless current; a GFCI trips at about this level
| 10 to 20 mA | cannot let go
| 50 mA | pain, breathing stops
| 100 mA and more | the heart quivers (ventricular fibrillation)
ex: wet hands
230 V touches a person with 1.5 kΩ of body resistance.
$ I&=\frac{230}{1\,500}=153\ \mathrm{mA}
ans: about 153 mA, which can kill
**What to do:** switch off the power first; do not touch the person; call for help; give CPR if there is no pulse.
Work with one hand when live work cannot be avoided, stand on an insulating mat, and take off metal rings.

# 6.4 Philippine Electrical Code (PEC)
The PEC is made by the IIEE and adopted by the Board of Electrical Engineering. Its purpose is the practical **safeguarding of persons and property**. It is a safety code, not a design manual.
| Part | Covers | Based on
| PEC 1 | wiring inside buildings and premises | the US National Electrical Code (NEC)
| PEC 2 | overhead and underground supply lines | the US National Electrical Safety Code (NESC)
Wires get hot from their own resistance.
@Heat in a conductor
Each wire has a limit (**ampacity**), and the breaker protects the **wire**. Common pairs for copper branch circuits:
| Wire (mm²) | Breaker | Use
| 2.0 | 15 A | lighting
| 3.5 | 20 A | outlets
| 5.5 | 30 A | air conditioner, heater
For a load that runs for 3 hours or more, add 25%.
@Continuous load rule
**Grounding** gives fault current an easy path, so the breaker trips fast and metal parts stay near 0 V.
@Grounding electrode, one rod
where: 25\ \Omega = above this, a second electrode is added. Telecom and data sites aim for 5 Ω or less

# 6.5 Philippine Electronics Code
It is prepared by the IECEP for electronics systems. The 2017 edition has **four books**:
1. Telecommunications facilities and distribution system
2. Fire detection and alarm system
3. Cable television system
4. Distributed antenna system (DAS)
It covers rooms, pathways, cables, bonding and grounding, separation from power lines, and testing. Keep signal cables away from power cables, and cross them at right angles.

# 6.6 Fire
Fire needs **fuel, oxygen and heat**, and the chain reaction between them.
| Class | Fuel | Extinguisher
| A | wood, paper, cloth | water, dry chemical
| B | gasoline, oil, paint | foam, CO₂, dry chemical
| C | energized electrical equipment | CO₂, clean agent, dry chemical
| D | metals | special dry powder
| K | cooking oil | wet chemical
**Never use water on class C.** For servers and electronics choose CO₂ or a **clean agent**, which leaves nothing behind. To use an extinguisher, remember **PASS**: pull, aim, squeeze, sweep. RA 9514 is the Fire Code of the Philippines.

# 6.7 Other standards
| Body | Known for
| ISO | ISO 9001 quality, 14001 environment, 45001 safety, 27001 information security
| IEC | electrical and electronic products; IP codes for enclosures
| IEEE | 802.3 Ethernet, 802.11 Wi-Fi
| ITU | world radio regulations and telecom standards
| TIA/EIA | structured cabling (TIA-568)
| BPS | Philippine National Standards; PS and ICC marks
**IP code:** the first digit is for solids (0 to 6), the second for water (0 to 9). IP67 means dust-tight and safe in water to 1 m for 30 minutes.

tip: Key ideas
- Remove the hazard first; PPE is last.
- 100 mA through the chest can kill.
- The breaker protects the wire.
- PEC 1: premises. PEC 2: lines. The Electronics Code has four books.

trap:
- Putting in a bigger breaker because the old one trips.
- Using water on an electrical fire.
- Forgetting the charge left in capacitors.
- Mixing up "PEC" the Electrical Code and the Electronics Code.
""", r"""
RA 11058 is about :: occupational safety and health :: data privacy :: fire safety of buildings :: radio stations :: Of 2018.
Personal protective equipment must be given to workers :: free of charge :: at half price :: as a deduction from salary :: only on request :: RA 11058, Section 8.
A worker may refuse to work when there is :: imminent danger :: a long shift :: a low salary :: a new supervisor :: RA 11058, Section 6.
Which control is the most effective? :: Elimination :: PPE :: Warning signs :: Training :: The top of the hierarchy.
Which control is the last line of defense? :: PPE :: Substitution :: Guards :: Elimination :: It does not remove the hazard.
What does LOTO stand for? :: Lockout/tagout :: Load on, turn off :: Low output, total output :: Line of total operation :: It isolates energy before repair.
What is the last step before touching a circuit that was locked out? :: Test that it is dead :: Put on a tag :: Tell the manager :: Sign the logbook :: Meters show mistakes in isolation.
Which part of an electric shock does the damage? :: Current :: Voltage alone :: Frequency alone :: Power factor :: Voltage only pushes the current.
A ground-fault circuit interrupter trips at about :: 5 mA :: 100 mA :: 1 A :: 15 A :: Before the current is dangerous.
A co-worker is stuck to a live wire. First, you should :: switch off the power :: pull him away by hand :: pour water :: give CPR :: Otherwise you become the second victim.
The main purpose of the Philippine Electrical Code is :: safeguarding persons and property :: lowering the cost of wiring :: teaching design :: collecting taxes :: It is a safety code.
PEC 1 covers :: wiring of premises :: overhead supply lines :: radio stations :: cable TV :: PEC 2 is for supply lines.
PEC 1 is based mainly on the :: US National Electrical Code :: US National Electrical Safety Code :: IEEE 802 standards :: ITU regulations :: The NESC is the basis of PEC 2.
A circuit breaker is chosen to protect the :: wire :: appliance :: user's bill :: meter :: Its rating may not be above the ampacity of the wire.
Which organization prepares the Philippine Electronics Code? :: IECEP :: IIEE :: PSME :: NTC :: Its 2017 edition has four books.
Which is a book of the Philippine Electronics Code 2017? :: Distributed antenna system :: Motor control :: Elevators :: Solar farms :: The others: telecom facilities, fire alarm, cable TV.
Fire in energized electrical equipment is class :: C :: A :: B :: D :: In the class system used in the Philippines and the US.
Which extinguisher is best for a server room? :: Clean agent or CO₂ :: Water :: Foam :: Wet chemical :: No water, no residue.
The letters PASS mean pull, aim, squeeze and :: sweep :: stop :: stand :: shout :: Aim at the base of the fire.
Fire needs fuel, heat and :: oxygen :: nitrogen :: water vapor :: carbon dioxide :: The fire triangle.
The standard for quality management systems is :: ISO 9001 :: ISO 14001 :: ISO 27001 :: IEC 60529 :: 14001 is for the environment.
The information security standard is :: ISO 27001 :: ISO 9001 :: ISO 45001 :: TIA-568 :: ISO/IEC 27001.
In IP67, the first digit means :: dust-tight :: safe in water :: shock-proof :: fire-proof :: The second digit is for water.
Why should signal cables cross power cables at right angles? :: It lowers the coupled noise :: It looks better :: It uses less cable :: It lowers the resistance :: Long parallel runs pick up noise.
The Fire Code of the Philippines is :: RA 9514 :: RA 11058 :: RA 9292 :: RA 7920 :: Of 2008.
The person tasked to carry out the OSH program in a company is the :: safety officer :: auditor :: notary :: purchaser :: Trained under DOLE rules.
A capacitor in a power supply that was switched off :: may still hold a dangerous charge :: is always safe :: becomes a resistor :: must be cooled with water :: Discharge it through a resistor.
A breaker keeps tripping. The right action is to :: find the overload or the fault :: use a larger breaker :: hold the handle on :: bypass it :: A larger breaker lets the wire overheat.
A PS or ICC mark on a product shows that it passed the standards of the :: Bureau of Philippine Standards :: NTC :: PRC :: DOLE :: Under the DTI.
Which organization makes the world radio regulations? :: ITU :: ISO :: IEEE :: TIA :: International Telecommunication Union.
""")
c.cases(6, "What level of control is this: {}?", {"Elimination": "doing the repair with the power off, so that there is no live work", "Substitution": "using lead-free solder in place of leaded solder|replacing a flammable cleaner with a water-based one", "Engineering control": "an interlock that cuts the high voltage when the door opens|a fume extractor at the soldering bench", "Administrative control": "limiting the hours near a strong transmitter|a work permit and training", "PPE": "safety glasses|insulating gloves"}, "It is {k}.")
c.cases(6, "What class of fire is this: {}?", {"Class A": "burning cardboard boxes|burning curtains", "Class B": "burning gasoline|burning paint thinner", "Class C": "a live switchboard on fire|a plugged-in amplifier on fire", "Class D": "burning magnesium", "Class K": "burning cooking oil in a kitchen"}, "It is {k}.")
c.cases(6, "Which code or standard applies: {}?", {"Philippine Electrical Code": "size of the branch circuit wire for outlets", "Philippine Electronics Code": "layout of the telecom room and the cable TV system of a building", "RA 9514, Fire Code": "number and place of fire exits", "TIA-568": "wiring order of a category 6 cable", "IEEE 802.11": "the radio link of a Wi-Fi router", "ISO 45001": "management system for safety at work"}, "It is under the {k}.")
@c.t(6)
def shock(r):
    V, R = r.choice([110, 120, 220, 230, 400]), r.choice([1, 1.5, 2, 5, 10, 50, 100]); return N(r"A person with \(‹R›\ \mathrm{k\Omega}\) of body resistance touches \(‹V›\) V. Find the current.", V / R, [V * R, V / R / 10, V / R / 2, R / V * 1000], "mA", r"\(I=\frac{‹V›}{‹R*1000:.0f›}=\)‹ANS›.".replace("‹R*1000:.0f›", "‹round(R*1000)›"))
@c.t(6)
def effect(r):
    I = r.choice([1, 3, 12, 15, 18, 110, 150, 200]); L = ["It is felt, but it is not dangerous", "The person cannot let go", "The heart may stop pumping", "Nothing is felt at all"]; a = L[0] if I <= 5 else L[1] if I <= 20 else L[2]; return Mc("‹I› mA at 60 Hz flows from hand to hand. What is the most likely effect?", [a, *[x for x in L if x != a]], "1 to 5 mA is only felt, 10 to 20 mA freezes the muscles, and 100 mA or more disturbs the heart.")
@c.t(6)
def oshf(r):
    d = r.choice([3, 5, 7, 10, 14, 21, 30]); return P("A company received notice of a safety violation and needed ‹d› days to correct it. What is the highest administrative fine under RA 11058, at ₱100,000 a day?", d * 1e5, [1e5, d * 1e4, d * 5e4], "\\(100\\,000(‹d›)=\\) ‹ANS›.")
@c.t(6)
def contl(r):
    P_, V = r.choice([(1500, 230), (2200, 230), (2760, 230), (3300, 230), (4400, 230), (1840, 230)]); I = P_ / V; v = 1.25 * I; B = [15, 20, 30, 40]; b = next(x for x in B if x >= v)
    if r.random() < .5: return N("A ‹P_› W heater at ‹V› V runs for more than 3 hours. Find the smallest current rating for its breaker, before choosing a standard size.", v, [I, .8 * I, 2 * I], "A", r"\(I=\frac{‹P_›}{‹V›}=‹I›\) A. \(1.25(‹I›)=\)‹ANS›.")
    return Mc("A ‹P_› W load at ‹V› V is continuous. Which standard breaker is the smallest that may be used?", [f"{b} A", *[f"{x} A" for x in [*B, 60, 10] if x != b][:3]], r"\(1.25\left(\frac{‹P_›}{‹V›}\right)=‹v›\) A. The next standard size is ‹b› A.")
@c.t(6)
def heat(r):
    I, R = r.choice([5, 10, 15, 20, 30]), r.choice([.05, .1, .2, .4, .5]); return N(r"A bad connection of \(‹R›\ \Omega\) carries ‹I› A. How much heat does it make?", I * I * R, [I * R, I * I * R / 2, I * I / R / 100, I * R * R], "W", r"\(P=I^2R=‹I›^2(‹R›)=\)‹ANS›.")
@c.t(6)
def riskq(r):
    a, b = r.sample([1, 2, 3, 4, 5], 2); d, e = r.sample([1, 2, 3, 4, 5], 2); return W("On a 5 × 5 matrix, a hazard has a likelihood of ‹a› and a severity of ‹b›. Find its risk rating.", a * b, [a + b, a * b + 5, 25 - a * b], "points", "Risk = likelihood × severity = ‹a› × ‹b› = ‹ANS›.")
@c.t(6)
def ipq(r):
    a, b = r.choice([("5", "dust can enter only a little"), ("6", "dust-tight")]), r.choice([("4", "splashing water"), ("5", "water jets"), ("7", "a dip in water to 1 m for 30 minutes")]); O = [("5", "dust can enter only a little"), ("6", "dust-tight")]; Wt = [("4", "splashing water"), ("5", "water jets"), ("7", "a dip in water to 1 m for 30 minutes")]
    o = [x for x in O if x != a][0]; w = [x for x in Wt if x != b]; f = lambda x, y: f"Dust: {x[1]}. Water: protected from {y[1]}"; return Mc("An outdoor camera is rated IP‹a[0]›‹b[0]›. What does it mean?", [f(a, b), f(o, b), f(a, w[0]), f(o, w[1])], "The first digit is for dust and the second for water.")
