from laws_core import *

c.module(1, "Laws, obligations and contracts", "Obligations & contracts", "Civil Code, Arts. 1156 to 1422, 1144, 1723", r"""
Explain what an obligation is and where it comes from
Name the requisites of a valid contract and the vices of consent
Tell rescissible, voidable, unenforceable and void contracts apart
Compute shares in joint and solidary obligations, and penalties for delay
""", r"""
Sources of obligations (Art. 1157) :: T: law, contracts, quasi-contracts, crimes and quasi-delicts
Requisites of a contract (Art. 1318) :: \text{consent}+\text{object}+\text{cause}
Joint obligation (the rule) :: \text{share of each debtor}=\frac{\text{debt}}{\text{number of debtors}}
Solidary obligation (the exception) :: T: any one debtor may be made to pay the whole debt
Delay penalty :: \text{penalty}=\text{rate per day}\times\text{days late}
Time to sue (prescription) :: T: written contract, 10 years; oral contract, 6 years; quasi-delict, 4 years
Liability for a building (Art. 1723) :: T: for a collapse within 15 years; the case must be filed within 10 years from the collapse
""", r"""
Laws tell people what they must, may or may not do. A contract is a small law that two parties make for themselves. An engineer meets both every working day: licenses, permits, purchase orders, employment and service agreements.

# 1.1 Kinds of law
!pyramid | The order of Philippine laws. A lower rule may not go against a higher one. | 460
- **Constitution**: the highest law (1987).
- **Statutes**: made by Congress as Republic Acts (RA). Older ones are called Acts, Commonwealth Acts (CA), Batas Pambansa (BP) and Presidential Decrees (PD).
- **Implementing rules and regulations (IRR)**, memorandum circulars and board resolutions: made by agencies such as the PRC and the NTC to carry out a statute.
- **Ordinances**: made by local governments.
- **Court decisions** of the Supreme Court also form part of the legal system.
**Ignorance of the law excuses no one** (Civil Code, Art. 3). Laws have no effect on the past unless they say so (Art. 4).

# 1.2 Obligations
An **obligation** is a legal duty to give, to do, or not to do something (Art. 1156). It has four parts: the **creditor** (active subject), the **debtor** (passive subject), the **prestation** (what must be done) and the **legal tie** (its source).
@Sources of obligations (Art. 1157)
| Source | Example
| Law | paying taxes
| Contract | a service agreement
| Quasi-contract | returning money paid by mistake (solutio indebiti); caring for another's property without being asked (negotiorum gestio)
| Crime (delict) | paying for what was stolen
| Quasi-delict (tort) | damage caused by negligence, with no contract
**When is a debtor liable?** For **fraud**, **negligence**, **delay**, and for going against the terms of the obligation (Art. 1170). The normal care required is that of a **good father of a family**. Delay usually starts only after a **demand** is made (Art. 1169).
**Fortuitous event.** No one is liable for what could not be foreseen, or was foreseen but could not be avoided (Art. 1174), unless the law, the contract or the nature of the risk says otherwise.

# 1.3 Kinds of obligations
| Kind | Meaning
| Pure | may be demanded at once
| Conditional | depends on a future and uncertain event
| With a period | depends on a day that is sure to come
| Alternative | several prestations; doing one is enough
| With a penal clause | a penalty is agreed in advance
When there are two or more debtors, the obligation is presumed **joint**: each pays only a share.
@Joint obligation (the rule)
It is **solidary** only when the contract, the law or the nature of the obligation says so ("jointly and severally").
@Solidary obligation (the exception)
The one who paid may then collect from each of the others their share.
A **penal clause** (liquidated damages) sets the price of being late.
@Delay penalty
ex: joint or solidary
A, B and C owe ₱90,000 for a radio system. How much may the creditor collect from A alone?
If the obligation is joint, only the share of A:
$ \frac{90\,000}{3}=30\,000
If it is solidary, A may be made to pay the whole ₱90,000. A may then collect ₱30,000 each from B and C.
ans: ₱30,000 if joint; ₱90,000 if solidary

# 1.4 How obligations end
Article 1231 lists the ways: **payment** or performance; **loss** of the thing due; **condonation** (the debt is forgiven); **confusion** or merger (debtor and creditor become the same person); **compensation** (two people owe each other); and **novation** (a new obligation replaces the old one). Others are annulment, rescission, a resolutory condition and prescription.

# 1.5 Contracts
A contract is a **meeting of minds** in which one party binds itself to give something or to render a service (Art. 1305).
@Requisites of a contract (Art. 1318)
where: \text{consent} = offer and acceptance that meet ; \text{object} = the thing or service, which must be lawful, possible and definite ; \text{cause} = the reason why each party is bound, such as the price
!contract | The three requisites, and what happens if one is missing or spoiled. | 560
**Principles of contracts**
- **Freedom**: the parties may agree on any term that is not against law, morals, good customs, public order or public policy (Art. 1306).
- **Obligatory force**: the contract is the law between the parties (Art. 1159).
- **Mutuality**: it binds both; it cannot be left to the will of one (Art. 1308).
- **Relativity**: it affects only the parties, their heirs and assigns (Art. 1311).
- **Consensuality**: it is perfected by mere consent (Art. 1315). Most contracts are valid in any form, even oral.
**Stages:** negotiation (preparation), perfection (minds meet) and consummation (performance).
**Vices of consent:** mistake, violence, intimidation, undue influence and fraud (Art. 1330).

# 1.6 Defective contracts
| Kind | Defect | Effect
| Rescissible | valid, but causes economic damage to a party or a creditor | valid until rescinded
| Voidable | a party could not give consent, or consent was vitiated | valid until annulled; may be ratified
| Unenforceable | made without authority; or not in writing when the Statute of Frauds requires it; or both parties incapable | cannot be sued upon unless ratified
| Void | illegal, impossible or simulated; no object or cause | no effect at all; cannot be ratified
The **Statute of Frauds** (Art. 1403) requires a written note for some agreements, such as one that cannot be performed within a year, the sale of land, a lease longer than one year, and a promise to answer for another's debt.
A person who has not reached 18, an insane or demented person, and a deaf-mute who cannot write cannot give consent (Art. 1327).

# 1.7 Going to court
The right to sue ends after some years.
@Time to sue (prescription)
An engineer or architect who made the plans, or who supervised the work, answers for a building that collapses because of a defect.
@Liability for a building (Art. 1723)

tip: Key ideas
- Contract = consent + object + cause.
- Many debtors: joint unless the contract says solidary.
- Voidable can be ratified; void cannot.
- Put engineering agreements in writing, even when the law does not require it.

trap:
- Thinking that an oral contract is never valid.
- Calling every defective contract "void".
- Forgetting that delay normally starts with a demand.
- Treating a typhoon as an excuse when the damage came from negligence.
""", r"""
Which are the essential requisites of a contract? :: Consent, object and cause :: Offer, price and delivery :: Signature, witness and notary :: Consent, form and registration :: Article 1318 of the Civil Code.
An obligation is a juridical necessity to :: give, to do or not to do :: pay, deliver or return :: sign, notarize or register :: obey, respect or follow :: Article 1156.
Returning money that was received by mistake is an obligation from a :: quasi-contract :: contract :: quasi-delict :: crime :: This is solutio indebiti.
Damage caused to another by negligence, with no contract between them, is a :: quasi-delict :: quasi-contract :: solidary obligation :: novation :: It is also called a tort.
If the contract does not say so, an obligation with several debtors is :: joint :: solidary :: void :: alternative :: Solidarity must be stated or required by law or nature.
A contract that is valid until annulled is :: voidable :: void :: rescissible :: unenforceable :: Its consent was defective.
Which contract cannot be ratified? :: Void :: Voidable :: Unenforceable :: One signed by an agent without authority :: It never existed in law.
The parties may agree on any terms that are not against law, morals, good customs, public order or public policy. This is the principle of :: freedom of contract :: relativity :: mutuality :: consensuality :: Article 1306.
A contract affects only the parties, their heirs and assigns. This is the principle of :: relativity :: mutuality :: freedom :: obligatory force :: Article 1311.
A contract is perfected by :: mere consent :: notarization :: full payment :: registration :: Most contracts are consensual.
Which is NOT a vice of consent? :: Low price :: Mistake :: Intimidation :: Undue influence :: The five are mistake, violence, intimidation, undue influence and fraud.
Two people who owe each other money may extinguish both debts up to the smaller amount by :: compensation :: confusion :: condonation :: novation :: Each is debtor and creditor of the other.
The creditor forgives the debt. The obligation is extinguished by :: condonation :: compensation :: merger :: loss :: It is a free act of the creditor.
A new obligation takes the place of the old one. This is :: novation :: condonation :: confusion :: prescription :: The object, the terms or a party changes.
The highest law of the Philippines is the :: Constitution :: Civil Code :: Labor Code :: latest Republic Act :: Every other law must agree with it.
Rules made by an agency to carry out a statute are called :: implementing rules and regulations :: ordinances :: jurisprudence :: bylaws :: They may not go beyond the statute.
"Ignorance of the law excuses no one" is found in the :: Civil Code :: Code of Ethics :: Data Privacy Act :: Labor Code :: Article 3.
An event that could not be foreseen, or was foreseen but inevitable, is a :: fortuitous event :: quasi-delict :: penal clause :: resolutory condition :: As a rule no one is liable for it.
The normal standard of care for a debtor who must deliver a thing is that of :: a good father of a family :: a licensed engineer :: a common carrier :: an insurer :: Article 1163.
Unless the law or contract says otherwise, delay begins when :: the creditor makes a demand :: the contract is signed :: the debtor is sued :: one year passes :: Article 1169.
An agreed amount to be paid for each day of delay is a :: penal clause :: down payment :: retention :: warranty :: Also called liquidated damages.
Under the Statute of Frauds, which agreement should be in writing to be enforceable? :: One that cannot be performed within a year :: A service that is finished today :: Buying lunch :: Any contract between engineers :: Article 1403.
The period to sue on a written contract is :: 10 years :: 4 years :: 6 years :: 15 years :: Article 1144.
An obligation that depends on a future and uncertain event is :: conditional :: pure :: with a period :: joint :: A period is sure to come; a condition is not.
An obligation that can be demanded at once is :: pure :: conditional :: alternative :: with a period :: It has no condition and no term.
In an obligation, the party who can demand performance is the :: creditor :: debtor :: witness :: guarantor :: The active subject.
A contract cannot be left to the will of only one of the parties. This is :: mutuality :: relativity :: freedom :: consensuality :: Article 1308.
A sale of stolen or illegal goods is void because of its :: object :: form :: consent :: period :: The object must be lawful.
The stage where the parties perform what they agreed on is :: consummation :: perfection :: negotiation :: rescission :: It follows perfection.
A minor signs a service contract without the consent of a guardian. The contract is :: voidable :: void :: rescissible :: perfectly valid :: One party could not give consent.
""")
c.cases(1, "What is the source of this obligation: {}?", {"Law": "a citizen pays income tax|an employer remits SSS contributions|a parent supports a child", "Contract": "an engineer delivers the plans promised in a signed agreement|a tenant pays the monthly rent|a supplier delivers the ordered radios", "Quasi-contract": "a store returns an overpayment made by mistake|a neighbor who saved a house from flooding is paid back the costs|a bank client returns money credited in error", "Crime": "a thief pays the value of a stolen laptop|a person convicted of arson pays for the burned office", "Quasi-delict": "a careless driver pays for a broken fence|a contractor pays a passer-by hurt by a tool dropped through negligence"}, "The source is {k}.")
c.cases(1, "What kind of contract is this: {}?", {"Voidable": "one party signed because of a threat|a minor signed it alone|the buyer agreed because of a serious lie about the equipment", "Void": "a contract to sell illegal jammers|a contract to smuggle phones|a contract that is completely fake, made only to deceive others|a contract for something impossible", "Unenforceable": "an oral agreement to rent a tower site for five years|a person signed in the name of another with no authority|an oral sale of land not yet paid or delivered", "Rescissible": "a debtor sold everything to escape his creditors|a guardian sold a ward's property with a loss of more than one fourth of its value"}, "The defect makes it {k}.")
c.cases(1, "How was the obligation extinguished: {}?", {"Payment": "the client paid the full amount|the contractor finished the work as agreed", "Condonation": "the creditor wrote that the debt is forgiven", "Compensation": "A owes B ₱5,000 and B owes A ₱5,000, both due", "Confusion": "the debtor inherited the credit from the creditor", "Novation": "both parties replaced the old loan with a new one on different principal terms", "Loss of the thing due": "the only unit, a specific antique radio, was destroyed by lightning before delivery, without fault"}, "The mode is {k}.")
c.cases(1, "Which principle of contracts applies: {}?", {"Relativity": "a stranger to the contract cannot be forced to pay under it", "Mutuality": "a clause that lets only one party decide whether the contract is binding is void", "Freedom to agree on terms": "the parties may choose their own lawful terms on payment and delivery", "Consensuality": "an agreement is binding from the moment the minds meet, even before anything is signed", "Obligatory force": "what was agreed is the law between the parties and must be done in good faith"}, "The principle is {k}.")
@c.t(1)
def joint(r):
    n, s = r.choice([2, 3, 4, 5]), r.choice([12000, 15000, 25000, 40000, 60000]); D = n * s; k = r.random() < .5
    return P("‹n› engineers owe ‹peso(D)› for test equipment. The contract ‹'says nothing about how they are bound' if k else 'says that they are liable jointly and severally'›. What is the most that the creditor may collect from one of them?", s if k else D, [D if k else s, D * 2, s * 2 if n != 2 else s / 2], "The obligation is joint, so each owes only a share. \\(\\frac{‹D›}{‹n›}=‹s›\\). The answer is ‹ANS›." if k else "The words make the obligation solidary. Any debtor may be made to pay everything: ‹ANS›.")
@c.t(1)
def reimb(r):
    n, s = r.choice([2, 3, 4, 5]), r.choice([10000, 18000, 30000, 45000]); D = n * s
    return P("‹n› solidary debtors with equal shares owe ‹peso(D)›. One of them pays all of it. How much may this debtor recover from the others in total?", D - s, [D, s, D - 2 * s if n > 2 else 2 * D], "The share of each is \\(\\frac{‹D›}{‹n›}=‹s›\\). The one who paid keeps that share as a loss and recovers the rest: ‹ANS›.")
@c.t(1)
def delay(r):
    p, t, d = r.choice([500000, 800000, 1200000, 2000000, 3500000]), r.choice([.1, .2, .5]), r.choice([5, 8, 10, 12, 20, 30]); v = p * t / 100 * d
    return P("A ‹peso(p)› installation contract has a penalty of \\(‹t›\\%\\) of the price for each day of delay. The contractor is ‹d› days late. Find the penalty.", v, [p * t / 100, v * 10, p * t / 100 * (d - 1), p - v], "Per day: \\(‹p›\\times‹t/100›=‹p*t/100›\\). For ‹d› days the penalty is ‹ANS›.")
@c.t(1)
def presc(r):
    k, y = r.choice([("written contract", 10), ("oral contract", 6), ("quasi-delict", 4)]); a = r.randint(2005, 2024); return Mc("The right to sue on ‹'an' if k[0]=='o' else 'a'› ‹k› arose in ‹a›. Leaving aside demands and other interruptions, in what year does it prescribe?", ["‹a+y›", *[f"{a + z}" for z in (4, 6, 10, 15) if z != y]], "The period for ‹'an' if k[0]=='o' else 'a'› ‹k› is ‹y› years. ‹a› + ‹y› = ‹a+y›.")
@c.t(1)
def compen(r):
    a, b = r.sample([20000, 35000, 50000, 72000, 90000], 2); a, b = max(a, b), min(a, b); return P("Company A owes B ‹peso(a)›. B owes A ‹peso(b)›. Both debts are due. After legal compensation, how much does A still owe?", a - b, [a + b, a, b], "Both debts are extinguished up to the smaller one, ‹peso(b)›. What is left is ‹ANS›.")

# ---------------------------------------------------------------- M2
c.module(2, "ECE pledge, Code of Ethics and civil service guidelines", "Ethics", "IECEP Code of Professional Ethics; RA 6713; CPR of the PRC", r"""
Explain what the pledge and the Code of Ethics ask of an engineer
Apply the code to the public, clients, employers and colleagues
State the norms of conduct for government workers (RA 6713)
Judge cases of conflict of interest, bribery and whistleblowing
""", r"""
Order of duties when they conflict :: T: public safety first, then the client or employer, then your own interest
Keystone of professional conduct :: T: integrity
Norms of conduct, RA 6713 :: T: eight norms for public officials and employees
Reply to letters from the public :: T: within 15 working days
Filing of the SALN :: T: within 30 days after taking office, every April 30, and within 30 days after leaving
Conflict of interest, RA 6713 :: T: resign from the business within 30 days and divest within 60 days
""", r"""
A license gives power over things that other people cannot judge for themselves: whether a tower will stand, or whether an alarm will ring. Ethics is how a profession earns the trust that goes with this power.

# 2.1 Morals, ethics and law
- **Morals**: a person's own sense of right and wrong.
- **Ethics**: the standards that a group, such as a profession, sets for itself.
- **Law**: rules that the state enforces.
Something can be legal and still be unethical. The code governing professionals in the Philippines asks them to go **beyond the minimum** of the law.

# 2.2 The pledge
New engineers take the **Pledge of an Electronics Engineer**. In plain words it promises to:
- take pride in the profession, but without arrogance
- take part only in honest and lawful work
- give clients and employers full effort and loyalty
- offer skill freely when the public good needs it
- defend the good name of worthy colleagues, but tell the truth about dishonest ones
- keep on learning, and help teach younger members
The **professional oath** is different. The law (RA 9292, Sec. 22) requires it before a person is registered and starts to practice.

# 2.3 The Code of Ethics
The code is adopted under RA 9292, Section 30. It rests on **honesty, justice and courtesy**.
@Keystone of professional conduct
| Relation | What the engineer does
| To the **State** and the public | puts safety, health and welfare first; obeys the law; shares knowledge that helps society
| To **clients and employers** | acts as a faithful agent; keeps their secrets; tells them of any conflict of interest; does not take pay from two sides without consent
| To **contractors and suppliers** | is fair; accepts no commission or gift that could affect a decision
| To **colleagues** | gives credit for their work; does not harm their name with false criticism; does not take over their work without their knowledge
| To the **profession** | avoids doubtful enterprises; advertises with dignity; works only in fields of real competence
When the duties point in different directions, use this order.
@Order of duties when they conflict
!duties | The people to whom an engineer has duties. Public safety comes first. | 460

# 2.4 Hard cases
**Conflict of interest.** Your private interest could affect your judgment, for example, you own part of a bidder. **Disclose it and step aside.**
**Bribery and gifts.** Anything meant to change a decision must be refused, also when it is called a "commission" or a "token".
**Confidential information.** It stays secret even after you leave the job. The exceptions are a legal order and a real danger to the public.
**Whistleblowing.** Report first **inside** the company, in writing. If the danger is serious and nothing is done, report to the authorities.
**Signing.** Sign and seal only what you or people under your direct supervision prepared. "Renting out" a signature is a violation of the code and of the law.
**Plagiarism and false data.** Never copy without credit; never invent or drop measurements.
A simple test: "Would I be at ease if this decision, with all its facts, were on the front page tomorrow?"

# 2.5 Ethical theories, in short
| Theory | Asks | Name to remember
| Utilitarianism | What gives the most good to the most people? | Mill, Bentham
| Duty ethics (deontology) | Could my rule be a rule for everyone? | Kant
| Rights ethics | Whose rights are affected? | Locke
| Virtue ethics | What would a good person do? | Aristotle

# 2.6 Engineers in government: civil service rules
The **Civil Service Commission (CSC)** is the central personnel agency of the government. Engineers in agencies, state universities and government corporations follow its rules and **RA 6713**, the Code of Conduct and Ethical Standards for Public Officials and Employees (1989).
@Norms of conduct, RA 6713
1. Commitment to public interest
2. Professionalism
3. Justness and sincerity
4. Political neutrality
5. Responsiveness to the public
6. Nationalism and patriotism
7. Commitment to democracy
8. Simple living
**Duties.** Public workers must act on letters and requests within a fixed time.
@Reply to letters from the public
They must also declare what they own, in the **Statement of Assets, Liabilities and Net Worth (SALN)**.
@Filing of the SALN
When a public official has a business interest that conflicts with the office, the law gives a deadline.
@Conflict of interest, RA 6713
**Prohibited acts** include having a financial interest in a transaction that needs the approval of one's own office, private practice of the profession without permission, misuse of confidential information, and asking for or accepting gifts in connection with the office.
ex: SALN on time
An engineer joins an agency on 1 March. By when must the first SALN be filed?
$ 1\text{ March}+30\text{ days}=31\text{ March}
ans: by 31 March, and again by 30 April of every year, with data as of 31 December

tip: Key ideas
- Safety of the public comes before the client, the boss and yourself.
- Disclose a conflict of interest at once.
- Report a danger inside first, then outside if nothing is done.
- RA 6713: eight norms, 15 working days, SALN.

trap:
- "Everybody does it" is not an ethical reason.
- Thinking that what is legal is always ethical.
- Mixing up the pledge (a promise to the profession) and the oath (required by law).
""", r"""
When the duty to the employer and public safety conflict, the engineer should put first :: public safety :: the employer's profit :: the contract price :: personal loyalty :: Welfare of the public is the highest duty.
The keystone of professional conduct is :: integrity :: speed :: popularity :: seniority :: The Code of Ethics says so.
The professional oath is required before :: registration and practice :: taking the board exam :: graduation :: joining any company :: RA 9292, Section 22.
An engineer owns shares in a company that is bidding for a project that he evaluates. He should :: disclose it and withdraw from the evaluation :: say nothing :: give the company extra points :: sell the information to others :: This is a conflict of interest.
A supplier offers an engineer a "thank you" amount to choose its product. The engineer should :: refuse it :: accept and declare it as tax :: accept if the product is good :: share it with the team :: It could affect the decision.
An engineer signs plans made by strangers for a fee. This is :: a violation of the code and of the law :: allowed if the plans are correct :: allowed with a notary :: a consulting service :: Sign only what you prepared or directly supervised.
RA 6713 is about :: conduct of public officials and employees :: electronics engineering :: data privacy :: safety at work :: Code of Conduct and Ethical Standards.
How many norms of conduct does RA 6713 list? :: 8 :: 5 :: 10 :: 12 :: Section 4.
A government office must answer letters from the public within :: 15 working days :: 3 days :: 30 working days :: 60 days :: RA 6713, Section 5.
The document in which a public official declares property and debts is the :: SALN :: IRR :: PTR :: CPD :: Statement of Assets, Liabilities and Net Worth.
The central personnel agency of the government is the :: Civil Service Commission :: Professional Regulation Commission :: Department of Labor :: Commission on Audit :: CSC.
The theory that judges an act by the good it brings to most people is :: utilitarianism :: duty ethics :: virtue ethics :: rights ethics :: Mill and Bentham.
"Act only on a rule that you would accept for everyone" is the idea of :: Kant :: Mill :: Aristotle :: Locke :: This is duty ethics.
Ethics that asks what a person of good character would do is :: virtue ethics :: utilitarianism :: duty ethics :: legalism :: Aristotle.
An engineer finds a dangerous defect. What is the first step? :: Report it in writing to the people in charge :: Post it online :: Resign quietly :: Ignore it if the client is happy :: Go outside only if nothing is done and the danger is serious.
Information about a client's design that you learned at work :: stays confidential, even after you leave :: may be used in your next job :: may be sold after one year :: belongs to you :: There are exceptions for legal orders and public danger.
Which act respects a colleague? :: Giving credit for the work that he did :: Criticizing him falsely before a client :: Taking over his project secretly :: Copying his report :: Fair treatment of colleagues is in the code.
Accepting pay from two parties for the same work is allowed only when :: both know and agree :: the work is large :: one of them is a friend :: the amounts are equal :: Otherwise loyalty is divided.
An engineer should accept work only :: in fields where he is competent :: that pays above average :: outside his field, to learn :: that has no deadline :: Or he should bring in a qualified expert.
The rules that a profession sets for its members are called :: a code of ethics :: a statute :: an ordinance :: a warranty :: The code is adopted by the Board with the APO.
"Simple living" is one of the norms in :: RA 6713 :: RA 9292 :: RA 7925 :: the Civil Code :: For public officials and employees.
A government engineer must not have :: a financial interest in a deal that needs his office's approval :: a professional license :: a savings account :: a membership in IECEP :: RA 6713, Section 7.
The pledge asks engineers to defend colleagues, but to :: tell the truth about unscrupulous ones :: hide all mistakes :: agree with every decision :: refuse to work with others :: Honesty comes first.
The annual SALN is due every :: April 30 :: January 1 :: June 30 :: December 31 :: Data are as of December 31 of the year before.
Leaving out measurements that do not fit the expected result is :: falsification of data :: good engineering :: rounding :: calibration :: Report all the data and explain it.
A public worker does not favor any party in giving service. This norm is :: political neutrality :: simple living :: nationalism :: professionalism :: RA 6713, Section 4.
Advertising of engineering services should be :: truthful and dignified :: as loud as possible :: based on lower fees than all others :: with claims that cannot be checked :: The profession's dignity is protected.
Something that the law allows :: may still be unethical :: is always ethical :: is always required :: cannot be questioned :: Ethics goes beyond the minimum of the law.
If an official has a conflict of interest in a private business, RA 6713 requires divestment within :: 60 days :: 15 days :: 1 year :: 5 years :: Resignation from the position in the business is within 30 days.
Which of these best describes courtesy in the code? :: Fair and respectful treatment of everyone :: Agreeing with the client on everything :: Giving discounts :: Keeping silent about danger :: Honesty, justice and courtesy are its basis.
""")
c.cases(2, "To whom is this duty mainly owed: {}?", {"The public": "stopping a design that could cause fires|sharing knowledge that prevents radiation accidents", "The client or employer": "keeping trade secrets|telling of a possible conflict of interest|giving honest progress reports on the project", "Colleagues": "giving credit to the junior engineer who solved the problem|not taking over another engineer's work without his knowledge", "The profession": "refusing to take part in a doubtful enterprise|teaching students and joining technical committees"}, "It is a duty to {k}.")
c.cases(2, "Which norm of RA 6713 is shown: {}?", {"Simple living": "an official with a modest salary does not show off luxury", "Political neutrality": "an office serves supporters of every party in the same way", "Responsiveness to the public": "a clerk gives clear and quick answers to people in line", "Commitment to public interest": "an official uses government supplies only for official work", "Professionalism": "an employee works with the highest degree of excellence and skill"}, "The norm is {k}.")
c.cases(2, "Name the ethical problem: {}.", {"Conflict of interest": "an engineer approves bids from his wife's company|a consultant recommends a brand that he secretly distributes", "Bribery": "an inspector passes a faulty installation for cash|a buyer gets a new phone in exchange for a contract", "Breach of confidentiality": "an engineer gives a former employer's schematics to a competitor", "Plagiarism": "a report copies pages from another author with no credit", "Falsification": "a technician writes test values that were never measured"}, "This is {k}.")
c.cases(2, "Which theory is behind this argument: {}?", {"Utilitarianism": "\"Move the tower, because more people gain than lose\"", "Duty ethics": "\"Never lie in a report, whatever the result\"", "Rights ethics": "\"The residents have a right to know about the radiation level\"", "Virtue ethics": "\"An honest engineer would not do this\""}, "The argument comes from {k}.")
@c.t(2)
def saln(r):
    import datetime as d
    a = d.date(r.randint(2024, 2027), r.randint(1, 12), r.randint(1, 28)); f = lambda x: f"{x.day} {x:%B %Y}"; k = r.random() < .5
    return Mc("A government engineer ‹'took office' if k else 'left the service'› on ‹f(a)›. By law, the SALN must be filed within 30 days, so not later than:", [f(a + d.timedelta(30)), f(a + d.timedelta(15)), f(a + d.timedelta(60)), f(a + d.timedelta(45))], "Count 30 days from ‹f(a)›: ‹f(a+d.timedelta(30))›.")
@c.t(2)
def reply(r):
    import datetime as d
    a = d.date(2026, r.randint(1, 11), r.randint(1, 28))
    while a.weekday() != 0: a += d.timedelta(1)
    n = r.choice([5, 8, 10, 12]); return W("A citizen's letter arrived at an agency. ‹n› working days have passed with no reply. How many working days are left before the limit of RA 6713?", 15 - n, [30 - n, n, 15], "days", "The limit is 15 working days. 15 − ‹n› = ‹ANS›.")
@c.t(2)
def divest(r):
    n = r.choice([10, 20, 35, 45, 50]); k = n < 30 and r.random() < .5; v = (30 if k else 60) - n
    return W("An official took office ‹n› days ago and has a conflicting private business interest. How many days are left to ‹'resign from the position in that business' if k else 'divest the shares'›?", v, [(60 if k else 90) - n, n, 15], "days", "RA 6713 gives ‹30 if k else 60› days. ‹30 if k else 60› − ‹n› = ‹ANS›.")
@c.t(2)
def firststep(r):
    q, a, *w = r.choice([("Your manager asks you to change a failed test result to \"passed\"", "Refuse, and explain why in writing", "Change it, because the manager is responsible", "Change it but keep a copy", "Resign without a word"), ("A client wants you to use a cheaper cable that does not meet the fire code", "Explain the danger and the code, and refuse to approve it", "Use it if the client signs", "Use it and add a note to the invoice", "Ask another engineer to sign"), ("You discover that your own approved design has an error that could hurt users", "Tell the client at once and correct it", "Wait until someone notices", "Blame the technician", "Fix it only in the next version"), ("A friend asks you to seal plans that you have not seen", "Refuse", "Seal them after a payment", "Seal them if the friend is licensed", "Seal them and add a disclaimer"), ("You are asked to design a system in a field that you do not know", "Say so, and work with a qualified expert", "Accept and learn while the client pays", "Copy a design from the internet", "Accept and hope that nobody checks")])
    return Mc("‹q›. What is the right thing to do?", [a, *w], "Safety, honesty and competence decide: ‹a[0].lower()+a[1:]›.")

# ---------------------------------------------------------------- M3
c.module(3, "RA 9292, its rules and the board exam", "RA 9292", "RA 9292 (2004) and its IRR; RA 8981; RA 10912", r"""
Describe the Board, its powers and its members
Compare the PECE, the ECE and the ECT
State the rules of the licensure exam and check a set of ratings
List the grounds for suspension and the penalties of the law
""", r"""
Exam passing rule (Sec. 16) :: T: at least 70% in each subject
Removal exam (Sec. 16) :: T: at least 70% in most subjects, and 60% to 69% in the others
Release of results (Sec. 17) :: T: within 15 days after the exam
Term of a Board member (Sec. 9) :: T: 3 years, may be reappointed once; at most 6 years without a break
Experience for PECE (Sec. 18) :: T: at least 7 years as an ECE, of which at least 2 in responsible charge
Penalty (Sec. 35) :: T: a fine of ₱100,000 to ₱1,000,000, or 6 months to 6 years of imprisonment, or both
Reinstatement (Sec. 24) :: T: possible 2 years after the revocation
Special permit for a foreigner (Sec. 26) :: T: up to 6 months, renewable every 6 months
""", r"""
**RA 9292**, the **Electronics Engineering Law of 2004**, was approved on **17 April 2004**. It replaced RA 5734, the old Electronics and Communications Engineering Act. It changed the name of the profession to electronics engineering and created three categories: the **Professional Electronics Engineer (PECE)**, the **Electronics Engineer (ECE)** and the **Electronics Technician (ECT)**.

# 3.1 The three categories
!path | From student to PECE. | 560
| | PECE | ECE | ECT
| How | experience, interview | board exam | technician exam
| Scope | all work of an ECE, **plus** consulting, and signing and sealing | design, teaching, sales, managing | install, operate, test, repair
So the sharpest difference is the **seal**: only a **PECE** may sign and seal.

# 3.2 The Board
The **Professional Regulatory Board of Electronics Engineering** is under the **Professional Regulation Commission (PRC)**, which works under RA 8981. It has **one chairman and two members**, appointed by the President.
**A member must be** a Filipino citizen and resident for at least 5 years in a row, of good moral character, a registered PECE and member of the APO, with 10 years of active practice, with no interest in a review center, and with no conviction for a crime of moral turpitude.
@Term of a Board member (Sec. 9)
**Powers:** gives the licensure exams; issues, suspends and revokes certificates; keeps the roster; adopts the Code of Ethics and the technical standards; looks into schools and workplaces; hears cases.

# 3.3 The licensure exam
**Who may take it:** a Filipino, or a foreigner whose country gives Filipinos the same right; of good moral character; with a BS degree in Electronics (and Communications) Engineering or its equivalent. The technician exam needs a two-year course, or the third year of the BS course.
**Subjects for ECE (Sec. 15):** mathematics, applied sciences, engineering economics, laws and ethics, electronics, communications, and computers and ICT. The Board may change them with the approval of the PRC. In practice they are grouped into four: Mathematics, GEAS, Electronics Engineering, and Electronic Systems and Technologies.
@Exam passing rule (Sec. 16)
An examinee who passes most subjects may take the others again, once.
@Removal exam (Sec. 16)
If the removal exam is failed, the whole exam must be taken again.
@Release of results (Sec. 17)
ex: did they pass?
Ana: 82, 71, 75, 70. Ben: 90, 85, 66, 78. Cora: 88, 59, 91, 80.
Ana has at least 70 in each subject. Ben has three passing subjects and one between 60 and 69. Cora has one below 60.
ans: Ana passes; Ben may take a removal exam; Cora fails

# 3.4 After the exam
1. Take the **oath** (Sec. 22).
2. Receive the **Certificate of Registration**. It stays valid until it is withdrawn, suspended or revoked.
3. Get the **Professional Identification Card**. It is renewed every three years under PRC rules.
4. Become a member of the **Accredited Professional Organization (APO)**, the **IECEP** (Institute of Electronics Engineers of the Philippines). Section 32 makes this automatic, and there is only **one** APO.
5. Continue learning. **Continuing Professional Development (CPD)** under RA 10912 is needed to renew the card. The number of units is set by the PRC and has changed over the years, so check the present rule.
**To become a PECE:**
@Experience for PECE (Sec. 18)
Responsible charge means being the one who decides and answers for the work
The applicant also needs a valid ECE certificate, the APO card, certifications from three PECEs, and an oral interview by the Board.

# 3.5 Practice
- Practice is a **personal** service. A company cannot be registered as an engineer, but registered engineers may form a partnership or corporation (Sec. 28).
- A PECE puts on every sheet the signature and **seal**, together with the **PTR** (professional tax receipt) number and the APO membership number (Sec. 29).
- A foreigner may work here only with a special permit for one project, with at least two Filipino counterparts.
@Special permit for a foreigner (Sec. 26)
- **Reciprocity** (Sec. 33): a foreigner may be licensed here only if his country treats Filipinos the same way.

# 3.6 Discipline and penalties
**No registration** for a person convicted of a crime of moral turpitude, guilty of immoral or dishonorable conduct, or of unsound mind (Sec. 21).
**Suspension or revocation**, after notice and hearing (Sec. 23): fraud in getting the license, malpractice, gross incompetence or negligence, unethical conduct, letting others use the seal, and breaking the law or its rules.
@Reinstatement (Sec. 24)
**Illegal acts** include practice without a license, using another person's certificate or a revoked one, false statements to be registered, and signing without the right to do so.
@Penalty (Sec. 35)

tip: Key ideas
- Only a PECE signs, seals and consults.
- Passing: 70% in **each** subject. There is no averaging.
- Board: 1 + 2, three-year term.
- One APO: the IECEP.

trap:
- Averaging the ratings.
- Saying that the PRC card and the certificate have the same validity.
- Thinking that an ECE may seal plans.
- Quoting RA 5734. It was repealed.
""", r"""
RA 9292 is known as the :: Electronics Engineering Law of 2004 :: ECE Act of 1969 :: Data Privacy Act of 2012 :: PRC Modernization Act of 2000 :: Approved on 17 April 2004.
Which law did RA 9292 repeal? :: RA 5734 :: RA 8981 :: RA 7925 :: RA 7920 :: The old ECE Act.
Who may sign and seal electronics plans? :: PECE :: ECE :: ECT :: Any engineering graduate :: Section 5.
How is a person registered as a PECE? :: By experience, certifications and an oral interview :: By a second written exam :: By a master's degree :: By paying a higher fee :: Section 18.
The Board of Electronics Engineering is composed of :: a chairman and two members :: a chairman and four members :: three members and no chairman :: seven members :: Section 6.
Members of the Board are appointed by the :: President of the Philippines :: IECEP president :: Senate :: PRC chairman :: From a list of nominees.
The term of a Board member is :: 3 years :: 2 years :: 5 years :: 6 years :: With one reappointment.
The passing rating in the board exam is :: 70% in each subject :: 75% average :: 70% average with no subject below 50% :: 60% in each subject :: Section 16.
When must the results of the exam be released, under RA 9292? :: Within 15 days :: Within 30 days :: Within 60 days :: Within 3 days :: Section 17.
The accredited professional organization of electronics engineers is the :: IECEP :: IIEE :: PICE :: PSME :: Section 32 allows only one.
A revoked registration may be reinstated after :: 2 years :: 6 months :: 5 years :: 10 years :: Section 24.
A special permit for a foreign professional is valid for up to :: 6 months :: 1 year :: 2 years :: 3 years :: Renewable every 6 months, Section 26.
How many Filipino counterparts must a foreign professional with a special permit have, at least? :: 2 :: 1 :: 5 :: None :: Section 26.
Which work may an Electronics Technician do? :: Install, test and repair :: Consulting :: Sign and seal plans :: Approve designs :: Non-engineering work.
Before practice, a new engineer must take :: the professional oath :: a loyalty exam :: a medical board :: a master's degree :: Section 22.
The Professional Regulation Commission works under :: RA 8981 :: RA 9292 :: RA 6713 :: RA 11058 :: The PRC Modernization Act of 2000.
Continuing professional development is required by :: RA 10912 :: RA 10173 :: RA 7925 :: RA 5734 :: The CPD Act of 2016.
Can a corporation be registered as an electronics engineer? :: No, practice is a personal service :: Yes, with SEC papers :: Yes, if it has one PECE :: Yes, for five years :: Section 28.
PTR on a sealed plan means :: Professional Tax Receipt :: Permit to Radiate :: Project Test Report :: Professional Training Record :: It is written with the seal.
Reciprocity means that a foreigner may be licensed here if :: his country gives Filipinos the same right :: he pays double :: he lives here for a year :: he marries a Filipino :: Section 33.
The certificate of registration is valid :: until withdrawn, suspended or revoked :: for 3 years :: for 5 years :: for 1 year :: Only the identification card is renewed.
How many PECEs must certify an applicant for PECE? :: 3 :: 1 :: 2 :: 5 :: Section 18.
A Board member must have practiced for at least :: 10 years :: 3 years :: 5 years :: 7 years :: Section 8.
A Board member may not have an interest in :: a review center :: a bank :: a farm :: a telecom company's shares :: It would be a conflict of interest.
The maximum fine under Section 35 of RA 9292 is :: ₱1,000,000 :: ₱100,000 :: ₱500,000 :: ₱5,000,000 :: The minimum is ₱100,000.
The maximum imprisonment under Section 35 of RA 9292 is :: 6 years :: 1 year :: 3 years :: 12 years :: The minimum is 6 months.
An examinee who fails the removal exam must :: take the whole exam again :: take only that subject again :: wait 10 years :: ask the court :: Section 16.
A registered ECE who does not renew the identification card :: may not practice until it is renewed :: loses the degree :: becomes an ECT :: must take the board exam again at once :: A valid certificate and card are both needed.
Suspension of a license may be ordered only after :: notice and hearing :: a newspaper report :: a phone call :: a vote of clients :: This is due process, Section 23.
The first president of the IECEP, founded in 1950, was :: Jose S. Alfonso :: Rosauro Calupitan :: Gregorio Zara :: Josefino Tolentino :: Calupitan was the first chairman of the Board of Examiners.
""")
c.cases(3, "Which license, as a minimum, fits this work: {}?", {"PECE": "signing and sealing the plans of a data center|offering consulting services to the public", "ECE": "designing a circuit board as an employee|teaching electronics engineering subjects in a university", "ECT": "repairing amplifiers in a service shop|installing and testing CCTV cameras under an engineer"}, "The scope in Section 5 gives: {k}.", ["Registered Electrical Engineer"])
@c.t(3)
def ratings(r):
    k = r.choice(["pass", "rem", "fail"]); hi = lambda: r.randint(70, 95); R = [hi() for _ in range(4)]
    if k == "rem": R[r.randrange(4)] = r.randint(60, 69)
    if k == "fail": R[r.randrange(4)] = r.randint(40, 59)
    A = {"pass": "Passed", "rem": "May take a removal exam", "fail": "Failed"}; w = {"pass": "Every subject is at least 70.", "rem": "Most subjects are at least 70 and the other is from 60 to 69.", "fail": "One subject is below 60, so a removal exam is not allowed."}[k]
    return Mc("An examinee has these ratings in the four subjects: ‹', '.join(map(str,R))›. Under Section 16 of RA 9292, what is the result?", [A[k], *[A[x] for x in A if x != k], "Passed, because of the average"], w)
@c.t(3)
def pece(r):
    y, t = r.randint(3, 12), r.randint(0, 4); ok = y >= 7 and t >= 2; a = "Yes" if ok else "No, not enough total experience" if y < 7 and t >= 2 else "No, not enough time in responsible charge" if y >= 7 else "No, both are not enough"
    return Mc("An ECE has ‹y› years of experience since registration, of which ‹t› in responsible charge. Is this enough experience to apply for PECE?", [a, *[x for x in ("Yes", "No, not enough total experience", "No, not enough time in responsible charge", "No, both are not enough") if x != a]], "Section 18 asks for at least 7 years, of which at least 2 in responsible charge.")
@c.t(3)
def pyear(r):
    y, k = r.randint(2015, 2026), r.choice([0, 1, 2]); q = [("An engineer was registered as ECE in ‹y› and has worked since then. In what year is the 7-year experience for PECE completed?", 7), ("A registration was revoked in ‹y›. When may the Board first consider a reinstatement?", 2), ("A Board member was appointed in ‹y› and reappointed once. When does the service end, at the latest?", 6)][k]
    return Mc(q[0], [f"{y + q[1]}", *[f"{y + z}" for z in (1, 2, 3, 5, 6, 7, 10) if z != q[1]][:3]], ["Section 18 asks for 7 years", "Section 24 asks for 2 years", "Two terms of 3 years make 6 years"][k] + ": ‹y› + ‹q[1]› = ‹y+q[1]›.")
@c.t(3)
def permit(r):
    m = r.choice([5, 9, 12, 15, 18, 24, 30]); v = -(-m // 6) - 1; return W("A foreign specialist has a project of ‹m› months in the Philippines. The first special permit is for 6 months. How many renewals are needed?", v, [v + 1, m // 6 + 2, -(-m // 12)], "renewals", "Permits needed: ‹m› ÷ 6, rounded up, is ‹v+1›. The first one is not a renewal: ‹ANS›.")
@c.t(3)
def release(r):
    import datetime as d
    a = d.date(r.randint(2025, 2028), r.choice([4, 10]), r.randint(8, 26)); f = lambda x: f"{x.day} {x:%B %Y}"
    return Mc("The last day of a board exam is ‹f(a)›. Under RA 9292, the results must be released not later than:", [f(a + d.timedelta(15)), f(a + d.timedelta(30)), f(a + d.timedelta(7)), f(a + d.timedelta(60))], "Section 17 gives 15 days: ‹f(a+d.timedelta(15))›.")
@c.t(3)
def finein(r):
    x = r.choice([50000, 80000, 100000, 250000, 750000, 1000000, 1500000, 2000000]); ok = 1e5 <= x <= 1e6; a = "Yes, it is inside the range" if ok else "No, it is below the minimum" if x < 1e5 else "No, it is above the maximum"
    return Mc("A court sets a fine of ‹peso(x)› for practice without a license. Is this amount allowed by Section 35 of RA 9292?", [a, *[y for y in ("Yes, it is inside the range", "No, it is below the minimum", "No, it is above the maximum", "No, only imprisonment is allowed") if y != a]], "The range is ₱100,000 to ₱1,000,000.")
