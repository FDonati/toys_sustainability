# Version 2 overrides: calmer hub-and-spoke diagrams in the spirit of the original thesis graphics.
# Executed inside build.py, so it uses that module's helpers (esc, T, p, items, ul, ...).


def _li(x):
    if isinstance(x, tuple):
        lab, nt = x[0], x[1:]
        notes = ''.join(f'<small>{esc(n)}</small>' for n in nt if n)
        return f'<li>{esc(lab)}{notes}</li>'
    return f'<li>{esc(x)}</li>'


def hub(center, nodes, cap='', cls='', center_html=None, split=None):
    """Radial diagram: centre node with dotted connectors to labelled nodes (drawn by script on wide screens)."""
    n = len(nodes)
    k = split if split is not None else (n + 1) // 2
    left, right = nodes[:k], nodes[k:]
    rows = max(len(left), len(right), 1)
    out = ''
    for side, grp in (('l', left), ('r', right)):
        for i, nd in enumerate(grp):
            icon = ico(nd['ico']) if nd.get('ico') else ''
            body = ''.join(_li(x) for x in nd.get('items', []))
            negs = ''.join(f'<li class="neg">{esc(x)}</li>' for x in nd.get('neg', []))
            out += (f'<div class="hn {side} {nd.get("cls","")}" style="grid-row:{i+1}">'
                    f'<h6>{icon}{esc(nd["t"])}</h6>{f"<ul>{body}{negs}</ul>" if body or negs else ""}</div>')
    c = center_html if center_html else f'<div class="hc"><span>{esc(center)}</span></div>'
    capt = f'<figcaption>{esc(cap)}</figcaption>' if cap else ''
    return f'<figure class="hub {cls}"><div class="hg" style="--rows:{rows}">{c}{out}</div>{capt}</figure>'


def N(t, *its, ico_=None, neg=None, cls=''):
    return dict(t=t, items=list(its), ico=ico_, neg=neg or [], cls=cls)


# ---------------------------------------------------------------- the toy
def ch_toy():
    tree = hub('The toy', [
        N('Is an instrument for', 'Play', 'Socialising', 'Affection', 'Education', 'Development'),
        N('Can be', ('Self-made', T(12, 'By self-made we mean').replace(' | ', ' ')),
          ('Manufactured', 'Industrial: long-lived, seasonal or ephemeral', 'Craft')),
    ], 'What a toy is, and the kinds of toys the thesis distinguishes.')
    selfp = hub('Self-production', [
        N('Reasons', 'Play-related', 'Affective', 'Social', 'Instructive', 'Cost'),
        N('Resources', 'Old toys', 'Salvaged materials', 'Industrial materials'),
        N('Characteristics', 'Low cost', 'Affective value', 'Ephemerality', 'Education in reuse', neg=['Potentially dangerous']),
    ], 'Self-production at a glance.', split=2)
    TYPES = [('Plush toys and dolls', 0, '+0'), ('Musical', 0, '+0'), ('Construction', .58, '+7 months'),
             ('Puzzle', .58, '+7 months'), ('Outdoor', 1, '+1 year'), ('Vehicles', 1, '+1 year (rocking horse), +3 years (tricycle)'),
             ('Action figure', 2, '+2 years'), ('Educational', 2, '+2 years'), ('Arts and crafts', 3, '+3 years'),
             ('Board games', 3, '+3 years'), ('Catapults', 10, '+10 years'), ('Cycles and ride-ons', None, 'age not given'),
             ('Pretend play', None, 'age not given')]
    rows = ''
    for n_, a, lab in TYPES:
        bar = '<div class="bar none"></div>' if a is None else f'<div class="bar" style="--l:{a/12*100:.1f}%"></div>'
        rows += f'<div class="trow"><span class="tn">{n_}</span><div class="track">{bar}</div><span class="ta">{esc(lab)}</span></div>'
    types = f'''<figure class="types"><div class="trow axis"><span></span><div class="ticks"><span>0</span><span>3</span><span>6</span><span>9</span><span>12 years</span></div><span></span></div>{rows}
<figcaption>Thirteen toy types and the age from which each can be used (after the CPSC guide). Bars start at the minimum age.</figcaption></figure>'''
    crit = {
        'packaging': ['Materials used', 'Single-material or multi-material', 'Appropriate size', 'Integration into the game or toy'],
        'life': items(19, 'Ease of collection'),
        'modularity': items(19, 'Ease of disassembly'),
        'energy': ['Secondary raw material', 'Easily reprocessable raw material', 'Alternative or basic energy to power play (kinetic energy...)'],
        'flexibility': ['Adaptable', 'Multiform', 'Transformation (takes various forms but does not return to its original state)', 'Multi-play', 'Decoratable'],
        'origin': items(19, 'Made in |'),
        'education': items(19, 'Reuse |'),
    }
    order = ['packaging', 'life', 'modularity', 'energy', 'education', 'origin', 'flexibility']
    fhub = hub('Eco-sustainability factors', [N(FN[k], *crit[k], ico_=k) for k in order], 'The seven families of eco-design guidelines used to judge every toy.', cls='big', split=4)
    return f'''
<section class="chapter c-sun" id="toy"><div class="wrap"><h2>The toy</h2><p class="lede">What a toy is, how toys are made, and the seven factors used to judge whether one is eco-sustainable.</p></div></section>
<section class="band" id="intro"><div class="wrap cols">
<div><h3>Introduction</h3>{p(8,"This analysis addresses")}</div>
<div>{quote(12,"“..if play")}<p class="src">CPSC, “Which toy for which child: a consumer’s guide for selecting suitable toys”, pub. 285–286, Washington D.C.</p></div>
</div></section>
<section class="band" id="classification"><div class="wrap">
<div class="cols"><div><h3>What is it?</h3>{p(12,"The toy is an instrument")}</div><div><h3>Classification</h3>{p(12,"As a first classification")}</div></div>
{tree}</div></section>
<section class="band alt" id="self"><div class="wrap">
<h3>Self-production</h3>{quote(15,"We define as self-made")}
<div class="cols"><div>
<h4>Reasons</h4>{p(15,"The reasons that can lead")}{ul(items(15,"play-related"))}
<h4>Resources</h4>{p(15,"The resources are essentially")}{ul(items(15,"old toys"))}
</div><div>
<h4>Characteristics</h4>{p(15,"A strong emotional bond")}
<h4>Useful data</h4>{p(15,"Of the five families")}</div></div>
{selfp}</div></section>
<section class="band" id="types"><div class="wrap cols">
<div><h3>Types</h3>{p(17,"The following categorisation")}{p(17,"Thirteen types")}</div>
<div>{types}</div></div></section>
<section class="band alt" id="factors"><div class="wrap">
<h3>Eco-sustainability factors</h3><div class="narrow">{p(19,"This method of analysis")}</div>
{fhub}
{note("* “Il fare ecologico”, Cristina Lanzavecchia, Turin, Mondadori Editori")}
</div></section>'''


# ---------------------------------------------------------------- analysis: product hubs
def product_card(x):
    m = x['m']
    meta = []
    if m['age']: meta.append(('Age', m['age']))
    if m['price']: meta.append(('Price, 2010', m['price']))
    if m['designer']: meta.append(('Designer', title_case(m['designer']) if m['designer'].isupper() else m['designer']))
    for n_ in m['notes']: meta.append(('Status', n_.capitalize()))
    if m['url']: meta.append(('Website, 2010', m['url'].replace('http://', '')))
    metah = ''.join(f'<div><dt>{a}</dt><dd>{esc(b)}</dd></div>' for a, b in meta)
    prof = '<span class="tag">Presented as eco-sustainable</span>' if m['profile'] else ''
    order = ['packaging', 'life', 'modularity', 'energy', 'education', 'origin', 'flexibility']
    nodes = []
    for k in order:
        ps = [e['t'] for e in x['pos'] if e['f'] == k]
        ns = [e['t'] for e in x['neg'] if e['f'] == k]
        if ps or ns:
            nodes.append(N(FN[k], *ps, ico_=k, neg=ns))
    img = f'<img src="img/{x["img"]}" alt="{esc(pname(x))}">' if x['img'] else ''
    center = f'<div class="hc photo">{img}</div>'
    extra = ''.join(f'<img src="img/{e}" alt="">' for e in x['extra'])
    desc = ''.join(f'<p>{esc(d)}</p>' for d in x['desc'])
    return f'''<article class="prod" id="p-{slug(x["name"])}" data-cat="{slug(x["cat"])}">
<div class="phead"><h4>{esc(pname(x))}</h4>{prof}<dl class="meta">{metah}</dl></div>
<div class="pdesc">{desc}{f'<div class="exs">{extra}</div>' if extra else ''}</div>
{hub('', nodes, '', cls='prodhub', center_html=center)}
</article>'''


# ---------------------------------------------------------------- relationship
def quad(title, data):
    return hub('Information', [N(q, *[(c, *ns) for c, ns in chans]) for q, chans in data], title)


def ch_relationship():
    actors = hub('The toy', [
        N('Distributors', 'Retail chains', 'Specialist shops', 'Non-specialist points of sale'),
        N('Parents', 'Five families of various compositions and social backgrounds'),
        N('Children', 'Stages of development, from 0 to 12 years'),
        N('Teachers', 'Private school', 'Public school'),
    ], 'The players in the relationship with the toy, each described by information, acquisition and disposal.')
    d_info = quad('How distributors learn about toys', [
        ('Existence', [('Suppliers', ['Main channel']), ('Mass media', ['Television, trade magazines']),
                       ('Trade fairs', ['Where new products are presented; access mainly limited to large-scale retail, high-volume shops and specialists'])]),
        ('Safety', [('Suppliers', ['Formal reassurance about product safety']), ('Brand', ['A safety guarantee people rely on (sometimes blindly)']),
                    ('Certificates', ['ASTM mark in the US, CE mark in the EU']), ('Appearance of the toy', ['A safety guarantee people rely on (sometimes blindly)'])]),
        ('Environmental', [('Brand', ['Especially in the US market, brands with an eco image are perceived as eco-sustainable regardless of the product\'s actual characteristics']),
                           ('Certificates', [CERTU]), ('Appearance of the toy', [SIM]), ('Trade fairs', ['There is no area dedicated to eco-toys']), ('Suppliers', [])]),
        ('Hazards', [('Official recalls', ['No knowledge of RAPEX and CPSC']),
                     ('Suppliers', ['Responsible, as industry representatives, for withdrawing dangerous products and refunding shopkeepers'])]),
    ])
    d_acq = hub('Acquisition', [
        N('Channels', ('Wholesalers', 'Main'), ('Manufacturers', 'Common only for national distribution and short distances')),
        N('Reasons', ('Demand', 'Influenced by the purchasing reasons of parents and schools'), ('Profit', 'Maintained, or expected')),
        N('Selection factors', ('Quality', 'Play, visible, safety, environmental'), 'Product type', "Child's stage of development"),
    ], 'How distributors acquire toys.', split=2)
    d_disp = hub('Disposal', [
        N('Returns, to the wholesaler', 'Defective', ('Safety recall', 'Voluntary: by the companies', 'External: RAPEX (EU), CPSC (US)', 'Reasons: choking hazard, strangulation hazard, lead')),
        N('Unsold stock', ('Back to the supplier', 'Fairly common, especially among temporary or non-specialist retailers')),
        N('Charity', ('Donated', 'Rare behaviour')),
    ], 'How distributors dispose of toys.', split=1)
    p_info = quad('How parents learn about toys', [
        ('Existence', [('Television', ['Main channel: advertising and programmes']), ('Child', ['First point of reference']),
                       ('Place of purchase', ['Fairly influential; favoured by family strolls']), ('Internet and magazines', ['Channel used by a minority'])]),
        ('Safety', [('Appearance of the toy', ['A safety guarantee people rely on (sometimes blindly)']), ('Brand', ['A safety guarantee people rely on (sometimes blindly)']),
                    ('Certificates', ['The only point of reference for families: the CE mark'])]),
        ('Environmental', [('Appearance of the toy', [SIM]), ('Brand', ['Especially in the US market, brands with an eco image are perceived as eco-sustainable regardless of the product\'s actual characteristics']),
                           ('Certificates', [CERTU]), ('Internet', ['A very young channel, but with strong potential; many websites and blogs deal with sustainable toys, e.g. www.inhabitots.com'])]),
        ('Hazards', [('Word of mouth', ['The most direct channel; it fosters preconceptions and misinformation']), ('Official recalls', [RECALL]),
                     ('Television', TVHAZ), ('Internet', ['Few magazines, but fairly many websites, deal with these issues'])]),
    ])
    p_chan = hub('Channels', [
        N('Non-specialist', ('Newsstands, market stalls', 'Low-cost toys bought very frequently, monthly/weekly')),
        N('Large-scale retail', ("Toys r' US, Wal-Mart, ToysCenter", 'Toys of varying lifespans and brands; occasional purchases and specific events')),
        N('Specialist shops', ('Wide range', 'Specialist staff who help with purchases; place for assessment and family strolls')),
        N('Internet', ('E-bay, Freecycle, Amazon', 'Planned purchase; small toys; used by few; risk of fakes')),
        N('Family hand-me-downs', ('Very common attitude', 'Trust in the source')),
        N('Charity', ('Religious institutions, hospitals, volunteer groups', 'Hard to access; they raise suspicion; keeps dangerous toys in circulation')),
    ], 'Where parents get toys.')
    reasons = freq_rows([
        ('Affection', 'High frequency, monthly/weekly', '', 'g'), ('Parties', 'Medium frequency, 4–6 times a year', '', 'g'),
        ('Reward', 'Occasional', '', 'g'), ('Education', 'Rarely', '', 'g'),
        ('Control', 'Very common', '', 'r'), ('Preconceptions', 'Very common', 'the classic one is sexist; ideological', 'r'),
        ('Compensation', 'Not very common', 'typical of single parents or parents too absorbed in work', 'r')])
    p_acq = f'''{p_chan}
<figure class="freqfig"><h5>Reasons for buying</h5><div class="freq"><div class="fleg"><span class="g">Good reasons</span><span class="r">Bad reasons*</span></div>{reasons}</div>
<p class="sel"><b>Selection factors:</b> the child's <b>request</b> (influenced by the child's wishes); <b>value for money</b> (material, type, lifespan, budget, reputation, size, incentive); <b>quality</b> (play, visible, safety, environmental).</p>
<figcaption>How often each reason for buying came up in the interviews.</figcaption></figure>'''
    p_disp = hub('Disposal', [
        N('Keeping', ('Very common', 'Emotional bond; not understanding other ways of disposal')),
        N('Exchange, gift, resale', 'Family hand-me-downs', 'Internet, second-hand shops',
          ('Charity', 'Hard to access; collection points almost non-existent; volunteer groups and hospitals'),
          ('Trade-in programmes', 'Returned in exchange for benefits; dangerous products withdrawn from the market')),
        N('Waste', ('Mixed waste', 'Especially for multi-material and wooden toys'), ('Separate collection', 'Rarely'),
          ('Abandonment', 'Left next to the waste bins, picked up by someone who needs it')),
    ], 'How parents dispose of toys.', split=1)
    stages = '''<figure class="stages"><div class="sbar"><div class="s1"><b>Sensorimotor</b><span>0–2 years</span></div><div class="s2"><b>Pre-operational</b><span>2–7 years</span></div><div class="s3"><b>Concrete operations</b><span>7–12 years</span></div></div>
<figcaption>Piaget's stages of development, drawn to scale from birth to 12 years.</figcaption></figure>'''
    plays = hub('Play', [
        N('Activity', 'Vehicles, including push and pull toys', 'Cycles and ride-ons', 'Outdoor (linked to physical activity)', 'Catapults and flying toys', cls='pl-activity'),
        N('Manipulation', 'Construction', 'Puzzles and brain teasers', 'Outdoor (sand, wind and natural elements)', cls='pl-manipulation'),
        N('Pretend', 'Dolls and plush toys', 'Action toys', 'Pretend play', 'Catapults', 'Vehicles', cls='pl-pretend'),
        N('Creative', 'Musical', 'Arts and crafts', cls='pl-creative'),
        N('Educational', 'Board games', 'Educational', 'Science', cls='pl-educational'),
    ], 'Types of play and the toy categories that belong to each.', split=3)
    mil = hub('0–2 years', [
        N('0–6 months', ('Development of simple and circular reactions', 'Touches, looks, listens, tastes, squeezes', 'Grasps voluntarily; repeats pleasant and interesting actions (moves, bangs, kicks, puts in mouth)', 'Starts to sit with support; tells strangers from family; crawls; teething begins')),
        N('7–12 months', ('Emergence of logical thought; coordination of circular reactions', 'Distinguishes intentions from results', 'Presses levers, opens and closes, makes things pop up, pushes, rolls, throws, empties and fills, shakes, bites', 'Sits unaided; starts pulling up to stand; walks holding on; points at objects, trying to name them')),
        N('12–24 months', ('Development of curiosity; emergence of creativity; understanding that absent objects exist', 'Interested in the properties of objects and how they react to manipulation; small pseudo-experiments to achieve results; uses symbols', 'Kicks balls; starts grouping; first imitations; shows preferences')),
    ], 'Milestones of the sensorimotor stage.', split=1)
    toys02 = hub('Suitable toys, 0–2 years', [
        N('0–6 months', ('Manipulation', 'Squeezable toys; graspable and hanging toys; balls < 44 mm Ø; simple construction toys'),
          ('Pretend', 'Dolls and plush toys, easy to drag, simple shapes'), ('Creative', 'Simple rattles')),
        N('7–12 months', ('Manipulation', 'Pre-puzzles max 3 pcs; activity boxes and cubes; stacking toys'), ('Activity', 'Push and pull toys without handle'), ('Pretend', 'Floating toys')),
        N('12–24 months', ('Manipulation', 'Puzzles 3-5 pcs; pop-up; activity boxes with play-pen'),
          ('Pretend', 'Push and pull toys with string; cycles and ride-ons without pedals; climbing toys and tunnels')),
    ], 'N.B. Toys suitable for older ages also include those of earlier ages.', split=1)
    rel02 = hub('Child, 0–2 years', [
        N('Information', 'There can be no real information channel', 'Simple, linked to interest in bright colours, sounds and manipulation'),
        N('Self-production', 'Still a distant concept', 'Any object can become a tool for play'),
        N('Acquisition', 'Parents and other close people'),
        N('Disposal', 'No attitudes towards disposal exist yet'),
    ], 'The child (0–2 years) and the toy.')
    char27 = hub('2–7 years', [
        N('Learns to represent', 'Can represent things that are not present', 'Imitation', 'First use of language'),
        N('Egocentrism', "Finds it hard to take others' points of view"),
        N('Animism and belief in magic', 'Believes inanimate objects are alive', 'Easily impressed by conjuring tricks'),
        N('Concentration and intuition', 'Difficulty retaining information (numbers, quantities, materials, etc.)', 'One-directional (only on one feature over the others)', 'They know that they know something without understanding where it comes from'),
    ], 'Characteristics of the pre-operational stage.')
    toys27 = hub('Suitable toys, 2–7 years', [
        N('2–3 years', ('Pretend', 'Pretend play'), ('Activity', 'Climbing toys; vehicles'), ('Learning', 'Abacuses and simple maths toys'),
          ('Creative', 'Musical toys and first real instruments'), ('Manipulation', 'Puzzles 6-12 pcs; large pegs; magnetic toys; construction pieces +5 cm')),
        N('3–5 years', ('Pretend', 'Action figures; soft, realistic-looking dolls; for war games'), ('Learning', 'Cards; science and nature'), ('Creative', 'Crayons and paints; modelling clay and similar')),
        N('6–8 years', ('Pretend', 'Magic'), ('Creative', 'Sewing and weaving; art toys'), ('Activity', 'Complex construction toys')),
    ], '', split=1)
    char712 = hub('7–12 years', [
        N('Advanced logic', 'Orders information and actions to achieve a specific result', 'Can retrace steps already taken'),
        N('Taxonomy', 'Groups in an orderly, rational way, classifying and creating sets'),
        N('Disenchantment', 'No longer believes in magic and associated figures such as Father Christmas'),
        N('Sociability', 'No longer egocentric', 'Forms social groups and splits into boys and girls', 'Comparison', 'Learns to win and lose'),
    ], 'Characteristics of the concrete operational stage.')
    toys712 = hub('Suitable toys, 7–12 years', [
        N('6–8 years', ('Pretend', 'With password; models, including science models'), ('Activity', 'Water guns'), ('Educational', 'Strategy; board games')),
        N('9–12 years', ('Activity', 'Bicycles; battery-powered karts; complex climbing frames'), ('Manipulation', 'Puzzles 2000 pcs and 3D; tangram; mazes'), ('Educational', 'Chess')),
    ], '', split=1)
    rel212 = hub('Child, 2–12 years', [
        N('Information', ('Mass media', 'Creation of imaginary worlds linked to the product; commercial communication'), ('Friends', 'Fashionable toy; linked to belonging to the group'),
          ('Distributors', 'Product image, scents, evocative settings, strategic display'), ('Family', 'Discovered after receiving a gift')),
        N('Self-production', ('Pre-operational stage', 'Starts making their own tools to reach specific goals in play'), ('Concrete operational stage', 'Gradual loss of interest in self-production in favour of technology (less common in girls)')),
        N('Acquisition', 'Gifts', 'Exchange'),
        N('Disposal', 'Exchange', 'Keeping'),
    ], 'The child (2–12 years) and the toy.')
    t_info = quad('How teachers learn about toys', [
        ('Existence', [('Child', ['First point of reference']), ('Shop', ['Not particularly influential; mainly private schools']),
                       ('Magazines', ["Suppliers' annual catalogues"]), ('Television', ['Of little influence, especially for educational toys'])]),
        ('Safety', [('Appearance of the toy', ['A safety guarantee that is relied on with judgement']), ('Brand', ['A safety guarantee that is relied on']),
                    ('Certificates', ['They refer to the CE or ASTM mark'])]),
        ('Environmental', [('Appearance of the toy', [SIM]), ('Brand', ['Little interest in or knowledge of brands linked to environmental sustainability; not a deciding factor in purchasing']),
                           ('Certificates', [CERTU]), ('Internet', ['An overlooked channel, but with strong information potential; many websites and blogs deal with sustainable toys (see www.inhabitots.com)'])]),
        ('Hazards', [('Word of mouth', ['Usually parents. A source that is not always reliable, based on preconceptions']), ('Recalls', [RECALL]),
                     ('Television', TVHAZ), ('Magazines and internet', ['Few magazines, but fairly many websites, deal with these issues'])]),
    ])
    t_acq = hub('Acquisition', [
        N('Channels', ('Donation', 'Fundamental and main channel'), ('Non-specialist distributors', 'Occasionally for rewards and parties; mainly private schools'),
          ('Specialist shops and large-scale retail', 'Rarely used'), ('Suppliers', 'Rarely used; important for schools that base their teaching on toys')),
        N('Reasons', ('Education', 'Main'), ('Reward', 'Occasional; mainly in private schools'), ('Parties', 'Rarely; mainly in private schools')),
        N('Selection factors', ('Value for money', 'Material, type, lifespan, budget'), ('Quality', 'Play, visible, safety, environmental')),
    ], 'How schools acquire toys.', split=1)
    t_disp = hub('Disposal', [
        N('Passing on', 'Passed on within the school from class to class'),
        N('Waste', ('Mixed waste', 'Especially for multi-material and wooden toys'), ('Separate collection', 'Only for paper and, where possible, easily separable plastic; lack of adequate separate-collection tools')),
    ], 'How schools dispose of toys.', split=1)
    return f'''
<section class="chapter c-coral" id="relationship"><div class="wrap"><h2>The relationship between toys and players</h2><p class="lede">How distributors, parents, children and teachers find out about toys, acquire them and get rid of them.</p></div></section>
<section class="band" id="actors"><div class="wrap">
<div class="cols"><div>{quote(51,"<< There")}<p class="src">Matt Taylor, creator of He-Man© and lecturer in Toy Design at the Otis College of Art and Design, Los Angeles. Interview of 18-12-2007 with Frances Anderton for KCRW Design and Architecture, “The serious business of designing toys”.</p></div>
<div><h3>Actors overview</h3>{p(51,"The following analysis")}{p(51,"These are then described")}<p><b>Information · Acquisition · Disposal</b></p></div></div>
{actors}</div></section>

<section class="band alt" id="distributors"><div class="wrap"><h3 class="who">Distributors</h3>
<div id="dist-info"><h4>Information</h4><div class="cols"><div><h5>Information channels</h5>{p(55,"The interviews revealed")}</div><div><h5>Trade fairs</h5>{p(55,"Annual trade fairs")}</div></div>{d_info}{note("*1 www.toyassociation.org","*2 www.nurembergtoyfair.com","*3 www.china-toy-expo.com")}</div>
<div id="dist-acq"><h4>Acquisition</h4><div class="cols"><div><h5>Channels</h5>{p(57,"Toys are acquired through")}</div><div><h5>Reasons</h5>{p(57,"The reasons for buying")}</div></div>{d_acq}</div>
<div id="dist-disposal"><h4>Disposal</h4>{quote(59,'"An estimated')}
<div class="cols"><div><h5>Returns</h5>{p(59,"Returns are the most")}<h5>Unsold stock</h5>{p(59,"This happens when")}</div><div><h5>Recalls</h5>{p(59,"What has just been said")}</div></div>
{d_disp}
{note(T(59,"*1"),T(59,"*2"),T(59,"*3"),T(59,"*4"))}</div>
</div></section>

<section class="band" id="parents"><div class="wrap"><h3 class="who">Parents</h3>
<h4>Information</h4><div class="cols"><div>{quote(63,'"Our mission')}{p(63,"Users discover that")}<h5>Internet and online magazines</h5>{p(63,"From safety to")}<h5>Brand</h5>{p(63,"Information coming from")}</div>
<div><h5>Appearance of the toy</h5>{p(63,"This is a key factor")}<h5>Shopping strolls</h5>{p(63,"A fairly common phenomenon")}<h5>Hazards</h5>{p(63,"Parents learn about")}</div></div>
{p_info}
<h4>Acquisition</h4><div class="cols"><div>{quote(65,'"When he saw')}<h5>Reasons and selection factors</h5>{p(65,"The reasons for buying can")}</div><div><h5>The channels</h5>{p(65,"Parents say they buy")}</div></div>
{p_acq}{note(T(65,"* \"Che gioco"))}
<h4>Disposal</h4><div class="cols"><div>{quote(67,'"Our greatest')}{p(67,"Disposal happens through")}<h5>Conservation</h5>{p(67,"Common behaviour")}<h5>Waste</h5>{p(67,"Toys end up as waste")}</div><div><h5>Exchange, gift, resale</h5>{p(67,"It should be stressed")}</div></div>
{p_disp}{note(T(67,"*1"),T(67,"*2"),T(67,"*3"),T(67,"*4"))}
</div></section>

<section class="band alt" id="children"><div class="wrap"><h3 class="who">Children</h3>
<div class="cols"><div><h4>Stages of development</h4>{quote(71,'"The principal goal')}<h5>Description of the aims</h5>{p(71,"For the analysis of developmental")}</div><div>{stages}</div></div>
<h4>Play types</h4><div class="cols"><div>{quote(73,"When I was a little girl")}</div><div>{p(73,"The types of play described")}</div></div>
{plays}
<h4>0–2 years: the sensorimotor stage</h4><div class="narrow">{p(75,"In this stage the child develops")}</div>
<div class="cols3"><div><h5>0–6 months</h5>{p(75,"Simple reflexes develop")}</div><div><h5>7–12 months</h5>{p(75,"Logical thought emerges")}</div><div><h5>12–24 months</h5>{p(75,"In the six months after")}</div></div>
{mil}
<h4>0–2 years: suitable toys by type of play</h4><div class="cols"><div>{p(77,"It is easy to see")}{p(77,"A qualitative assessment")}</div><div>{p(77,"As for the eco-sustainability")}</div></div>{toys02}
<h4>0–2 years: relationship with the toy</h4><div class="cols"><div>{p(79,"Information about the existence")}{p(79,"The same applies to self-production")}</div><div>{p(79,"Toys are acquired through parents")}{p(79,"As for disposal")}</div></div>{rel02}
<h4>2–7 years: the pre-operational stage and suitable toys</h4><div class="cols"><div><h5>Characteristics</h5>{p(81,"Between two and seven")}<h5>Symbolic functions</h5>{p(81,"The child learns to represent")}<h5>Intuitive thought</h5>{p(81,"The child shows well-developed")}</div><div><h5>Suitable toys</h5>{p(81,"Looking at the toys suited")}{note("* Piaget's three mountains experiment")}</div></div>
{char27}{toys27}
<h4>7–12 years: the concrete operational stage and suitable toys</h4><div class="cols"><div><h5>Characteristics</h5>{p(83,"The child has now fully")}{p(83,"Disenchantment also sets in")}</div><div>{p(83,"Egocentrism fades")}{p(83,"This is the key phase")}</div></div>
{char712}{toys712}
<h4>2–12 years: relationship with the toy</h4>{quote(85,'"Playing means')}<div class="cols"><div><h5>Information</h5>{p(85,"As we have said, at this stage")}</div><div><h5>Acquisition and disposal</h5>{p(85,"In both stages these factors")}<h5>Self-production</h5>{p(85,"Self-production appears")}</div></div>
{rel212}{note(T(85,"*1"),T(85,"*2"))}
</div></section>

<section class="band" id="teachers"><div class="wrap"><h3 class="who">Teachers and school</h3>
<h4>Information</h4><div class="cols"><div><h5>Existence</h5>{p(89,"Information about a toy's existence")}<h5>Safety</h5>{p(89,"The dynamics here")}</div><div><h5>Environmental</h5>{p(89,"What seems to be missing")}<h5>Hazards</h5>{p(89,"Information on this aspect")}</div></div>{t_info}
<h4>Acquisition</h4>{quote(91,'"<<Good morning')}<div class="cols"><div><h5>How and why</h5>{p(91,"The main way schools acquire")}{p(91,"Donations mainly concern")}</div><div>{p(91,"The other channels")}{p(91,"In any case, when toys")}{note("* For further reading see the Montessori teaching method")}</div></div>
{t_acq}
<h4>Disposal</h4><div class="narrow"><h5>How it happens</h5>{p(93,"The ways schools dispose")}</div>{t_disp}
</div></section>'''


# ---------------------------------------------------------------- quality
def ch_quality():
    q4 = hub('Quality', [
        N('Play', ('Emotion', 'Fun, affection, anger, competition, etc.; determined through use'), ('Socialising power', 'Determined through use; at present often by the idea one has of the product'), ('Pedagogy', 'Through the idea one has of the product')),
        N('Visible', ('Brand', 'Creates preconceptions that can hinder informed purchasing'), ('Appearance', 'Fundamental for understanding whether there may be a risk of injury'), ('Material', 'Mainly related to how durable the toy is'), ('Lifespan', 'Determined by the first impression, then confirmed or not through use')),
        N('Toy safety', 'Primary or mandatory certificates', 'Secondary or voluntary certificates'),
        N('Environmental', 'Brand', 'Eco-label', 'Eco-rating'),
    ], 'Four kinds of quality. Play and visible quality are perceived; safety and environmental quality can be measured.')
    cert = hub('Safety certificates', [
        N('Primary or mandatory', ('ASTM F963-08', 'North America'), ('ISO 8124', 'Europe (EN 71 in Italy); issued by I.I.S.G.', 'Display of the logo is mandatory; the standard specifies its size but no standard position')),
        N('Can be confused and counterfeited', ('China Export mark', 'and real examples of counterfeit CE marks')),
        N('Secondary or voluntary', ('Safe Toys mark', 'I.I.S.G. also grants it as further proof of safety'), ('National marks', 'Set up by secondary national bodies to certify compliance; unknown to most and easily ignored, they can cause confusion')),
    ], 'Safety certificates for toys, as of 2010.', split=2)
    marks = '<div class="marks"><figure><img src="img/p100_787.webp" alt="A CE mark and counterfeit examples"><figcaption>CE mark and counterfeit examples</figcaption></figure><figure><img src="img/p100_790.webp" alt="Giocattoli Sicuri mark"><figcaption>Giocattoli Sicuri (Safe Toys) mark</figcaption></figure></div>'
    env = hub('Environmental quality', [
        N('Brand', ('Most used strategy', 'Rarely backed by real certification: the problem of environmental simulacra')),
        N('Eco-label', ('Mainly about materials', 'Specific values on eco-sustainable production from one point of view'), ('Known only within the sector', 'and among users sensitive to environmental issues'), ('Costly', 'The cost of certification is proportional to production volume')),
        N('Eco-rating (Walmart)', ('Questionnaire of 15 questions, aimed at companies', 'Energy and Climate; Material Efficiency; Natural Resources; People and Community'),
          ('Aims', 'An eco-database on companies; updating sales and production systems; informing users about companies\' environmental impact')),
    ], 'Three ways companies communicate environmental quality.', split=1)
    labels = '''<figure class="labels">
<div class="lcol force"><h5>In force</h5><div class="lab1"><img class="lg" src="img/p104_815.webp" alt="Nordic Swan Ecolabel"><b>Nordic Swan</b><small>Scandinavian countries and Iceland. CE certification required; annual fee proportional to sales.</small>
<small>Requires: flow chart description; suppliers specified; recycling programme declared; certified wood (FSC or equivalent), but not for plastics and metals; heavy metals below set values or absent; no phthalates, BPA or other mutagens; no fragrances.</small></div></div>
<div class="lcol dev"><h5>In development</h5><div class="lab1"><b>Canada · Ecologo</b></div><div class="lab1"><img class="lg" src="img/p104_811.webp" alt="Australian Environmental Choice label"><b>Australian Environmental Choice</b></div></div>
<div class="lcol none"><h5>No information received</h5><div class="lab1"><img class="lg" src="img/p104_817.webp" alt="Taiwan Green Mark"><b>Taiwan · Green Mark</b></div><div class="lab1"><img class="lg" src="img/p104_816.webp" alt="Czech eco-label"><b>Czech Republic · Eco-label</b></div><div class="lab1"><img class="lg" src="img/p104_822.webp" alt="Hong Kong Green Label"><b>Hong Kong · Green Label</b></div></div>
<div class="lcol sec"><h5>Worth mentioning</h5><small>Applicable to toys but belonging to other product categories</small><div class="lab1"><img class="lg" src="img/p104_819.webp" alt="GOTS label"><b>Global Organic Textile Standard</b><small>Organic-fibre fabrics such as cotton produced without GMOs or pesticides, respecting workers, the soil and much more.</small></div><div class="lab1"><b>Forest Stewardship Council</b><small>Paper and wood from reprocessing and from certified forests with controlled felling.</small></div></div>
<figcaption>Eco-labels for toys in 2010, by status. The number of eco-labels is extremely high: hard to remember, hard to understand, and ignored by consumers because they know little about them.</figcaption></figure>'''
    return f'''
<section class="chapter c-sky" id="quality"><div class="wrap"><h2>Quality</h2><p class="lede">Play, visible, safety and environmental quality, and how certificates and labels try to communicate them.</p></div></section>
<section class="band" id="quality-types"><div class="wrap">
<div class="cols"><div>{quote(97,'"We spent hours')}<p class="src">Pasquale, father of a 10-year-old girl. Interview of 08-04-2010.</p><h4>The analysis</h4>{p(97,"<i>Play </i>and")}</div><div><h4>Play</h4>{p(97,"The simplest and most effective")}<h4>Visible</h4>{p(97,"It can be divided")}</div></div>{q4}</div></section>
<section class="band alt" id="safety"><div class="wrap"><h3>Safety of the toy</h3>
<div class="cols"><div>{quote(99,'"At present I can say')}<p class="src">Natale Consanni, Director General of the Istituto Italiano Sicurezza dei Giocattoli, interview for Toy Store, Jan/Feb 2009, pp. 20–22.</p><h4>Certificates</h4>{p(99,"There are two main")}</div><div>{p(99,"In Italy, certification")}{p(99,"This gives rise")}</div></div>{cert}{marks}</div></section>
<section class="band" id="environmental"><div class="wrap"><h3>Environmental quality</h3>
<div class="cols"><div>{quote(101,'"Walmart Stores')}{p(101,"Companies work in three")}<h4>Brand (not certified)</h4>{p(101,"Linked mainly to")}</div><div><h4>Eco-label (certified)</h4>{p(101,"Companies that choose")}<h4>Eco-rating (certified)</h4>{p(101,"Eco-rating is an initiative")}</div></div>{env}
{note("*1 walmartstores.com/pressroom/news/9280.aspx", "*2 “Walmart embroiled in child labour scandal”, Irish Independent, 2-11-2009, by Stephen Foley", "*3 “At Wal-Mart, Labeling to Reflect Green Intent”, New York Times, 15-07-2009, by Stephanie Rosenbloom")}</div></section>
<section class="band alt" id="ecolabels"><div class="wrap"><h3>Eco-labels</h3>
<div class="cols"><div>{quote(103,'"Some ecolabels')}{p(103,"Eco-labels are a fundamental")}</div><div><h4>Primary or toy-specific</h4>{p(103,"Organisations have responded")}</div></div>{labels}
{note(T(103,"*1"),"*2 www.ecolabelling.org",T(103,"*3"),T(103,"*4"))}</div></section>'''


# ---------------------------------------------------------------- meta-design
def ch_meta():
    sel = hub('The buildable vehicle', [
        N('Children, 6–8 years', 'Concentration', 'Intuition', 'Advanced logic'),
        N('Play', 'Activity', 'Manipulation'),
        N('Toy', 'Vehicles', 'Construction'),
    ], 'From the target group to the product type.', split=2)
    nhub = hub('Needs system', [N(n_, need, cls='imp' if kind == 'implicit' else '') for n_, kind, need, req, perf in NEEDS],
               'Nine explicit needs and two implicit ones (reprocessability and safety).', cls='big', split=6)
    rows = ''.join(f'<tr><td><b>{n_}</b>{"<br><small>implicit</small>" if kind=="implicit" else ""}</td><td>{esc(req)}</td><td>{ul(perf)}</td></tr>' for n_, kind, need, req, perf in NEEDS)
    table = f'<div class="tblwrap"><table class="stack rq"><thead><tr><th>Requirement</th><th>Description</th><th>Performance</th></tr></thead><tbody>{rows}</tbody></table></div>'
    cycle = cyc([
        ('Acquisition', '<p>Quality label. The packaging allows a preliminary trial of the product to assess its quality.</p>'),
        ('Interaction with the child', '<p>Wind-up vehicle; the packaging becomes a launch ramp. When launched it comes apart and must be rebuilt to play again: it teaches repair.</p>'),
        ("Parent's role", '<p>Mechanical part fully disassemblable and reprocessable; the rest can be donated to a school as a construction system.</p>'),
        ('Reprocessing', '<p>The construction system is single-material and suited to the disposal systems in the area.</p>')])
    assess = [('packaging', ['FSC certified', 'Single-material', 'Becomes part of play', 'Recyclable']), ('life', ['Reprocessability', 'Gift']),
              ('modularity', ['Ease of disassembly', 'Modularity']), ('energy', ['Alternative energy', 'Materials compliant with SWAN certification']),
              ('education', ['Teaches repair and recovery']), ('origin', ['Local sourcing of resources, production and distribution']),
              ('flexibility', ['Multiform', 'Multi-play'])]
    ahub = hub('Multi-play buildable vehicle', [N(FN[k], *v, ico_=k) for k, v in assess], 'The concept against the seven factors: every factor is met.', cls='big', split=4)
    return f'''
<section class="chapter c-sun" id="meta"><div class="wrap"><h2>Meta-design assessment</h2><p class="lede">A toy for children aged 6 to 8: the multi-play buildable vehicle.</p></div></section>
<section class="band" id="identification"><div class="wrap">
<h3>Identification: context and product</h3><div class="cols"><div><h4>Process</h4>{p(107,"Our target group")}</div><div><h4>The buildable vehicle</h4>{p(107,"It combines activity")}</div></div>{sel}</div></section>
<section class="band alt" id="needs"><div class="wrap"><h3>Needs system: definition of requirements and performance</h3>
<div class="cols"><div><h4>Explicit and implicit needs</h4>{p(109,"The needs are defined")}</div><div><h4>Requirements and performance</h4>{p(109,"At this point we define")}</div></div>
{nhub}{table}</div></section>
<section class="band" id="concept"><div class="wrap"><h3>Concept: multi-play buildable vehicle</h3>
<div class="cols"><div><h4>Interaction with the child</h4>{p(115,"With the product's performance")}<h4>Acquisition</h4>{p(115,"When buying, parents")}</div><div><div class="mini-art">{HERO_SVG.replace('class="hero-art"','class="concept-art"')}</div><h4>The parent's role</h4>{p(115,"If the mechanical part")}</div></div>
{cycle}</div></section>
<section class="band alt" id="assessment"><div class="wrap"><h3>Assessment</h3><div class="narrow">{p(117,"Assessing the toy against")}</div>{ahub}
{note("* The term certifiable is used because environmental certification takes place after the product has been produced")}</div></section>'''


# ---------------------------------------------------------------- children as its own chapter
_rel_full = ch_relationship


def _split_rel():
    s = _rel_full()
    a = s.index('<section class="band alt" id="children">')
    b = s.index('<section class="band" id="teachers">')
    return s[:a] + s[b:].replace('<section class="band" id="teachers">', '<section class="band alt" id="teachers">', 1), s[a:b]


def ch_relationship():
    return _split_rel()[0]


def ch_children():
    c = _split_rel()[1]
    c = c.replace('<section class="band alt" id="children"><div class="wrap"><h3 class="who">Children</h3>', '<section class="band" id="stages"><div class="wrap">')
    ids = [('<h4>Stages of development</h4>', 'Stages of development', 'stages-h'),
           ('<h4>Play types</h4>', 'Play types', 'play-types'),
           ('<h4>0–2 years: the sensorimotor stage</h4>', '0–2 years: the sensorimotor stage', 'age-0-2'),
           ('<h4>2–7 years: the pre-operational stage and suitable toys</h4>', '2–7 years: the pre-operational stage and suitable toys', 'age-2-7'),
           ('<h4>7–12 years: the concrete operational stage and suitable toys</h4>', '7–12 years: the concrete operational stage and suitable toys', 'age-7-12'),
           ('<h4>2–12 years: relationship with the toy</h4>', '2–12 years: relationship with the toy', 'child-relationship')]
    for old, txt, i in ids:
        assert old in c, old
        c = c.replace(old, f'<h3 id="{i}" class="sech">{txt}</h3>', 1)
    head = '<section class="chapter c-leaf" id="children"><div class="wrap"><h2>Children and stages of development</h2><p class="lede">How children develop from birth to 12 years, which kinds of play suit each stage, and how children relate to toys.</p></div></section>\n'
    return head + c
