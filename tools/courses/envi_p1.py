from envi_core import *

c.module(1, "Nature and ecology", "Ecology", "Open environmental-science course notes", r"""
Name the levels of organization in ecology
Follow energy and matter through food webs
Describe the main cycles of matter
Compute population growth and a diversity index
""", r"""
Energy at a trophic level :: E_n=E_1(0.10)^{\,n-1}
Exponential growth :: N=N_0\,e^{rt}
Doubling time :: t_d=\frac{\ln2}{r}\approx\frac{70}{r(\%)}
Growth rate :: r=b-d+i-e
Logistic growth :: \frac{dN}{dt}=rN\left(1-\frac NK\right)
Simpson diversity index :: D=1-\sum p_i^2
Shannon diversity index :: H=-\sum p_i\ln p_i
Net primary production :: NPP=GPP-R
Photosynthesis :: 6\,CO_2+6\,H_2O\rightarrow C_6H_{12}O_6+6\,O_2
Mark and recapture :: N=\frac{M\,C}{R}
""", r"""
# 1.1 Ecology
**Ecology** studies how living things interact with each other and with their surroundings. **Environmental science** also asks what people do to these systems and how to repair them.
!levels | Levels of organization, from one living thing to the whole Earth. | 520
| Level | Meaning | Example
| Organism | one living thing | one milkfish
| Population | one species in one area | all milkfish in a bay
| Community | all populations in the area | fish, crabs, seaweed, plankton
| Ecosystem | community + nonliving parts | the bay with its water, light and salt
| Biome | large region with one climate | tropical rainforest
| Biosphere | all life on Earth | land, sea and air
**Biotic** factors are living. **Abiotic** factors are not: light, temperature, water, soil, salt.
A **habitat** is where a species lives. Its **niche** is what it does there: food, time, place, role.

# 1.2 Energy flow
Energy comes from the sun, moves in **one direction**, and leaves as heat.
@Photosynthesis
@Net primary production
where: GPP = gross primary production ; R = energy that plants use for their own respiration
| Trophic level | Name | Example
| 1 | producer | rice, algae
| 2 | primary consumer | grasshopper, zooplankton
| 3 | secondary consumer | frog, small fish
| 4 | tertiary consumer | snake, tuna
**Decomposers** (bacteria, fungi) break down dead matter from all levels.
@Energy at a trophic level
Only about **10%** passes to the next level (the ten percent rule). This is why food chains are short.
!pyramid | Energy pyramid with the ten percent rule. | 500
ex: energy for a snake
Plants hold 20,000 kJ. The snake is at level 4.
$ E_4&=20\,000(0.10)^{3}=20\ \mathrm{kJ}
ans: 20 kJ
**Biomagnification** goes the other way: a poison that stays in the body, such as mercury or DDT, gets **more** concentrated at each level.

# 1.3 Cycles of matter
Matter is used again and again.
| Cycle | Main store | Key steps
| Carbon | rocks, oceans | photosynthesis, respiration, burning
| Nitrogen | air (78% N₂) | fixation, nitrification, assimilation, ammonification, denitrification
| Phosphorus | rocks | weathering, uptake; **no gas step**
| Water | oceans | evaporation, condensation, precipitation, runoff
| Sulfur | rocks | volcanoes, burning of fuel, acid rain
!ncycle | Nitrogen cycle. | 520
In the nitrogen cycle, bacteria do most of the work:
- **Fixation:** N₂ to ammonia (Rhizobium in the roots of beans, also lightning).
- **Nitrification:** ammonia to nitrite, then to nitrate.
- **Denitrification:** nitrate back to N₂.

# 1.4 Species interactions
| Interaction | Species A | Species B | Example
| Mutualism | + | + | clownfish and sea anemone
| Commensalism | + | 0 | orchid on a tree
| Parasitism | + | − | tapeworm in a pig
| Predation | + | − | eagle and monkey
| Competition | − | − | two trees that want the same light
Some species have special names:
- A **keystone species** has a large effect for its small number, such as a sea star.
- An **indicator species** shows the health of a place, such as lichens for clean air.
- An **invasive species** comes from outside and spreads, such as the golden apple snail or the janitor fish.
- An **endemic species** lives only in one place, such as the tamaraw of Mindoro.

# 1.5 Succession
**Primary succession** starts on bare rock with no soil (new lava). **Pioneer species** such as lichens and mosses come first. **Secondary succession** starts where soil is left (after a fire or on an old farm), so it is faster. The stable last stage is the **climax community**.

# 1.6 Populations
@Growth rate
where: b = birth rate ; d = death rate ; i = immigration rate ; e = emigration rate
@Exponential growth
where: N_0 = number at the start ; r = growth rate for one unit of time
@Doubling time
@Logistic growth
where: K = carrying capacity, the largest number that the place can feed
!popgrow | Exponential and logistic growth. | 500
Logistic growth is fastest at **N = K/2**.
@Mark and recapture
where: M = animals marked in the first catch ; C = animals in the second catch ; R = marked animals in the second catch
ex: fish in a pond
60 fish are marked. The second catch has 50 fish, and 12 of them are marked.
$ N&=\frac{60(50)}{12}=250
ans: about 250 fish

# 1.7 Biodiversity
Biodiversity has three levels: **genetic**, **species** and **ecosystem** diversity.
@Simpson diversity index
where: p_i = part of all individuals that belongs to species i
@Shannon diversity index
Larger values mean more diversity. With only one species, both are zero.

tip: Key ideas
- Energy flows one way; matter cycles.
- About 10% of the energy goes up one level.
- Doubling time ≈ 70 divided by the growth in percent.

trap:
- Habitat (address) mixed up with niche (job).
- Biomagnification thought to fall with the level. It rises.
- Counting producers as level 2.
""", r"""
Which level includes the nonliving parts of a place? :: Ecosystem :: Community :: Population :: Organism :: Living and nonliving together.
All members of one species in one area form a :: population :: community :: biome :: niche :: One species.
All the populations of an area together form a :: community :: population :: habitat :: biosphere :: Many species.
Which one is an abiotic factor? :: Salt in the water :: Bacteria :: Algae :: Fungi :: Not living.
The role of a species in its ecosystem is its :: niche :: habitat :: biome :: range :: Its job.
What is the first trophic level? :: Producers :: Decomposers :: Herbivores :: Top predators :: Plants and algae.
About how much of the energy passes to the next trophic level? :: 10% :: 50% :: 90% :: 1% :: The ten percent rule.
Where does most of the lost energy in a food chain go? :: Heat from respiration :: Into the soil as minerals :: Back to the sun :: Into the next producer :: Energy leaves as heat.
Which statement about energy and matter is right? :: Energy flows one way, matter cycles :: Energy cycles, matter flows one way :: Both cycle :: Both are lost forever :: Core idea of ecosystems.
Why is mercury highest in large fish such as tuna? :: Biomagnification :: Eutrophication :: Denitrification :: Succession :: It builds up at each level.
Which cycle has no important gas step? :: Phosphorus :: Carbon :: Nitrogen :: Water :: Rock, soil, water.
What is the largest part of the air? :: Nitrogen :: Oxygen :: Argon :: Carbon dioxide :: 78%.
Bacteria that turn N₂ from the air into ammonia do :: nitrogen fixation :: denitrification :: nitrification :: ammonification of waste :: Rhizobium.
Nitrate goes back to N₂ gas by :: denitrification :: fixation :: assimilation :: nitrification :: Back to the air.
Which process takes CO₂ out of the air? :: Photosynthesis :: Respiration :: Burning of coal :: Decay :: Plants use it.
In commensalism, one species gains and the other :: is not affected :: gains too :: is harmed :: dies :: + and 0.
In mutualism :: both species gain :: only one species gains :: both species lose :: one species eats the other :: + and +.
A species with a large effect for its small number is a :: keystone species :: pioneer species :: invasive species :: climax species :: Remove it and the system changes.
Lichens that die show dirty air. They are :: indicator species :: keystone species :: invasive species :: top consumers :: They show the health of a place.
A species found only in one place on Earth is :: endemic :: invasive :: exotic :: extinct :: The tamaraw is one.
Succession on fresh lava is :: primary succession :: secondary succession :: climax succession :: regression :: No soil at the start.
Why is secondary succession faster? :: Soil and seeds are already there :: There is no competition :: The rock is new :: No plants are needed :: Soil is left.
What are the first species on bare rock called? :: Pioneer species :: Climax species :: Endemic species :: Keystone species :: Lichens, mosses.
What is the carrying capacity? :: The largest number that the place can support :: The number of births in a year :: The weight of all animals :: The number at the start :: K.
At which number is logistic growth the fastest? :: K/2 :: K :: 2K :: Near zero :: The steepest point of the S curve.
What is the shape of a logistic growth curve? :: S :: J :: U :: A straight line :: It levels off at K.
A population grows 2% a year. About how long does it take to double? :: 35 years :: 2 years :: 50 years :: 70 years :: 70/2.
Which factor depends on the density of the population? :: Disease :: A typhoon :: A volcanic eruption :: A drought :: It spreads faster in a crowd.
What are the three levels of biodiversity? :: Genes, species, ecosystems :: Air, water, land :: Plants, animals, people :: Producers, consumers, decomposers :: Three levels.
Which organisms return nutrients to the soil? :: Decomposers :: Producers :: Tertiary consumers :: Herbivores :: Bacteria and fungi.
Which one is a biome? :: Tropical rainforest :: One pond :: One coconut tree :: A herd of deer :: A large region with one climate.
""")
@c.t(1)
def ten(r):
    E, n_ = r.choice([10000, 20000, 25000, 40000, 50000, 80000]), r.choice([2, 3, 4]); w = {2: "primary consumers", 3: "secondary consumers", 4: "tertiary consumers"}[n_]; k = r.random() < .65; v = E * .1 ** (n_ - 1); return N(r"The producers of an ecosystem hold ‹cm(E)› kJ. Use the ten percent rule and find the energy that reaches the ‹w›.", v, [v * 10, v / 10, E * .9 ** (n_ - 1), E / n_], "kJ", r"The ‹w› are at level ‹n_›: \(‹gr(E)›(0.10)^{‹n_-1›}\) kJ. The answer is ‹ANS›.") if k else N(r"The ‹w› of an ecosystem need ‹cm(v)› kJ. How much energy must the producers hold with the ten percent rule?", E, [E / 10, E * 10, v * n_, v], "kJ", r"\(\frac{‹gr(v)›}{(0.10)^{‹n_-1›}}\) kJ. The answer is ‹ANS›.")
@c.t(1)
def dbl(r):
    p = r.choice([1, 1.2, 1.4, 1.6, 2, 2.5, 3, 3.5, 5]); k = r.random() < .5; v = math.log(2) / (p / 100); return N(r"A town grows by ‹p›% a year (continuous growth). Find its doubling time.", v, [100 / p, v / 2, 50 / p * .5, 10 * p], "years", r"\(\frac{\ln2}{‹p/100›}\) years. The answer is ‹ANS›.", 3) if k else N(r"A colony of bacteria doubles every ‹round(p*10)› minutes. Find its growth rate for one minute.", math.log(2) / round(p * 10) * 100, [100 / round(p * 10), 200 / round(p * 10), math.log(2) * round(p * 10)], r"\%", r"\(r=\frac{\ln2}{‹round(p*10)›}=‹math.log(2)/round(p*10)›\). In percent, this is ‹ANS›.")
@c.t(1)
def expo(r):
    N0, p, t = r.choice([500, 800, 2000, 12000, 50000, 120000]), r.choice([1, 1.5, 2, 3, 4, 5]), r.choice([5, 10, 15, 20, 25]); v = N0 * math.exp(p / 100 * t); return I(r"A population of ‹cm(N0)› grows exponentially at ‹p›% a year. Find its size after ‹t› years (nearest whole number).", round(v), [round(N0 * (1 + p / 100 * t)), round(N0 * math.exp(-p / 100 * t)), round(N0 * (1 + p / 100)), round(v * 1.35)], "", r"\(‹gr(N0)›\,e^{‹p/100›(‹t›)}\). The answer is ‹ANS›.")
@c.t(1)
def logi(r):
    r_, K, f = r.choice([.1, .2, .3, .4, .5]), r.choice([500, 1000, 2000, 4000]), r.choice([.1, .2, .25, .5, .75, .8]); n_ = round(K * f); return N(r"A population of ‹n_› animals has r = ‹r_› per year and a carrying capacity of ‹cm(K)›. Find its logistic growth rate now.", r_ * n_ * (1 - f), [r_ * n_, r_ * n_ * f, r_ * K * (1 - f), r_ * n_ * (1 + f)], "animals/year", r"\(‹r_›(‹n_›)\left(1-\frac{‹n_›}{‹gr(K)›}\right)\) animals/year. The answer is ‹ANS›.")
@c.t(1)
def mrk(r):
    M, C, R = r.choice([40, 50, 60, 80, 100, 120]), r.choice([40, 50, 60, 75, 90]), r.choice([5, 8, 10, 12, 15, 20]); assert R < C and M * C % R == 0; return I(r"Students mark ‹M› fish and let them go. In the second catch of ‹C› fish, ‹R› are marked. Estimate the population.", M * C // R, [M + C - R, M * R // C + M, C * R, M * C // R // 2], "fish", r"\(\frac{‹M›(‹C›)}{‹R›}\). The answer is ‹ANS›.")
@c.t(1)
def simp(r):
    P = r.choice([[50, 30, 20], [40, 40, 20], [60, 30, 10], [70, 20, 10], [25, 25, 50], [40, 30, 20, 10], [25, 25, 25, 25], [80, 10, 10]]); r.shuffle(P); p = [x / 100 for x in P]; k = r.random() < .55; T = ", ".join(map(str, P[:-1])) + f" and {P[-1]}"; s2 = sum(x * x for x in p); H = -sum(x * math.log(x) for x in p); e1 = "+".join(f"{x:g}^2" for x in p); e2 = "+".join(f"{x:g}\\ln{x:g}" for x in p); L = len(P); return N(r"A plot has ‹T› plants of ‹L› species. Find the Simpson index D = 1 − Σp².", 1 - s2, [s2, 1 / s2, H], "", r"\(1-(‹e1›)\). The answer is ‹ANS›.") if k else N(r"A plot has ‹T› plants of ‹L› species. Find the Shannon index H.", H, [1 - s2, H / math.log(10) * .9, H * 1.443], "", r"\(-(‹e2›)\). The answer is ‹ANS›.")
@c.t(1)
def rate(r):
    P, b, d_, i, e = r.choice([20, 40, 50, 80, 100]) * 1000, r.randint(18, 32), r.randint(5, 12), r.randint(2, 9), r.randint(1, 8); v = (b - d_ + i - e) / 10; return N(r"In a town, each 1,000 people have ‹b› births, ‹d_› deaths, ‹i› arrivals and ‹e› departures in a year. Find the growth rate.", v, [(b - d_) / 10, (b + d_ + i + e) / 10, (b - d_ - i + e) / 10, v * 10], r"\%", r"\(r=\frac{‹b›-‹d_›+‹i›-‹e›}{1000}\times100\). The answer is ‹ANS›.")
c.cases(1, "Which interaction is this: {}?", {"Mutualism": "a clownfish cleans a sea anemone, and the anemone protects it|bees take nectar and carry pollen|Rhizobium lives in bean roots and gives nitrogen for sugar", "Commensalism": "an orchid grows on a tree and does not harm it|barnacles ride on a whale without effect|birds nest in a tree that does not gain or lose", "Parasitism": "a tapeworm lives in a pig|ticks feed on a carabao|a mosquito takes blood from a cow", "Predation": "a Philippine eagle hunts a monkey|a snake eats a rat in a rice field|a heron catches fish", "Competition": "two trees grow for the same sunlight|two species of fish eat the same algae|weeds and rice take the same nutrients"}, "The interaction is {k}.")
c.cases(1, "Which trophic level is this: {}?", {"Producer": "phytoplankton in a lake|rice in a field|seaweed on a reef", "Primary consumer": "a grasshopper that eats rice leaves|a carabao that eats grass|zooplankton that eat algae", "Secondary consumer": "a frog that eats grasshoppers|a small fish that eats zooplankton", "Tertiary consumer": "a snake that eats frogs that eat grasshoppers|a tuna that eats small fish that eat zooplankton", "Decomposer": "fungi on a dead log|bacteria in fallen leaves"}, "It is: {k}.")
c.cases(1, "Which step of the nitrogen cycle is this: {}?", {"Nitrogen fixation": "bacteria in bean roots change N₂ to ammonia|lightning makes nitrogen oxides from N₂", "Nitrification": "bacteria change ammonia to nitrite and nitrate|ammonium in the soil becomes nitrate", "Denitrification": "bacteria in wet soil change nitrate back to N₂ gas|nitrate leaves the soil as nitrogen gas", "Assimilation": "roots take in nitrate and plants make protein|a plant builds DNA from nitrate", "Ammonification": "decomposers change dead leaves and waste to ammonia|the protein of a dead fish becomes ammonia"}, "The step is {k}.")
c.cases(1, "What kind of species is this: {}?", {"Keystone species": "a sea star that keeps mussels from covering the shore|an otter whose loss would destroy the kelp forest", "Indicator species": "lichens that disappear when the air is dirty|frogs that decline first when a stream is polluted|mayfly larvae that live only in clean water", "Invasive species": "the janitor fish that fills Philippine rivers|the golden apple snail in rice fields|water hyacinth that covers a lake", "Endemic species": "the tamaraw that lives only on Mindoro|the Philippine tarsier found only in this country", "Pioneer species": "mosses that grow first on new lava|lichens on bare rock"}, "It is an example of: {k}.")

c.module(2, "Natural systems and resources", "Systems and resources", "Open environmental-science course notes", r"""
Describe the atmosphere, hydrosphere, lithosphere and biosphere
Write a water balance for a watershed
Sort resources into renewable and nonrenewable
Compute runoff, groundwater flow and the life of a reserve
""", r"""
Water balance :: P=Q+ET+I+\Delta S
Rational method for runoff :: Q=\frac{C\,i\,A}{360}
Darcy's law :: Q=K\,A\,\frac{\Delta h}{L}
Static life of a reserve :: T=\frac{R}{C_0}
Life with growing use :: T=\frac1k\ln\left(\frac{kR}{C_0}+1\right)
Temperature with height :: T=T_0-6.5\,h
Residence time :: t=\frac VQ
Maximum sustainable yield :: MSY=\frac{rK}{4}
Soil loss (USLE) :: A=R\,K\,LS\,C\,P
""", r"""
# 2.1 Four spheres
| Sphere | What it is
| Atmosphere | the air
| Hydrosphere | all water: sea, rivers, ice, groundwater
| Lithosphere | rocks and soil of the crust
| Biosphere | all living things

# 2.2 The atmosphere
Dry air is 78% nitrogen, 21% oxygen, 0.9% argon and about 0.04% carbon dioxide.
!atm | Layers of the atmosphere. | 460
| Layer | Height (about) | Notes
| Troposphere | 0–12 km | weather; gets colder upward
| Stratosphere | 12–50 km | **ozone layer**; gets warmer upward
| Mesosphere | 50–85 km | coldest; meteors burn
| Thermosphere | above 85 km | very hot, thin; ionosphere, auroras
@Temperature with height
where: T_0 = temperature at the ground in °C ; h = height in km
In a **temperature inversion**, warm air lies on top of cold air. The air cannot rise, so smoke stays near the ground.

# 2.3 Water
About **97%** of all water is salt water. Of the fresh water, most is ice and groundwater. Rivers and lakes hold less than 1% of it.
!watercycle | The water cycle. | 540
@Water balance
where: P = precipitation ; Q = runoff ; ET = evapotranspiration ; I = infiltration to groundwater ; \Delta S = change in storage
@Residence time
where: V = volume of the lake or tank ; Q = flow
A **watershed** is all the land that drains to one river or lake. A **watershed divide** is the ridge between two of them.
@Rational method for runoff
where: C = runoff coefficient: 0.1–0.3 for forest, 0.7–0.95 for concrete ; i = rain intensity in mm/h ; A = area in hectares ; Q = peak flow in m³/s
ex: a parking lot
A lot of 2 ha with C = 0.9 gets 80 mm/h of rain.
$ Q&=\frac{0.9(80)(2)}{360}=0.4\ \mathrm{m^3/s}
ans: 0.4 m³/s
**Groundwater** fills the pores of an **aquifer**. The **water table** is its top. If wells near the sea pump too much, salt water comes in (**saltwater intrusion**) and the land can sink (**subsidence**).
@Darcy's law
where: K = hydraulic conductivity ; A = cross section ; \Delta h/L = hydraulic gradient

# 2.4 Soil
!soil | Soil horizons. | 400
Soil has minerals (about 45%), organic matter (5%), water (25%) and air (25%). Sand drains fast, clay holds water, and **loam** (a mix) is best for crops.
@Soil loss (USLE)
where: R = rain factor ; K = soil factor ; LS = slope length and steepness ; C = cover ; P = practice, such as contour farming
**Erosion** is stopped by plants, terraces (as in Ifugao), contour plowing and windbreaks.

# 2.5 Resources
| Type | Examples | Rule for use
| Renewable, not used up | sun, wind, tides | use freely
| Renewable, can be used up | forests, fish, fresh water, soil | use slower than it regrows
| Nonrenewable | coal, oil, natural gas, metals | save, reuse, recycle, replace
@Static life of a reserve
where: R = reserve ; C_0 = use in one year
@Life with growing use
where: k = yearly growth of the use
A **reserve** can be mined with profit today. A **resource** is all of it, also the part not found yet.
@Maximum sustainable yield
where: r = growth rate ; K = carrying capacity
This is the largest catch each year that a fish stock can replace. The stock is then K/2.
The **tragedy of the commons**: if a resource is free for all, each user takes more, and it is destroyed.

# 2.6 Philippine resources
- **Mangroves** protect the coast from storm surge and are a nursery for fish.
- **Coral reefs:** the country is in the Coral Triangle, the center of marine diversity.
- **Geothermal energy:** many fields, because of the volcanoes (Tiwi, Mak-Ban, Leyte).
- **Minerals:** nickel, copper, gold.
Forest loss comes from logging, slash-and-burn farming (**kaingin**), mining and new towns. The result is erosion, floods and loss of species.

tip: Key ideas
- Ozone is good in the stratosphere and bad near the ground.
- Concrete raises C, so floods rise with it.
- Growing use shortens the life of a reserve.

trap:
- Area in m² put in the rational formula with 360. It needs hectares.
- "Renewable" thought to mean "cannot run out". Fish can.
- Reserve mixed up with resource.
""", r"""
In which layer does the weather happen? :: Troposphere :: Stratosphere :: Mesosphere :: Thermosphere :: The lowest layer.
Where is the ozone layer? :: Stratosphere :: Troposphere :: Mesosphere :: Exosphere :: 12 to 50 km.
What does the ozone layer do? :: It takes in ultraviolet light :: It traps most of the heat :: It makes rain :: It holds the clouds :: UV-B and UV-C.
In the troposphere, the temperature with height :: falls :: rises :: stays equal :: doubles :: About 6.5 °C each km.
What happens in a temperature inversion? :: Warm air above keeps pollution near the ground :: Cold air above lifts the smoke :: The ozone layer opens :: Rain falls faster :: No mixing.
About how much of the water on Earth is salt water? :: 97% :: 50% :: 75% :: 3% :: Oceans.
Where is most of the fresh water? :: In ice and groundwater :: In rivers :: In clouds :: In lakes :: Rivers and lakes hold very little.
Water vapor that leaves plants through the leaves is :: transpiration :: infiltration :: condensation :: percolation :: Part of evapotranspiration.
Water that soaks into the soil is :: infiltration :: runoff :: evaporation :: precipitation :: It feeds the groundwater.
All the land that drains to one river is its :: watershed :: aquifer :: delta :: estuary :: Also called a catchment.
A layer of rock or sand that holds and gives water is an :: aquifer :: estuary :: aquitard :: horizon :: Wells use it.
Too much pumping near the sea causes :: saltwater intrusion :: eutrophication :: acid rain :: thermal inversion :: Salt water moves in.
The land sinks when too much groundwater is taken. This is :: subsidence :: erosion :: weathering :: succession :: Seen in Metro Manila and Bulacan.
Which surface has the highest runoff coefficient? :: Concrete :: Forest :: Lawn :: Rice field :: Near 0.9.
Paving a forest makes the flood peak :: higher and earlier :: lower and later :: lower but earlier :: the same :: Less infiltration.
Which soil is best for most crops? :: Loam :: Pure sand :: Pure clay :: Gravel :: A mix.
Which soil horizon is the topsoil? :: A :: B :: C :: R :: With organic matter.
Which soil lets water pass fastest? :: Sand :: Silt :: Clay :: Loam :: Large pores.
Rock breaking into small parts in place is :: weathering :: erosion :: deposition :: leaching :: Erosion moves it.
Which practice reduces erosion on a slope? :: Terraces :: Plowing up and down the slope :: Burning the cover :: Removing trees :: They slow the water.
Which one is a nonrenewable resource? :: Natural gas :: Wind :: Timber :: Fish :: It forms over millions of years.
Which resource is renewable but can be used up? :: Groundwater :: Sunlight :: Coal :: Wind :: If used faster than it refills.
What part of a mineral resource can be mined with profit now? :: The reserve :: The total resource :: The tailings :: The overburden :: Known and economic.
If the use of a reserve grows each year, its life :: gets shorter :: gets longer :: stays equal :: becomes endless :: Compare with R/C.
The "tragedy of the commons" is about :: overuse of a shared resource :: loss of private land :: high prices :: natural disasters :: Each user takes more.
At the maximum sustainable yield, the fish stock is about :: half of the carrying capacity :: the full carrying capacity :: zero :: twice the carrying capacity :: The fastest growth.
What protects the coast from storm surge and is a nursery for fish? :: Mangroves :: Rice fields :: Sand mines :: Fishponds :: Coastal forests.
What is kaingin? :: Slash-and-burn farming :: Fish farming in cages :: Terrace farming :: Mining by hand :: It clears forest.
Which energy source uses heat from volcanic areas? :: Geothermal :: Biomass :: Hydro :: Tidal :: Tiwi, Mak-Ban, Leyte.
A place where a river meets the sea is an :: estuary :: aquifer :: divide :: oasis :: Fresh and salt water mix.
""")
@c.t(2)
def rat(r):
    C, w = r.choice([(.9, "concrete"), (.8, "a business area"), (.5, "houses with gardens"), (.2, "forest"), (.35, "lawns"), (.7, "a dense town")]); i, A = r.choice([40, 50, 60, 80, 100, 120]), r.choice([2, 4, 5, 9, 12, 18, 25, 30]); v = C * i * A / 360; return N(r"Rain of ‹i› mm/h falls on ‹A› ha of ‹w› (C = ‹C›). Find the peak runoff.", v, [C * i * A / 3600, i * A / 360, (1 - C) * i * A / 360, C * i * A / 36], "m^3/s", r"\(\frac{‹C›(‹i›)(‹A›)}{360}\) m³/s. The answer is ‹ANS›.")
@c.t(2)
def paved(r):
    a, b, i, A = r.choice([.15, .2, .25, .3]), r.choice([.6, .7, .8, .9]), r.choice([50, 60, 90, 100]), r.choice([6, 10, 12, 20, 36]); return N(r"A forest of ‹A› ha (C = ‹a›) becomes a mall with parking (C = ‹b›). Rain falls at ‹i› mm/h. By how much does the peak runoff rise?", (b - a) * i * A / 360, [b * i * A / 360, a * i * A / 360, (b + a) * i * A / 360], "m^3/s", r"\(\frac{(‹b›-‹a›)(‹i›)(‹A›)}{360}\) m³/s. The answer is ‹ANS›.")
@c.t(2)
def bal(r):
    P, Q, E, I_ = r.choice([1800, 2000, 2200, 2500, 3000]), r.choice([700, 800, 900, 1000]), r.choice([600, 700, 750, 800]), r.choice([200, 250, 300, 350]); assert P > Q + E + I_; k = r.random() < .5; v = P - Q - E - I_; return N(r"A watershed gets ‹cm(P)› mm of rain in a year. Runoff is ‹Q› mm, evapotranspiration ‹E› mm and infiltration ‹I_› mm. Find the change in storage.", v, [P - Q - E, Q + E + I_, P - Q - E + I_], "mm", r"\(‹P›-‹Q›-‹E›-‹I_›\) mm. The answer is ‹ANS›.") if k else N(r"A watershed gets ‹cm(P)› mm of rain in a year, and ‹Q› mm runs off. Which part of the rain is runoff?", Q / P * 100, [(1 - Q / P) * 100, E / P * 100, P / Q * 10], r"\%", r"\(\frac{‹Q›}{‹P›}\times100\). The answer is ‹ANS›.")
@c.t(2)
def darcy(r):
    K, A, h, L = r.choice([5, 8, 10, 15, 20, 25]), r.choice([200, 300, 500, 800]), r.choice([2, 3, 4, 5, 6]), r.choice([100, 200, 250, 400, 500]); return N(r"An aquifer has K = ‹K› m/day and a cross section of ‹A› m². The water level falls ‹h› m in ‹L› m. Find the flow.", K * A * h / L, [K * A * L / h / 1000, K * A * h, K * h / L, K * A / L], "m^3/day", r"\(‹K›(‹A›)\frac{‹h›}{‹L›}\) m³/day. The answer is ‹ANS›.")
@c.t(2)
def life(r):
    R, C0, k_ = r.choice([500, 800, 1000, 1200, 2000]), r.choice([10, 16, 20, 25, 40]), r.choice([2, 3, 4, 5]); j = r.random() < .35; T = 100 / k_ * math.log(k_ / 100 * R / C0 + 1); return N(r"A reserve of ‹cm(R)› Mt is used at ‹C0› Mt a year. Find its life if the use does not change.", R / C0, [C0 / R * 1000, R / C0 / 2, T], "years", r"\(\frac{‹gr(R)›}{‹C0›}\) years. The answer is ‹ANS›.") if j else N(r"A reserve of ‹cm(R)› Mt is used at ‹C0› Mt a year, and the use grows ‹k_›% a year. Find its life.", T, [R / C0, R / C0 / (1 + k_ / 100), T * 1.4, R / C0 * k_], "years", r"\(\frac{1}{‹k_/100›}\ln\left[\frac{‹k_/100›(‹gr(R)›)}{‹C0›}+1\right]\) years. The answer is ‹ANS›.")
@c.t(2)
def lapse(r):
    T, h = r.choice([26, 28, 30, 32, 34]), r.choice([.8, 1.2, 1.5, 2, 2.4, 2.9, 3, 5]); return N(r"The air at sea level is ‹T› °C. Estimate the temperature at a height of ‹h› km (fall of 6.5 °C for each km).", T - 6.5 * h, [T + 6.5 * h, T - 9.8 * h, T - h, 6.5 * h], "^\\circ C", r"\(‹T›-6.5(‹h›)\). The answer is ‹ANS›.")
@c.t(2)
def msy(r):
    r_, K = r.choice([.2, .3, .4, .5, .6, .8]), r.choice([1000, 2000, 5000, 8000, 12000]); return N(r"A fish stock has r = ‹r_› per year and a carrying capacity of ‹cm(K)› tonnes. Find the maximum sustainable yield.", r_ * K / 4, [r_ * K, r_ * K / 2, K / 2, K / 4], "t/year", r"\(\frac{‹r_›(‹gr(K)›)}{4}\) t/year. The answer is ‹ANS›.")
@c.t(2)
def resi(r):
    V, Q = r.choice([2, 4, 6, 9, 15, 30]), r.choice([5, 8, 10, 12, 20]); v = V * 1e6 / Q / 86400; return N(r"A lake holds ‹V› million m³ of water. A river brings ‹Q› m³/s and the same amount leaves. Find the residence time.", v, [v * 24, V / Q * 100, v / 7, v * 2], "days", r"\(\frac{‹V›\times10^6}{‹Q›}=‹V*1e6/Q›\) s. With 86 400 s in a day, this is ‹ANS›.")
c.cases(2, "Which layer of the atmosphere is this: {}?", {"Troposphere": "clouds, rain and typhoons form here|the layer that we breathe|it gets about 6.5 °C colder for each km", "Stratosphere": "it holds the ozone layer|jets fly at its lower edge and it gets warmer with height", "Mesosphere": "most meteors burn up here|the coldest layer, between 50 and 85 km", "Thermosphere": "auroras appear here|it holds most of the ionosphere, which reflects some radio waves"}, "The layer is the {k}.")
c.cases(2, "What kind of resource is this: {}?", {"Nonrenewable": "coal in a mine on Semirara|natural gas from Malampaya|nickel ore in Palawan|crude oil", "Renewable, can be used up": "tuna in the Celebes Sea|trees of a dipterocarp forest|groundwater of an aquifer|topsoil of a farm", "Renewable, not used up": "sunlight on a roof|wind at Bangui|the tides in a strait"}, "It is: {k}.", extra=("Recycled only",))
c.cases(2, "Which part of the water cycle is this: {}?", {"Evaporation": "sea water becomes vapor in the sun|a wet road dries at noon", "Condensation": "vapor becomes small drops in a cloud|drops form on a cold glass", "Precipitation": "rain falls on a mountain|hail falls in a storm", "Transpiration": "water vapor leaves the leaves of a tree|a corn field gives water vapor through its leaves", "Infiltration": "rain soaks into the soil of a forest|water from a rice field enters the ground", "Runoff": "rain flows over a concrete lot to a drain|water runs down a bare slope into a river"}, "This is {k}.")
c.cases(2, "What is the problem here: {}?", {"Saltwater intrusion": "wells near the coast begin to taste salty|too much pumping brings sea water into an aquifer", "Subsidence": "a town sinks a few centimetres a year because of deep wells|the ground level falls after years of pumping", "Erosion": "a bare slope loses its topsoil in heavy rain|a riverbank is carried away by the water", "Siltation": "a dam fills with mud from the mountains|a river gets shallow because of soil from the slopes", "Deforestation": "a hill is cleared by kaingin|illegal loggers remove the trees of a watershed"}, "The problem is {k}.")
