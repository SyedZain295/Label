# Source-based re-grade of Set 4 (grader: Claude, AI-assisted, single grader). Pages read 2026-12-09/10 via WebFetch.
# Scale: 2 direct, 1 materially helpful but incomplete, 0 irrelevant/not covered, 'U' = UNVERIFIED (source not readable).
D='Diabetes UK · Understanding food labels';N='NHS · Food labels';E='European Commission · Nutrition claims'
LK='Lebensmittelklarheit · 30 Prozent weniger Zucker auf Müsli';P='Verbraucherzentrale · Lebensmittel-Kennzeichnung: Was muss drauf stehen?'
C='Verbraucherzentrale · Convenience Food: Inhaltsstoffe und Lebensmittelkennzeichnung';O='Öko-Test · Lebensmittelkennzeichnung: Das muss auf der Verpackung stehen'
YE='Your Europe · Food labelling';YD='Your Europe · Lebensmittelkennzeichnung';DD='diabetesDE · Nährwerttabelle verstehen'
LE='Label Guide · Scaling a label to a portion';LD='Label Guide · Von 100 g zur Portion'
LKA='Lebensmittelklarheit · Alkohol in Lebensmitteln';DGE='DGE · FAQ Alkohol'
URL={D:'https://www.diabetes.org.uk/living-with-diabetes/eating/food-shopping-for-diabetes/understanding-food-labels',
N:'https://www.nhs.uk/live-well/eat-well/food-guidelines-and-food-labels/how-to-read-food-labels/',
E:'https://food.ec.europa.eu/food-safety/labelling-and-nutrition/nutrition-and-health-claims/nutrition-claims_en',
LK:'https://www.lebensmittelklarheit.de/fragen-antworten/angabe-30-prozent-weniger-zucker-auf-muesli',
P:'https://www.verbraucherzentrale.de/wissen/lebensmittel/kennzeichnung-und-inhaltsstoffe/lebensmittelkennzeichnung-was-muss-drauf-stehen-5430',
C:'https://www.verbraucherzentrale.de/wissen/lebensmittel/kennzeichnung-und-inhaltsstoffe/convenience-food-inhaltsstoffe-und-lebensmittelkennzeichnung-30449',
O:'https://www.oekotest.de/essen-trinken/Lebensmittelkennzeichnung-Das-muss-auf-der-Verpackung-stehen_95712_1.html',
YE:'https://europa.eu/youreurope/business/product-rules-compliance/food/labelling-rules/',
YD:'(German version of the Your Europe page; not opened)',DD:'https://www.diabetesde.org/naehrwerttabelle-verstehen',
LE:'#portionExample (in-app worked example)',LD:'#portionExample (in-app worked example)',
LKA:'https://www.lebensmittelklarheit.de/informationen/alkohol-lebensmitteln-nicht-immer-leicht-zu-erkennen',DGE:'https://www.dge.de/gesunde-ernaehrung/faq/alkohol/'}
Q=['K%02d'%i for i in range(1,13)]+['L%02d'%i for i in range(1,13)]
# (grade, evidence quote/location)
G={}
def s(g,q,gr,ev):G.setdefault(g,{})[q]=(gr,ev)
# --- Diabetes UK
for q,gr,ev in [
('K01',2,'Section on back-of-pack: "compare two products like for like per 100g"'),
('K02',2,'Front-of-pack traffic lights: "voluntary and only an addition to the back of pack labelling, which is mandatory"'),
('K03',0,'Basis of colours not stated; RI percentages are "per portion"'),
('K04',1,'"Low fat: 3g or less per 100g"; "Low sugar: less than 5g per 100g". No high/medium thresholds, no saturates/salt'),
('K05',1,'"Information on the back of a pack is compulsory"; "Not everything you buy will have nutritional information". No exemptions, no size rule'),
('K06',1,'"claims such as fat free or low fat can be confusing"; low-fat threshold given; says nothing on claims being regulated'),
('K07',0,'not covered'),('K08',0,'"Not everything you buy will have nutritional information" - does not address imported/online'),
('K09',2,'"Reference intake (RI) percentages are given per portion"'),
('K10',1,'Front-of-pack colour-coded fat, saturated fat, sugar, salt and calories; refers to portions; no energy value per serving stated explicitly'),
('K11',2,'Ingredients on back of pack: "listed in order, starting with the highest-quantity ingredient first" (quantity, not weight - borderline)'),
('K12',2,'"A manufacturer\'s definition of a portion or serving size may be different from yours"'),
('L01',1,'"syrup, invert syrup, cane sugar, molasses or anything ending in -ose ... in the first three ingredients" - no glucose syrup/honey/juice (English page)'),
('L07',1,'Lists energy, fat, saturates, carbohydrates, sugars, fibre, salt; protein not mentioned (English page)'),
('L09',2,'Compare "like for like per 100g" (English page)'),('L11',1,'"Reduced fat or sugar: at least 30 per cent less ..." ; "less sweet" not addressed (English page)')]:s(D,q,gr,ev)
# --- NHS
for q,gr,ev in [
('K01',1,'"All nutrition information is provided per 100 grams or per 100 millilitres and sometimes per portion"; no advice to compare on it'),
('K02',0,'colour coding described; voluntary/compulsory not stated'),
('K03',1,'colours described with per-100g high/low thresholds in the list, but basis not stated outright'),
('K04',2,'High fat >17.5 g/100 g, low <=3 g; high sugars >22.5 g/100 g, low <=5 g'),
('K05',1,'"All pre-packed foods have a nutrition information label on the back or side of the packaging"; no exemptions, no size rule'),
('K06',0,'thresholds for consumers only; manufacturer claim rules not covered'),('K07',0,'not covered'),('K08',0,'not covered (back/side statement does not address imports/online)'),
('K09',1,'mentions percentage of reference intake; not stated as per portion'),
('K10',2,'Front-of-pack: "usually give a quick guide to" energy, fat, saturates, sugars, salt; energy "in a serving or portion"'),
('K11',1,'"must have a list of ingredients" on the packaging or attached label; "descending order of weight". No back/side location'),
('K12',2,'"the manufacturer\'s idea of a portion may be different from yours"'),
('L07',2,'"They must also include information on fat, saturates, carbohydrate, sugars, protein and salt" (English page)'),
('L09',1,'"All nutrition information is provided per 100 grams or per 100 millilitres" - no advice to prefer it over portion (English page)')]:s(N,q,gr,ev)
# --- EC
s(E,'K06',2,'"low fat" only if <=3 g/100 g solids (1.5 g/100 ml liquids); "high fibre" only if >=6 g/100 g')
s(E,'L02',2,'"SUGARS-FREE ... may only be made where the product contains no more than 0,5 g of sugars per 100 g or 100 ml" (English page)')
s(E,'L11',1,'reduced-sugars condition and general 30% reduction rule; "less sweet" not covered (English page)')
# --- Lebensmittelklarheit 30%
s(LK,'L02',0,'page covers reduced-sugar (30%) claim; zuckerfrei 0.5 g not mentioned')
s(LK,'L04',0,'natursüß not mentioned')
s(LK,'L11',1,'teaser lists "weniger süß" among claims that sound low-sugar ("Doch das stimmt nicht immer"); main text is the 30% reduced-sugar rule')
# --- VZ 5430
for q,gr,ev in [('K11',1,'"absteigender Reihenfolge ihres Gewichtsanteils"; location on pack not stated (German page)'),
('L05',1,'Nutri-Score described as front-of-pack traffic-light label; calculation/meaning of A-E not explained'),
('L06',1,'"viele Unternehmen zeigen ihn bereits freiwillig" - implies voluntary, no explicit rule'),
('L07',2,'Energy kcal+kJ, fat (saturates), carbohydrates (sugars), protein, salt'),
('L08',0,'only dietary supplements named as excluded; unprocessed/small packs/direct sale/alcohol not covered'),
('L09',1,'"bezogen auf 100 Gramm oder 100 Milliliter" - no contrast with portion'),('L12',0,'not covered')]:s(P,q,gr,ev)
# --- VZ Convenience
for q,gr,ev in [('K01',2,'values "immer auf 100 g/100 ml"; manufacturer portion sizes "können unrealistisch sein" (German page)'),
('K11',1,'"absteigender Reihenfolge ihres Gewichtsanteils", "auf der Verpackung"; no back/side'),
('K12',1,'portion sizes by manufacturers can be unrealistic; no explicit link to what the shopper eats'),
('L01',0,'hidden sugar names not covered'),('L07',2,'kcal, fat (saturates), carbohydrates (sugars), protein, salt'),('L09',2,'values always per 100 g/100 ml; manufacturer portions can be unrealistic')]:s(C,q,gr,ev)
# --- Öko-Test
s(O,'K11',1,'"absteigender Reihenfolge ihres Gewichtsanteils"; location "auf der Verpackung" only')
s(O,'L02',0,'only "zuckerarm" (max 5 g/100 g) - not zuckerfrei')
# --- Your Europe EN
s(YE,'K05',1,'nutrition declaration listed among mandatory information; no exemptions or size rule')
s(YE,'K11',1,'ingredients "in descending order of weight", heading with word "ingredients"; location not covered')
# --- Label Guide internal
s(LE,'K12',1,'worked example scales kcal per 100 g to a 75 g bowl; does not explain why serving size matters')
s(LD,'L09',1,'worked example uses kcal per 100 g (German); does not teach comparison')
INSPECTED=[D,N,E,LK,P,C,O,YE,LE,LD]
UNVERIFIED_ALL=[DD,YD]                        # plausible candidates that could not be read
UNVERIFIED_Q={LKA:['L08'],DGE:['L12']}       # plausible only for these criteria
def grade(g,q):
    if g in UNVERIFIED_ALL: return ('U','UNVERIFIED: page could not be fetched (not surfaced by search)')
    if g in UNVERIFIED_Q and q in UNVERIFIED_Q[g]: return ('U','UNVERIFIED: page could not be fetched')
    if g in G and q in G[g]: return G[g][q]
    if g in INSPECTED: return (0,'not covered in page (targeted read)')
    return (0,'off-topic by title/scope (allergen, vegan, shelf-life, gelatine, alcohol calories ...); not opened')
# Documented ambiguities: effect shown separately (lenient reading), not used for headline
LENIENT={('K05',D):2,('K05',N):2,('K05',YE):2,('K11',N):2,('K11',P):2,('K11',C):2,('K11',O):2,('K11',YE):2,('L06',P):2}
AMBIG={'K05':'Criterion says >10 cm2 with exemptions; EU rule is 25 cm2; no page read gives either. Lenient: mandatory-ness alone = 2.',
'K08':'"especially online" not supported by any read source.','K11':'"Back/side" location: only Diabetes UK says back of pack. Lenient: order by weight alone = 2.',
'L06':'VZ page says companies show it voluntarily; no explicit "not compulsory" statement. Lenient = 2.','L08':'Criterion lists 1.2% alcohol exemption etc.; no inspected page names them.',
'L12':'2100/2600 kcal figures not on any inspected page (NHS/DUK refer to RI only).','K07':'30 g limit not on any inspected page (UK-specific).'}
