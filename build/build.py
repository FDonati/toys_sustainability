"""Build the redesigned thesis web page (index.html) from the English translation data."""
import json, html, re

PG = {int(k): v for k, v in json.load(open('build/pages.json')).items()}
PR = json.load(open('build/products.json'))


def esc(s):
    s = html.escape(s, quote=False)
    return s.replace('&lt;i&gt;', '<i>').replace('&lt;/i&gt;', '</i>')


def T(page, start, role=None):
    """Full text of the element on `page` that starts with `start`."""
    for e in PG[page]:
        if e['t'].startswith(start) and (role is None or e['r'] == role):
            return e['t']
    raise KeyError((page, start))


def p(page, start):
    return f'<p>{esc(T(page, start))}</p>'


def items(page, start):
    return [s.strip() for s in T(page, start).split(' | ')]


def ul(xs, cls=''):
    return f'<ul class="{cls}">' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'


def chips(xs, cls='chip'):
    return '<div class="chips">' + ''.join(f'<span class="{cls}">{esc(x)}</span>' for x in xs) + '</div>'


def quote(page, start, who=None):
    t = T(page, start)
    return f'<blockquote>{esc(t)}</blockquote>'


def note(*xs):
    return '<div class="notes">' + ''.join(f'<p>{esc(x)}</p>' for x in xs) + '</div>'


FACT = [
    ('packaging', 'Packaging'), ('life', 'Life'), ('modularity', 'Modularity and components'),
    ('energy', 'Energy and materials'), ('flexibility', 'Flexibility'),
    ('origin', 'Origin and distribution'), ('education', 'Eco-education'),
]
FN = dict(FACT)


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


# ---------------------------------------------------------------- update notes
UPD = [
    dict(t='EU toy safety law has been rewritten', where='Certificates, Safety of the toy', href='#safety',
         was='Toy safety in the EU rests on the 2009 Toy Safety Directive, with the CE mark and EN 71 as the reference.',
         now='Regulation (EU) 2025/2509 of 26 November 2025 replaces the Directive. It applies from 1 August 2030, replaces the declaration of conformity with a Digital Product Passport reached through a data carrier such as a QR code, and bans substances such as PFAS, bisphenols and endocrine disruptors in toys.',
         src=[('EUR-Lex: Regulation (EU) 2025/2509', 'https://eur-lex.europa.eu/eli/reg/2025/2509/oj/eng'),
              ('Bureau Veritas: TSR applies from 1 August 2030', 'https://www.cps.bureauveritas.com/newsroom/eu-toy-safety-regulation-20252509-published'),
              ('Intertek: PFAS, bisphenols and the DPP', 'https://www.intertek.com/toys-childrens-products/eu-toys-safety-regulation/')]),
    dict(t='RAPEX is now called Safety Gate', where='Distributors: disposal; Parents: information', href='#dist-disposal',
         was='The European recall body is RAPEX, unknown to most parents.',
         now='RAPEX was renamed Safety Gate. Since 13 December 2024 the General Product Safety Regulation (EU) 2023/988 governs it, and online marketplaces must register on the Safety Gate portal and check listings against it.',
         src=[('BAuA: Safety Gate (formerly RAPEX)', 'https://www.baua.de/EN/Topics/Monitoring-evaluation/Market-surveillance-and-product-safety/Market-surveillance/Safety-Gate'),
              ('EUR-Lex: GPSR summary', 'https://eur-lex.europa.eu/summary/ms/4670517')]),
    dict(t='Recall figures are from 2009', where='Distributors: recalls', href='#dist-disposal',
         was='Toys are 32% of all RAPEX notifications in Europe; in the US, 19 toy-related deaths in 2008.',
         now='Safety Gate recorded a record 4,137 alerts in 2024; toys were 15%, second after cosmetics (36%). In the US, CPSC counted 10 toy-related deaths and about 154,700 emergency-room injuries among children 12 and under in 2023.',
         src=[('European Commission: Safety Gate 2024 report', 'https://ec.europa.eu/newsroom/fisma/items/879317'),
              ('CPSC: toy-related deaths and injuries 2023', 'https://www.cpsc.gov/Newsroom/News-Releases/2025/Happy-Holidays-Start-with-Safety-CPSC-Urges-Families-to-Cook-Decorate-and-Select-Toys-with-Care-This-Season')]),
    dict(t='The US toy standard is ASTM F963-23', where='Certificates', href='#safety',
         was='The North American reference standard is ASTM F963-08.',
         now='ASTM F963 has been revised several times since; ASTM F963-23 became the mandatory US toy standard on 20 April 2024.',
         src=[('CPSC: Toy safety FAQ', 'https://cpsc.gov/FAQ/Toy-Safety'),
              ('Federal Register, 18 January 2024', 'https://www.govinfo.gov/content/pkg/FR-2024-01-18/html/2024-00741.htm')]),
    dict(t='Walmart never put eco-ratings on shelves', where='Environmental quality: eco-rating', href='#environmental',
         was='Walmart plans an eco-database by 2014 and an eco-rating on shelf labels next to the price.',
         now='The shelf-label rating did not materialise. The work became the Sustainability Index of The Sustainability Consortium, used mainly to assess suppliers; Walmart later surfaced results to shoppers online as a "Sustainability Leaders" shop.',
         src=[('ILSR: no rating system materialised', 'https://ilsr.org/?p=15183'),
              ('Walmart: Sustainability Index and TSC', 'https://cdn.corporate.walmart.com/0d/4a/c1be422643fa8729571f2eee752e/13.WMT_GRR_Sustainability-Supporting.pdf'),
              ('SupplyChain247: Sustainability Leaders shop', 'https://www.supplychain247.com/article/walmart_expands_online_sustainable_shopping/the_sustainability_consortium')]),
    dict(t='Toy eco-labels have moved on', where='Eco-labels', href='#ecolabels',
         was='Nordic Swan is the only toy eco-label in force; Ecologo for toys is still in development.',
         now='Nordic Swan toys criteria are in generation 3 (adopted June 2021; version 3.12 valid to 30 September 2028) and add requirements on packaging and, for some toys, spare parts or repair. UL launched an Ecologo standard for toys in 2012 and revised it in 2013 with input from the Toy Industry Association; check whether it is still offered.',
         src=[('Svanen: Toys 095 criteria', 'https://www.svanen.se/en/get-an-ecolabel/criteria-application/toys-095/'),
              ('UL Environment: Ecologo toy standard, 2013', 'https://prnewswire.com/news-releases/ul-environment-releases-second-edition-of-its-ecologo-standard-for-sustainability-for-toys-190379041.html')]),
    dict(t='"Eco-friendly" without proof is being banned', where='Product analysis; Environmental quality: brand', href='#analysis',
         was='Many toys are "sold as eco-friendly but not certified" (environmental simulacra).',
         now='The EU Empowering Consumers Directive (EU) 2024/825 applies from 27 September 2026. It bans generic claims such as "eco-friendly" without recognised excellent environmental performance, and sustainability labels not based on a certification scheme or set up by public authorities.',
         src=[('Cooley: applies from 27 September 2026', 'https://products.cooley.com/2026/03/16/empowering-consumers-for-the-green-transition-directive-check-your-sustainability-claims-and-warranty-information-for-compliance-with-new-eu-regime/'),
              ('EU Retail Platform: Directive 2024/825', 'https://transition-pathways.europa.eu/legislation/directive-eu-2024825-empowering-consumer-green-transition')]),
    dict(t='Packaging rules now limit empty space', where='Tubò Pitagorico; packaging factor', href='#analysis',
         was='Excessive packaging is criticised as a design choice.',
         now='The Packaging and Packaging Waste Regulation (EU) 2025/40 applies from 12 August 2026. Sales packaging must minimise empty space, grouped, transport and e-commerce packaging may not exceed 50% empty space from 2030, and harmonised recycling labels follow later.',
         src=[('European Commission: PPWR', 'https://environment.ec.europa.eu/waste/packaging/index_en.htm'),
              ('EUR-Lex summary of Regulation 2025/40', 'https://eur-lex.europa.eu/summary/EN/4806724')]),
    dict(t='Toy fairs now have eco areas', where='Distributors: trade fairs', href='#dist-info',
         was='No trade fair reserves space for eco-sustainable toys.',
         now='Spielwarenmesse in Nuremberg has run a "Toys go Green" special area since 2022, with entry criteria developed with sustainability experts.',
         src=[('PR Newswire: Toys go Green 2022', 'https://prnewswire.com:443/news-releases/the-megatrend-for-the-2022-spielwarenmesse-toys-go-green-301398976.html'),
              ('Spielwarenmesse: Toys go Green exhibitors', 'https://spielwarenmesse.de/en/tgg-exhibitor/')]),
    dict(t='The "China Export" mark is disputed', where='Certificates', href='#safety',
         was='A "China Export" mark, almost identical to CE, misleads consumers.',
         now='In 2008 the European Commission said it was aware of the misconception but not of any "China Export" mark; marks that look like CE but break its proportions are treated as non-compliant CE marking. The confusion is still raised in the European Parliament.',
         src=[('European Parliament question P-5938/2007', 'https://www.europarl.europa.eu/doceo/document/P-6-2007-5938_EN.html?redirect'),
              ('European Parliament question E-001996/2024', 'https://www.europarl.europa.eu/doceo/document/E-10-2024-001996_EN.html')]),
    dict(t='Counterfeit figures are from 2009', where='Distributors: disposal', href='#dist-disposal',
         was='An estimated 12% of toys on the market are counterfeit.',
         now='EUIPO estimates counterfeiting costs the toy sector about €1 billion a year, 8.7% of toy sales. Toys were about 18% of the 112 million counterfeit items detained in the EU in 2024.',
         src=[('Europol: Cheating the toy world (2025)', 'https://www.europol.europa.eu/cms/sites/default/files/documents/Cheating-the-toy-world_OP-LUDUS.pdf'),
              ('DPMA, 11 December 2025', 'https://dpma.de/english/services/public_relations/press_releases/11december2025/index.html')]),
    dict(t='Some companies and examples have changed', where='Parents: disposal; Product analysis', href='#parents',
         was='Toys "R" Us is the world\'s largest toy chain; Sprig Toys makes Sprigwood vehicles; ImagiPLAY makes the Eco-yoyo.',
         now='Toys "R" Us went bankrupt in 2017–18 and closed all its US stores. Sprig was sold to Wham-O in 2010 and bought back by its founders, whose company BeginAgain also acquired ImagiPLAY. Green Toys still makes toys in the USA from recycled milk jugs; Makedo is still a family business in Melbourne.',
         src=[('Toys "R" Us (Wikipedia)', 'https://en.wikipedia.org/wiki/Toys_%22R%22_Us'),
              ('PR Newswire: BeginAgain acquires Sprig', 'https://www.prnewswire.com/news-releases/beginagain-gears-up-with-sprig-acquisition-and-john-deere-license-300219067.html'),
              ('Toybook: BeginAgain acquires ImagiPlay', 'https://toybook.com/?p=7669'),
              ('Green Toys: our story', 'https://GreenToys.com/pages/our-story'),
              ('Makedo: about', 'https://makedo-b2b.gorgias.help/en-US/about-makedo-911937')]),
]


def updates():
    cards = []
    for u in UPD:
        src = ''.join(f'<li><a href="{s[1]}">{esc(s[0])}</a></li>' for s in u['src'])
        cards.append(f'''<article class="upd">
<h3>{esc(u["t"])}</h3>
<div class="ba"><div><b>Thesis, 2010</b><p>{esc(u["was"])}</p></div><div><b>Now</b><p>{esc(u["now"])}</p></div></div>
<p class="where">In the thesis: <a href="{u["href"]}">{esc(u["where"])}</a></p>
<details><summary>Sources</summary><ul>{src}</ul></details>
</article>''')
    return '\n'.join(cards)


# ---------------------------------------------------------------- hero illustration
HERO_SVG = '''<svg class="hero-art" viewBox="0 0 640 520" role="img" aria-label="Drawing of the thesis concept: a wind-up toy car leaps off a ramp made from its own cardboard box and comes apart into building blocks">
<defs>
<linearGradient id="g-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sun2)"/><stop offset="1" stop-color="var(--sun)"/></linearGradient>
<linearGradient id="g-card" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8B57A"/><stop offset="1" stop-color="#C98B4E"/></linearGradient>
</defs>
<circle cx="520" cy="96" r="62" fill="var(--sun2)" opacity=".9"/>
<circle cx="520" cy="96" r="40" fill="#FFF3C4" opacity=".7"/>
<path d="M0 440 Q160 410 320 430 T640 420 V520 H0Z" fill="var(--ground)"/>
<ellipse cx="190" cy="452" rx="170" ry="16" fill="#000" opacity=".12"/>
<!-- ramp: the box unfolded -->
<path d="M40 440 L330 440 L330 330 Z" fill="url(#g-card)"/>
<path d="M330 330 L330 440 L352 440 L352 342 Z" fill="#B87A40"/>
<path d="M40 440 L330 330" stroke="#FFF1DC" stroke-width="3" stroke-linecap="round"/>
<path d="M120 440 L120 410 M200 440 L200 380 M270 440 L270 354" stroke="#B87A40" stroke-width="2" stroke-dasharray="5 6"/>
<g transform="translate(150 405) rotate(-20)"><rect x="-26" y="-12" width="52" height="24" rx="3" fill="#fff" opacity=".85"/><path d="M-18 0 h36 M-18 6 h24" stroke="#B87A40" stroke-width="2"/></g>
<!-- flying car body -->
<g transform="translate(410 250) rotate(-14)">
<ellipse cx="6" cy="78" rx="70" ry="9" fill="#000" opacity=".10"/>
<rect x="-70" y="-6" width="140" height="44" rx="14" fill="var(--coral)"/>
<rect x="-70" y="22" width="140" height="16" rx="8" fill="#000" opacity=".12"/>
<path d="M-38 -6 Q-30 -40 6 -40 Q38 -40 46 -6 Z" fill="var(--teal)"/>
<path d="M-24 -8 Q-18 -30 4 -30 V-8 Z M12 -8 V-30 Q30 -30 34 -8 Z" fill="#DFF5F1"/>
<path d="M-62 2 h120" stroke="#fff" stroke-opacity=".5" stroke-width="3" stroke-linecap="round"/>
<g transform="translate(-40 40)"><circle r="18" fill="#2B1D33"/><circle r="7" fill="var(--sun2)"/></g>
<g transform="translate(46 40)"><circle r="18" fill="#2B1D33"/><circle r="7" fill="var(--sun2)"/></g>
<!-- wind-up key -->
<g transform="translate(-86 10)"><rect x="-4" y="-4" width="16" height="8" fill="#8A7A8F"/><path d="M-4 0 C-26 -26 -34 4 -12 0 C-34 -4 -26 26 -4 0Z" fill="#8A7A8F"/></g>
</g>
<!-- motion lines -->
<path d="M300 300 q30 -10 56 -20 M290 324 q30 -8 60 -16 M306 348 q26 -6 48 -12" stroke="var(--ink)" stroke-opacity=".35" stroke-width="3" stroke-linecap="round" fill="none"/>
<!-- blocks coming apart -->
<g transform="translate(552 300) rotate(18)"><rect x="-22" y="-22" width="44" height="44" rx="6" fill="var(--teal)"/><rect x="-22" y="10" width="44" height="12" rx="4" fill="#000" opacity=".14"/><circle cx="-8" cy="-26" r="6" fill="var(--teal)"/><circle cx="8" cy="-26" r="6" fill="var(--teal)"/></g>
<g transform="translate(590 380) rotate(-12)"><rect x="-30" y="-14" width="60" height="28" rx="6" fill="var(--sky)"/><rect x="-30" y="4" width="60" height="10" rx="4" fill="#000" opacity=".14"/></g>
<g transform="translate(500 400) rotate(30)"><path d="M0 -26 L24 16 H-24 Z" fill="var(--sun2)" stroke="#E0A400" stroke-width="2" stroke-linejoin="round"/></g>
<g transform="translate(470 160) rotate(-25)"><circle r="14" fill="#2B1D33"/><circle r="5.5" fill="var(--sun2)"/></g>
<ellipse cx="560" cy="452" rx="70" ry="9" fill="#000" opacity=".12"/>
<!-- small kid-built tower -->
<g transform="translate(96 330)"><rect x="-18" y="40" width="36" height="70" rx="5" fill="var(--sky)"/><rect x="-26" y="10" width="52" height="30" rx="5" fill="var(--teal)"/><path d="M-26 10 L0 -18 L26 10Z" fill="var(--coral)"/></g>
</svg>'''

# ---------------------------------------------------------------- icon sprite
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-packaging" viewBox="0 0 24 24"><path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z M3 7.5 12 12l9-4.5 M12 12v9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
<symbol id="i-life" viewBox="0 0 24 24"><path d="M20 12a8 8 0 0 1-13.7 5.6M4 12a8 8 0 0 1 13.7-5.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M18.5 2.8v4h-4M5.5 21.2v-4h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-modularity" viewBox="0 0 24 24"><rect x="3" y="3" width="8" height="8" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><rect x="13" y="3" width="8" height="8" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><rect x="3" y="13" width="8" height="8" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><rect x="13" y="13" width="8" height="8" rx="2" fill="currentColor" opacity=".35"/></symbol>
<symbol id="i-energy" viewBox="0 0 24 24"><path d="M5 19C5 10 11 4 20 4c0 9-6 15-15 15z M5 19l7-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-flexibility" viewBox="0 0 24 24"><circle cx="7" cy="7" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><rect x="13" y="3" width="8" height="8" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M7 13l4.5 8h-9z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 17h7m-2.5-2.5L21 17l-2.5 2.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-origin" viewBox="0 0 24 24"><path d="M12 21s-7-6.3-7-11.5a7 7 0 0 1 14 0C19 14.7 12 21 12 21z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="9.5" r="2.5" fill="currentColor"/></symbol>
<symbol id="i-education" viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></symbol>
<symbol id="i-minus" viewBox="0 0 24 24"><path d="M5 12h14" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h13m-5-5 5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</defs></svg>'''


# ---------------------------------------------------------------- chapter: the toy
def ch_toy():
    tree = f'''<figure class="tree">
<div class="node root">The toy</div>
<div class="branch"><span class="lab">is an instrument for</span>{chips(["Play","Socialising","Affection","Education","Development"],"chip sun")}</div>
<div class="branch"><span class="lab">can be</span>
<div class="split">
<div class="leaf"><b>Self-made</b><small>{esc(T(12,"By self-made we mean").replace(" | "," "))}</small></div>
<div class="leaf"><b>Manufactured</b>
<div class="split2"><div><span class="mini">Industrial</span>{chips(["Long-lived","Seasonal","Ephemeral"],"chip")}</div><div><span class="mini">Craft</span></div></div></div>
</div></div>
<figcaption>What a toy is, and the kinds of toys the thesis distinguishes.</figcaption></figure>'''
    selfp = f'''<figure class="three">
<div class="col"><h4>Reasons</h4>{chips(["Play-related","Affective","Social","Instructive","Cost"],"chip sun")}</div>
<div class="col"><h4>Resources</h4>{chips(["Old toys","Salvaged materials","Industrial materials"],"chip sky")}</div>
<div class="col"><h4>Characteristics</h4>{chips(["Low cost","Affective value","Ephemerality","Education in reuse"],"chip teal")}{chips(["Potentially dangerous"],"chip coral")}</div>
<figcaption>Self-production at a glance.</figcaption></figure>'''
    TYPES = [('Plush toys and dolls', 0, '+0'), ('Musical', 0, '+0'), ('Construction', .58, '+7 months'),
             ('Puzzle', .58, '+7 months'), ('Outdoor', 1, '+1 year'), ('Vehicles', 1, '+1 year (rocking horse), +3 years (tricycle)'),
             ('Action figure', 2, '+2 years'), ('Educational', 2, '+2 years'), ('Arts and crafts', 3, '+3 years'),
             ('Board games', 3, '+3 years'), ('Catapults', 10, '+10 years'), ('Cycles and ride-ons', None, 'age not given'),
             ('Pretend play', None, 'age not given')]
    rows = ''
    for n, a, lab in TYPES:
        if a is None:
            bar = '<div class="bar none"></div>'
        else:
            left = a / 12 * 100
            bar = f'<div class="bar" style="--l:{left:.1f}%"></div>'
        rows += f'<div class="trow"><span class="tn">{n}</span><div class="track">{bar}</div><span class="ta">{esc(lab)}</span></div>'
    types = f'''<figure class="types"><div class="trow axis"><span></span><div class="ticks"><span>0</span><span>3</span><span>6</span><span>9</span><span>12 years</span></div><span></span></div>{rows}
<figcaption>Thirteen toy types and the age from which each can be used (after the CPSC guide). Bars start at the minimum age.</figcaption></figure>'''
    fac = ''
    crit = {
        'packaging': ['Materials used', 'Single-material or multi-material', 'Appropriate size', 'Integration into the game or toy'],
        'life': items(19, 'Ease of collection'),
        'modularity': items(19, 'Ease of disassembly'),
        'energy': ['Secondary raw material', 'Easily reprocessable raw material', 'Alternative or basic energy to power play (kinetic energy...)'],
        'flexibility': ['Adaptable', 'Multiform', 'Transformation (takes various forms but does not return to its original state)', 'Multi-play', 'Decoratable'],
        'origin': items(19, 'Made in |'),
        'education': items(19, 'Reuse |'),
    }
    for k, n in FACT:
        fac += f'<div class="fac f-{k}">{ico(k,"ico big")}<h4>{n}</h4>{ul(crit[k])}</div>'
    return f'''
<section class="chapter c-sun" id="toy"><div class="wrap"><h2>The toy</h2><p class="lede">What a toy is, how toys are made, and the seven factors used to judge whether one is eco-sustainable.</p></div></section>
<section class="band" id="intro"><div class="wrap cols">
<div><h3>Introduction</h3>{p(8,"This analysis addresses")}<p class="ded">{esc(T(6,"To Raphaella"))}</p></div>
<div>{quote(12,"“..if play")}<p class="src">CPSC, “Which toy for which child: a consumer’s guide for selecting suitable toys”, pub. 285–286, Washington D.C.</p></div>
</div></section>
<section class="band"><div class="wrap cols">
<div><h3>What is it?</h3>{p(12,"The toy is an instrument")}<h3>Classification</h3>{p(12,"As a first classification")}</div>
<div>{tree}</div></div></section>
<section class="band alt" id="self"><div class="wrap">
<h3>Self-production</h3>{quote(15,"We define as self-made")}
<div class="cols"><div>
<h4>Reasons</h4>{p(15,"The reasons that can lead")}{ul(items(15,"play-related"))}
<h4>Resources</h4>{p(15,"The resources are essentially")}{ul(items(15,"old toys"))}
</div><div>
<h4>Characteristics</h4>{p(15,"A strong emotional bond")}
<h4>Useful data</h4>{p(15,"Of the five families")}
{selfp}</div></div></div></section>
<section class="band" id="types"><div class="wrap cols">
<div><h3>Types</h3>{p(17,"The following categorisation")}{p(17,"Thirteen types")}</div>
<div>{types}</div></div></section>
<section class="band alt" id="factors"><div class="wrap">
<h3>Eco-sustainability factors</h3><div class="narrow">{p(19,"This method of analysis")}</div>
<div class="facs">{fac}</div>
{note("* “Il fare ecologico”, Cristina Lanzavecchia, Turin, Mondadori Editori")}
</div></section>'''


# ---------------------------------------------------------------- chapter: analysis
CATS_ORDER = []
for x in PR:
    if x['cat'] not in CATS_ORDER:
        CATS_ORDER.append(x['cat'])


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def title_case(s):
    small = {'and', 'of', 'the'}
    w = s.lower().split()
    out = []
    for i, x in enumerate(w):
        out.append(x if (x in small and i) else x[:1].upper() + x[1:])
    t = ' '.join(out)
    return t.replace('Ii', 'II')


NAME_FIX = {'UBERSTIX': 'Überstix', 'MAKEDO©': 'Makedo', 'H2GO': 'H2GO', 'ECO MIC': 'Eco Mic', 'ECO-YOYO': 'Eco-yoyo',
            'GROW-UP': 'Grow-up', 'ARCHI-TÉLÉVISION': 'Archi-télévision', 'TUBÒ PITAGORICO': 'Tubò Pitagorico',
            'PEEK-A-BOO': 'Peek-a-boo', 'WELCOME!': 'Welcome!', 'PLAYMAIS': 'Playmais', 'PLAYRETHINK': 'Playrethink',
            'RED WOOD GREEN CARDS': 'Red Wood Green Cards', 'DINO ADVENTURE RIG': 'Dino Adventure Rig'}


def pname(x):
    return NAME_FIX.get(x['name'], title_case(x['name']))


def product_card(x):
    m = x['m']
    meta = []
    if m['age']: meta.append(('Age', m['age']))
    if m['price']: meta.append(('Price, 2010', m['price']))
    if m['designer']: meta.append(('Designer', title_case(m['designer']) if m['designer'].isupper() else m['designer']))
    for n in m['notes']: meta.append(('Status', n.capitalize()))
    metah = ''.join(f'<div><dt>{a}</dt><dd>{esc(b)}</dd></div>' for a, b in meta)
    if m['url']:
        metah += f'<div><dt>Website, 2010</dt><dd>{esc(m["url"].replace("http://",""))}</dd></div>'
    prof = '<span class="tag">Presented as eco-sustainable</span>' if m['profile'] else ''

    def group(lst, cls):
        out = ''
        for k, n in FACT:
            its = [e['t'] for e in lst if e['f'] == k]
            if its:
                out += f'<li class="{cls}">{ico(k)}<span><b>{n}</b>{"; ".join(esc(i) for i in its)}</span></li>'
        return out
    pos = group(x['pos'], 'pos')
    neg = group(x['neg'], 'neg')
    img = f'<img src="img/{x["img"]}" alt="{esc(pname(x))}">' if x['img'] else ''
    extra = ''.join(f'<img class="ex" src="img/{e}" alt="">' for e in x['extra'])
    desc = ''.join(f'<p>{esc(d)}</p>' for d in x['desc'])
    return f'''<article class="prod" id="p-{slug(x["name"])}" data-cat="{slug(x["cat"])}">
<div class="pimg">{img}<div class="exs">{extra}</div></div>
<div class="pbody"><h4>{esc(pname(x))}</h4>{prof}<dl class="meta">{metah}</dl>{desc}
<div class="pn"><div><h5>Strengths</h5><ul class="fl">{pos}</ul></div>{f'<div><h5>Weak points</h5><ul class="fl">{neg}</ul></div>' if neg else ''}</div>
</div></article>'''


def ch_analysis():
    # overview matrix
    head = ''.join(f'<th title="{n}">{ico(k)}<span class="sr">{n}</span></th>' for k, n in FACT)
    rows = ''
    for c in CATS_ORDER:
        rows += f'<tr class="cat"><th colspan="8">{esc(title_case(c))}</th></tr>'
        for x in [y for y in PR if y['cat'] == c]:
            cells = ''
            for k, n in FACT:
                np_ = sum(1 for e in x['pos'] if e['f'] == k)
                nn = sum(1 for e in x['neg'] if e['f'] == k)
                d = ''
                if np_: d += f'<i class="dot g" title="{np_} strength(s)">{np_}</i>'
                if nn: d += f'<i class="dot r" title="{nn} weak point(s)">{nn}</i>'
                cells += f'<td>{d}</td>'
            rows += f'<tr><th><a href="#p-{slug(x["name"])}">{esc(pname(x))}</a></th>{cells}</tr>'
    tot_pos = sum(len(x['pos']) for x in PR)
    tot_neg = sum(len(x['neg']) for x in PR)
    notcert = sum(1 for x in PR for e in x['neg'] if 'not certified' in e['t'])
    matrix = f'''<div class="scroll mx"><table class="matrix"><thead><tr><th>Product</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="legend"><i class="dot g">n</i> strengths and <i class="dot r">n</i> weak points per factor, as marked on the original product infographics.</p>'''
    filt = '<div class="filters" role="group" aria-label="Filter products by category"><button class="on" data-f="all">All 26</button>' + ''.join(
        f'<button data-f="{slug(c)}">{esc(title_case(c))}</button>' for c in CATS_ORDER) + '</div>'
    cards = ''
    for c in CATS_ORDER:
        xs = [y for y in PR if y['cat'] == c]
        q = xs[0]['quote']
        qh = f'<blockquote class="catq">{esc(q)}</blockquote>' if q else ''
        cards += f'<div class="catblock" id="cat-{slug(c)}" data-cat="{slug(c)}"><h3 class="cath">{esc(title_case(c))}</h3>{qh}' + ''.join(product_card(x) for x in xs) + '</div>'
    gots = note('Eflant: SKAL and GOTS certified. GOTS is the “Global Organic Textile Standard”.', 'Playmais quote source: www.Loick-Biowertstoffe.com')
    return f'''
<section class="chapter c-teal" id="analysis"><div class="wrap"><h2>The analysis</h2><p class="lede">Twenty-six toys sold as, or designed to be, eco-sustainable, judged against the seven factors.</p></div></section>
<section class="band" id="overview"><div class="wrap">
<div class="stats"><div><b>26</b><span>toys analysed in 13 categories</span></div><div><b>{tot_pos}</b><span>strengths marked</span></div><div><b>{tot_neg}</b><span>weak points marked</span></div><div><b class="cor">{notcert}</b><span>sold as eco-friendly without certification</span></div></div>
<h3>All toys against the seven factors</h3>{matrix}
</div></section>
<section class="band alt" id="products"><div class="wrap">{filt}<div id="prods">{cards}</div>{gots}</div></section>'''


# ---------------------------------------------------------------- generic info quadrant renderer
def quad(title, data):
    out = ''
    for q, chans in data:
        li = ''.join(f'<li><b>{esc(c)}</b>{"".join(f"<span>{esc(n)}</span>" for n in ns)}</li>' for c, ns in chans)
        out += f'<div class="q q-{slug(q)}"><h5>{esc(q)}</h5><ul>{li}</ul></div>'
    return f'<figure class="quad"><div class="qg">{out}</div><figcaption>{esc(title)}</figcaption></figure>'


SIM = 'Many products are labelled eco just because they have wooden parts or a handcrafted look: the problem of environmental simulacra'
CERTU = 'Unknown to most; understanding them requires in-depth knowledge of environmental organisations and issues'
TVHAZ = ['In Europe it is limited to reporting toy seizures and scandals', 'In the United States, it also reports recalls and the steps consumers should take']
RECALL = 'Voluntary or external: the reference bodies are the European RAPEX and the US CPSC. While the latter is fairly well known in the USA, in the EU RAPEX is unknown to most.'


def cyc(nodes):
    """Simple row of cards connected by arrows."""
    out = []
    for i, (h, body) in enumerate(nodes):
        out.append(f'<div class="cn"><h5>{esc(h)}</h5>{body}</div>')
    return '<div class="cyc">' + f'{ico("arrow","ar")}'.join(out) + '</div>'


def freq_rows(rows):
    lvl = {'Rarely': 1, 'Occasional': 2, 'Medium frequency, 4–6 times a year': 3, 'High frequency, monthly/weekly': 4,
           'Not very common': 1, 'Very common': 4, 'Main': 4}
    h = ''
    for name, f, extra, kind in rows:
        w = lvl[f] / 4 * 100
        h += f'<div class="frow"><span class="fn">{esc(name)}</span><div class="ftrack"><div class="fbar {kind}" style="width:{w:.0f}%"></div></div><span class="ff">{esc(f)}{(" · " + esc(extra)) if extra else ""}</span></div>'
    return h


# ---------------------------------------------------------------- chapter: relationship
def ch_relationship():
    actors = '''<figure class="actors">
<div class="act"><h5>Distributors</h5><p>Retail chains · Specialist shops · Non-specialist points of sale</p></div>
<div class="act"><h5>Parents</h5><p>Five families of various compositions and social backgrounds</p></div>
<div class="act"><h5>Children</h5><p>Stages of development, from 0 to 12 years</p></div>
<div class="act"><h5>Teachers</h5><p>Private school · Public school</p></div>
<figcaption>The players in the relationship with the toy, each described by information, acquisition and disposal.</figcaption></figure>'''
    d_info = quad('How distributors learn about toys', [
        ('Existence', [('Suppliers', ['Main channel']), ('Mass media', ['Television', 'Trade magazines']),
                       ('Trade fairs', ['Where new products are presented', 'Access mainly limited to large-scale retail, high-volume shops and specialists'])]),
        ('Safety', [('Suppliers', ['Formal reassurance about product safety']), ('Brand', ['Provides a safety guarantee that people rely on (sometimes blindly)']),
                    ('Certificates', ['The reference is the ASTM mark in the US and the CE mark in the EU']),
                    ('Appearance of the toy', ['Provides a safety guarantee that people rely on (sometimes blindly)'])]),
        ('Environmental', [('Suppliers', []), ('Brand', ['Especially in the US market, brands with an eco image are perceived as eco-sustainable regardless of the product\'s actual characteristics']),
                           ('Certificates', [CERTU]), ('Appearance of the toy', [SIM]), ('Trade fairs', ['There is no area dedicated to eco-toys'])]),
        ('Hazards', [('Official recalls', ['No knowledge of RAPEX and CPSC']),
                     ('Suppliers', ['Who, as industry representatives, are responsible for withdrawing dangerous products and then refunding shopkeepers'])]),
    ])
    d_acq = f'''<figure class="flow3">
<div class="fcol"><h5>Channels</h5><div class="fcard"><b>Wholesalers</b><span>Main</span></div><div class="fcard"><b>Manufacturers</b><span>Common only for national distribution and short distances</span></div></div>
<div class="fcol"><h5>Reasons</h5><div class="fcard"><b>Demand</b><span>Influenced by the purchasing reasons of parents and schools</span></div><div class="fcard"><b>Profit</b><span>Maintained · Expected</span></div></div>
<div class="fcol"><h5>Selection factors</h5><div class="fcard"><b>Quality</b><span>Play · Visible · Safety · Environmental</span></div><div class="fcard"><b>Product type</b></div><div class="fcard"><b>Child's stage of development</b></div></div>
<figcaption>How distributors acquire toys.</figcaption></figure>'''
    d_disp = f'''<figure class="flow3">
<div class="fcol"><h5>Returns, to the wholesaler</h5><div class="fcard"><b>Defective</b></div><div class="fcard"><b>Safety recall</b><span>Voluntary: by the companies</span><span>External: RAPEX, European recall body; CPSC, American recall body</span><span>Reasons: choking hazard, strangulation hazard, lead</span></div></div>
<div class="fcol"><h5>Unsold stock</h5><div class="fcard"><b>Back to the supplier</b><span>Fairly common behaviour, especially among temporary or non-specialist retailers</span></div></div>
<div class="fcol"><h5>Charity</h5><div class="fcard"><b>Donated</b><span>Rare behaviour</span></div></div>
<figcaption>How distributors dispose of toys.</figcaption></figure>'''

    p_info = quad('How parents learn about toys', [
        ('Existence', [('Television', ['Main channel', 'Advertising and programmes']), ('Child', ['First point of reference']),
                       ('Place of purchase', ['Fairly influential channel', 'Favoured by family strolls']), ('Internet and magazines', ['Channel used by a minority'])]),
        ('Safety', [('Appearance of the toy', ['Provides a safety guarantee that people rely on (sometimes blindly)']), ('Brand', ['Provides a safety guarantee that people rely on (sometimes blindly)']),
                    ('Certificates', ['The only point of reference for families: the CE mark'])]),
        ('Environmental', [('Appearance of the toy', [SIM]), ('Brand', ['Especially in the US market, brands with an eco image are perceived as eco-sustainable regardless of the product\'s actual characteristics']),
                           ('Certificates', [CERTU]), ('Internet', ['A very young channel, but with strong potential', 'Many websites and blogs deal with sustainable toys – see www.inhabitots.com'])]),
        ('Hazards', [('Word of mouth', ['The most direct channel; it fosters preconceptions and misinformation']), ('Official recalls', [RECALL]),
                     ('Television', TVHAZ), ('Internet', ['Few magazines, but fairly many websites, deal with these issues'])]),
    ])
    chan = [
        ('Non-specialist', 'Newsstands, market stalls', 'Low-cost toys bought very frequently, monthly/weekly'),
        ('Large-scale retail', "Toys r' US, Wal-Mart, ToysCenter", 'Toys of varying lifespans and brands; occasional purchases and specific events'),
        ('Specialist shops', 'Wide range', 'Specialist staff who help with purchases; place for assessment and family strolls'),
        ('Internet', 'E-bay, Freecycle, Amazon', 'Planned purchase; small toys; used by few; risk of fakes'),
        ('Family hand-me-downs', 'Very common attitude', 'Trust in the source'),
        ('Charity', 'Religious institutions, hospitals, volunteer groups', 'Hard to access; they raise suspicion; keeps dangerous toys in circulation'),
    ]
    chanh = ''.join(f'<div class="fcard"><b>{esc(a)}</b><span class="k">{esc(b)}</span><span>{esc(c)}</span></div>' for a, b, c in chan)
    reasons = freq_rows([
        ('Affection', 'High frequency, monthly/weekly', '', 'g'), ('Parties', 'Medium frequency, 4–6 times a year', '', 'g'),
        ('Reward', 'Occasional', '', 'g'), ('Education', 'Rarely', '', 'g'),
        ('Control', 'Very common', '', 'r'), ('Preconceptions', 'Very common', 'the classic one is sexist; ideological', 'r'),
        ('Compensation', 'Not very common', 'typical of single parents or parents too absorbed in work', 'r')])
    p_acq = f'''<figure class="block"><h5>Channels</h5><div class="cgrid">{chanh}</div>
<h5>Reasons for buying</h5><div class="freq"><div class="fleg"><span class="g">Good reasons</span><span class="r">Bad reasons*</span></div>{reasons}</div>
<h5>Selection factors</h5><div class="cgrid three"><div class="fcard"><b>Request</b><span>Influenced by the child's wishes</span></div><div class="fcard"><b>Value for money</b><span>Material · Type · Lifespan · Budget · Reputation · Size · Incentive</span></div><div class="fcard"><b>Quality</b><span>Play · Visible · Safety · Environmental</span></div></div>
<figcaption>How parents acquire toys. The bars show how often each reason comes up in the interviews.</figcaption></figure>'''
    p_disp = f'''<figure class="flow3">
<div class="fcol"><h5>Keeping</h5><div class="fcard"><b>Very common</b><span>Emotional bond</span><span>Not understanding other ways of disposal</span></div></div>
<div class="fcol"><h5>Exchange, gift, resale</h5><div class="fcard"><b>Family hand-me-downs</b></div><div class="fcard"><b>Internet · Second-hand shops</b></div><div class="fcard"><b>Charity</b><span>Hard to access; collection points almost non-existent</span><span>Volunteer groups and hospitals</span></div><div class="fcard"><b>Trade-in programmes</b><span>Returned in exchange for benefits</span><span>Dangerous products withdrawn from the market</span></div></div>
<div class="fcol"><h5>Waste</h5><div class="fcard"><b>Mixed waste</b><span>Especially for multi-material and wooden toys</span></div><div class="fcard"><b>Separate collection</b><span>Rarely</span></div><div class="fcard"><b>Abandonment</b><span>The product is left next to the waste bins</span><span>Picked up by someone who needs it</span></div></div>
<figcaption>How parents dispose of toys.</figcaption></figure>'''

    stages = '''<figure class="stages"><div class="sbar"><div class="s1"><b>Sensorimotor</b><span>0–2 years</span></div><div class="s2"><b>Pre-operational</b><span>2–7 years</span></div><div class="s3"><b>Concrete operations</b><span>7–12 years</span></div></div>
<figcaption>Piaget's stages of development, drawn to scale from birth to 12 years.</figcaption></figure>'''
    plays = [('Activity', items(73, 'Vehicles (a category')), ('Manipulation', items(73, 'Construction Puzzles')),
             ('Pretend', items(73, 'Dolls and plush')), ('Creative', items(73, 'Musical |')), ('Educational', items(73, 'Board games |'))]
    plays[0] = ('Activity', ['Vehicles (a category in which we also include push and pull toys)', 'Cycles and ride-ons', 'Outdoor (linked to physical activity)', 'Catapults and flying toys'])
    plays[1] = ('Manipulation', ['Construction', 'Puzzles and brain teasers', 'Outdoor (toys that use sand, wind and natural elements in general)'])
    playh = ''.join(f'<div class="play pl-{slug(a)}"><h5>{a}</h5>{ul(b)}</div>' for a, b in plays)

    mil = [('0–6 months', 'Development of simple reflexes; development of circular reactions',
            ['Touches', 'Looks', 'Listens', 'Tastes', 'Squeezes', 'Grasps voluntarily', 'Repeats pleasant and interesting actions (moves, bangs, kicks, puts in mouth)', 'Starts to sit with support', 'Tells strangers from family', 'Crawls', 'Teething begins']),
           ('7–12 months', 'Emergence of logical thought; coordination of circular reactions',
            ['Distinguishes intentions from results', 'Presses levers', 'Opens and closes', 'Makes things pop up', 'Pushes', 'Rolls', 'Throws', 'Empties and fills', 'Shakes', 'Bites', 'Sits unaided', 'Starts pulling up to stand', 'Walks holding on', 'Points at objects, trying to name them']),
           ('12–24 months', 'Development of curiosity; emergence of creativity; understanding that absent objects exist',
            ['Interested in the properties of objects and how they react to manipulation', 'Small pseudo-experiments to achieve results', 'Uses symbols', 'Kicks balls', 'Starts grouping', 'First imitations', 'Shows preferences'])]
    milh = ''.join(f'<div class="mile"><h5>{a}</h5><p class="k">{esc(b)}</p>{chips(c,"chip")}</div>' for a, b, c in mil)
    toys02 = [('0–6 months', [('Manipulation', ['Squeezable toys', 'Graspable and hanging toys', 'Balls < 44 mm Ø', 'Simple construction toys']),
                              ('Pretend', ['Dolls and plush toys, easy to drag, simple shapes']), ('Creative', ['Simple rattles'])]),
              ('7–12 months', [('Manipulation', ['Pre-puzzles max 3 pcs', 'Activity boxes and cubes', 'Stacking toys']), ('Activity', ['Push and pull toys without handle']), ('Pretend', ['Floating toys'])]),
              ('12–24 months', [('Manipulation', ['Puzzles 3-5 pcs', 'Pop-up', 'Activity boxes with play-pen']), ('Pretend', ['Push and pull toys with string', 'Cycles and ride-ons without pedals', 'Climbing toys and tunnels'])])]

    def toygrid(data):
        h = ''
        for age, groups in data:
            g = ''.join(f'<div class="tg pl-{slug(n)}"><b>{n}</b>{ul(xs)}</div>' for n, xs in groups)
            h += f'<div class="tcol"><h5>{age}</h5>{g}</div>'
        return f'<div class="tgrid">{h}</div>'
    toys27 = [('2–3 years', [('Pretend', ['Pretend play']), ('Activity', ['Climbing toys', 'Vehicles']), ('Learning', ['Abacuses and simple maths toys']),
                             ('Creative', ['Musical toys and first real instruments']), ('Manipulation', ['Puzzles 6-12 pcs', 'Large pegs', 'Magnetic toys', 'Construction pieces +5 cm'])]),
              ('3–5 years', [('Pretend', ['Action figures', 'Soft, realistic-looking dolls', 'For war games']), ('Learning', ['Cards', 'Science and nature']),
                             ('Creative', ['Crayons and paints', 'Modelling clay and similar'])]),
              ('6–8 years', [('Pretend', ['Magic']), ('Creative', ['Sewing and weaving', 'Art toys']), ('Activity', ['Complex construction toys'])])]
    toys712 = [('6–8 years', [('Pretend', ['With password', 'Models, including science models']), ('Activity', ['Water guns']), ('Educational', ['Strategy', 'Board games'])]),
               ('9–12 years', [('Activity', ['Bicycles', 'Battery-powered karts', 'Complex climbing frames']), ('Manipulation', ['Puzzles 2000 pcs and 3D', 'Tangram', 'Mazes']), ('Educational', ['Chess'])])]

    def rel(title, rows):
        h = ''.join(f'<div class="fcard"><b>{esc(a)}</b>{"".join(f"<span>{esc(x)}</span>" for x in b)}</div>' for a, b in rows)
        return f'<figure class="block"><div class="cgrid four">{h}</div><figcaption>{esc(title)}</figcaption></figure>'
    rel02 = rel('The child (0–2 years) and the toy.', [
        ('Information', ['There can be no real information channel', 'Simple, linked to interest in bright colours, sounds and manipulation', 'The child perceives anything as a possible tool for play']),
        ('Acquisition', ['Parents and other close people']),
        ('Self-production', ['Still a distant concept', 'Any object can become a tool for play']),
        ('Disposal', ['No attitudes towards disposal exist yet'])])
    rel212 = rel('The child (2–12 years) and the toy.', [
        ('Information', ['Mass media: creation of imaginary worlds linked to the product; commercial communication', 'Friends: fashionable toy; linked to belonging to the group',
                         'Distributors: product image, scents, evocative settings, strategic display', 'Family: discovered after receiving a gift']),
        ('Acquisition', ['Gifts', 'Exchange']),
        ('Self-production', ['Pre-operational stage: starts making their own tools to reach specific goals in play', 'Concrete operational stage: gradual loss of interest in self-production in favour of technology (less common in girls)']),
        ('Disposal', ['Exchange', 'Keeping'])])
    char27 = rel('Characteristics of the pre-operational stage.', [
        ('Learns to represent', ['Can represent things that are not present', 'Imitation', 'First use of language']),
        ('Egocentrism', ["Finds it hard to take others' points of view"]),
        ('Animism and belief in magic', ['Believes inanimate objects are alive', 'Easily impressed by conjuring tricks']),
        ('Concentration and intuition', ['Difficulty retaining information (numbers, quantities, materials, etc.)', 'One-directional (only on one feature over the others)', 'They know that they know something without understanding where it comes from'])])
    char712 = rel('Characteristics of the concrete operational stage.', [
        ('Advanced logic', ['Orders information and actions to achieve a specific result', 'Can retrace steps already taken']),
        ('Taxonomy', ['Groups in an orderly, rational way, classifying and creating sets']),
        ('Disenchantment', ['No longer believes in magic and associated figures such as Father Christmas']),
        ('Sociability', ['No longer egocentric', 'Forms social groups and splits into boys and girls', 'Comparison', 'Learns to win and lose'])])

    t_info = quad('How teachers learn about toys', [
        ('Existence', [('Child', ['First point of reference']), ('Shop', ['Not particularly influential', 'Mainly private schools']),
                       ('Magazines', ["Suppliers' annual catalogues"]), ('Television', ['Of little influence, especially for educational toys'])]),
        ('Safety', [('Appearance of the toy', ['Provides a safety guarantee that is relied on with judgement']), ('Brand', ['Provides a safety guarantee that is relied on']),
                    ('Certificates', ['They refer to the CE or ASTM mark'])]),
        ('Environmental', [('Appearance of the toy', [SIM]), ('Brand', ['Little interest in or knowledge of brands linked to environmental sustainability', 'Not a deciding factor in purchasing']),
                           ('Certificates', [CERTU]), ('Internet', ['An overlooked channel, but with strong information potential', 'Many websites and blogs deal with sustainable toys (see www.inhabitots.com)'])]),
        ('Hazards', [('Word of mouth', ['Usually parents. A source that is not always reliable, based on preconceptions']), ('Recalls', [RECALL]),
                     ('Television', TVHAZ), ('Magazines and internet', ['Few magazines, but fairly many websites, deal with these issues'])]),
    ])
    t_acq = f'''<figure class="block"><div class="cgrid four">
<div class="fcard"><b>Donation</b><span>Fundamental and main channel</span></div>
<div class="fcard"><b>Non-specialist distributors</b><span>Occasionally for rewards and parties</span><span>Mainly private schools</span></div>
<div class="fcard"><b>Specialist shops and large-scale retail</b><span>Rarely used</span></div>
<div class="fcard"><b>Suppliers</b><span>Rarely used</span><span>Important for schools that base their teaching on toys</span></div></div>
<h5>Reasons</h5><div class="freq">{freq_rows([("Education","Main","","g"),("Reward","Occasional","mainly in private schools","g"),("Parties","Rarely","mainly in private schools","g")])}</div>
<h5>Selection factors</h5><div class="cgrid three"><div class="fcard"><b>Value for money</b><span>Material · Type · Lifespan · Budget</span></div><div class="fcard"><b>Quality</b><span>Play · Visible · Safety · Environmental</span></div></div>
<figcaption>How schools acquire toys.</figcaption></figure>'''
    t_disp = '''<figure class="flow3"><div class="fcol"><h5>Passing on</h5><div class="fcard"><b>Passed on within the school from class to class</b></div></div>
<div class="fcol"><h5>Waste</h5><div class="fcard"><b>Mixed waste</b><span>Especially for multi-material and wooden toys</span></div><div class="fcard"><b>Separate collection</b><span>Only for paper and, where possible, easily separable plastic</span><span>Lack of adequate separate-collection tools</span></div></div>
<figcaption>How schools dispose of toys.</figcaption></figure>'''

    return f'''
<section class="chapter c-coral" id="relationship"><div class="wrap"><h2>The relationship between toys and players</h2><p class="lede">How distributors, parents, children and teachers find out about toys, acquire them and get rid of them.</p></div></section>
<section class="band"><div class="wrap cols">
<div>{quote(51,"<< There")}<p class="src">Matt Taylor, creator of He-Man© and lecturer in Toy Design at the Otis College of Art and Design, Los Angeles. Interview of 18-12-2007 with Frances Anderton for KCRW Design and Architecture, “The serious business of designing toys”.</p>
<h3>The analysis</h3>{p(51,"The following analysis")}{p(51,"These are then described")}{chips(["Information","Acquisition","Disposal"],"chip coral")}</div>
<div>{actors}</div></div></section>

<section class="band alt" id="distributors"><div class="wrap"><h3 class="who">Distributors</h3>
<div class="cols" id="dist-info"><div><h4>Information channels</h4>{p(55,"The interviews revealed")}<h4>Trade fairs</h4>{p(55,"Annual trade fairs")}{note("*1 www.toyassociation.org","*2 www.nurembergtoyfair.com","*3 www.china-toy-expo.com")}</div><div>{d_info}</div></div>
<div class="cols" id="dist-acq"><div><h4>Acquisition</h4><h5>Channels</h5>{p(57,"Toys are acquired through")}<h5>Reasons</h5>{p(57,"The reasons for buying")}</div><div>{d_acq}</div></div>
<div id="dist-disposal"><h4>Disposal</h4>{quote(59,'"An estimated')}
<div class="cols"><div><h5>Returns</h5>{p(59,"Returns are the most")}<h5>Unsold stock</h5>{p(59,"This happens when")}</div><div><h5>Recalls</h5>{p(59,"What has just been said")}</div></div>
{d_disp}
{note(T(59,"*1"),T(59,"*2"),T(59,"*3"),T(59,"*4"))}</div>
</div></section>

<section class="band" id="parents"><div class="wrap"><h3 class="who">Parents</h3>
<div class="cols"><div><h4>Information</h4>{quote(63,'"Our mission')}{p(63,"Users discover that")}
<h5>Internet and online magazines</h5>{p(63,"From safety to")}<h5>Brand</h5>{p(63,"Information coming from")}<h5>Appearance of the toy</h5>{p(63,"This is a key factor")}<h5>Shopping strolls</h5>{p(63,"A fairly common phenomenon")}<h5>Hazards</h5>{p(63,"Parents learn about")}</div>
<div>{p_info}</div></div>
<h4>Acquisition</h4><div class="cols"><div>{quote(65,'"When he saw')}<h5>Reasons and selection factors</h5>{p(65,"The reasons for buying can")}</div><div><h5>The channels</h5>{p(65,"Parents say they buy")}</div></div>
{p_acq}{note(T(65,"* \"Che gioco"))}
<h4>Disposal</h4><div class="cols"><div>{quote(67,'"Our greatest')}{p(67,"Disposal happens through")}<h5>Conservation</h5>{p(67,"Common behaviour")}<h5>Waste</h5>{p(67,"Toys end up as waste")}</div><div><h5>Exchange, gift, resale</h5>{p(67,"It should be stressed")}</div></div>
{p_disp}{note(T(67,"*1"),T(67,"*2"),T(67,"*3"),T(67,"*4"))}
</div></section>

<section class="band alt" id="children"><div class="wrap"><h3 class="who">Children</h3>
<div class="cols"><div><h4>Stages of development</h4>{quote(71,'"The principal goal')}<h5>Description of the aims</h5>{p(71,"For the analysis of developmental")}</div><div>{stages}</div></div>
<h4>Play types</h4><div class="cols"><div>{quote(73,"When I was a little girl")}</div><div>{p(73,"The types of play described")}</div></div>
<div class="plays">{playh}</div>
<h4>0–2 years: the sensorimotor stage</h4><div class="narrow">{p(75,"In this stage the child develops")}</div>
<div class="cols3"><div><h5>0–6 months</h5>{p(75,"Simple reflexes develop")}</div><div><h5>7–12 months</h5>{p(75,"Logical thought emerges")}</div><div><h5>12–24 months</h5>{p(75,"In the six months after")}</div></div>
<div class="miles">{milh}</div>
<h4>0–2 years: suitable toys by type of play</h4><div class="cols"><div>{p(77,"It is easy to see")}{p(77,"A qualitative assessment")}{p(77,"As for the eco-sustainability")}</div><div>{toygrid(toys02)}<p class="nb">N.B. Toys suitable for older ages also include those of earlier ages.</p></div></div>
<h4>0–2 years: relationship with the toy</h4><div class="cols"><div>{p(79,"Information about the existence")}{p(79,"The same applies to self-production")}</div><div>{p(79,"Toys are acquired through parents")}{p(79,"As for disposal")}</div></div>{rel02}
<h4>2–7 years: the pre-operational stage and suitable toys</h4><div class="cols"><div><h5>Characteristics</h5>{p(81,"Between two and seven")}<h5>Symbolic functions</h5>{p(81,"The child learns to represent")}<h5>Intuitive thought</h5>{p(81,"The child shows well-developed")}</div><div><h5>Suitable toys</h5>{p(81,"Looking at the toys suited")}{note("* Piaget's three mountains experiment")}</div></div>
{char27}{toygrid(toys27)}
<h4>7–12 years: the concrete operational stage and suitable toys</h4><div class="cols"><div><h5>Characteristics</h5>{p(83,"The child has now fully")}{p(83,"Disenchantment also sets in")}</div><div>{p(83,"Egocentrism fades")}{p(83,"This is the key phase")}</div></div>
{char712}{toygrid(toys712)}
<h4>2–12 years: relationship with the toy</h4>{quote(85,'"Playing means')}<div class="cols"><div><h5>Information</h5>{p(85,"As we have said, at this stage")}</div><div><h5>Acquisition and disposal</h5>{p(85,"In both stages these factors")}<h5>Self-production</h5>{p(85,"Self-production appears")}</div></div>
{rel212}{note(T(85,"*1"),T(85,"*2"))}
</div></section>

<section class="band" id="teachers"><div class="wrap"><h3 class="who">Teachers and school</h3>
<div class="cols"><div><h4>Information</h4><h5>Existence</h5>{p(89,"Information about a toy's existence")}<h5>Safety</h5>{p(89,"The dynamics here")}<h5>Environmental</h5>{p(89,"What seems to be missing")}<h5>Hazards</h5>{p(89,"Information on this aspect")}</div><div>{t_info}</div></div>
<h4>Acquisition</h4>{quote(91,'"<<Good morning')}<div class="cols"><div><h5>How and why</h5>{p(91,"The main way schools acquire")}{p(91,"Donations mainly concern")}</div><div>{p(91,"The other channels")}{p(91,"In any case, when toys")}{note("* For further reading see the Montessori teaching method")}</div></div>
{t_acq}
<h4>Disposal</h4><div class="cols"><div><h5>How it happens</h5>{p(93,"The ways schools dispose")}</div><div>{t_disp}</div></div>
</div></section>'''


# ---------------------------------------------------------------- chapter: quality
def ch_quality():
    q4 = '''<figure class="block"><div class="cgrid four">
<div class="fcard qa"><b>Play</b><span><i>Emotion</i>: fun, affection, anger, competition, etc. Determined through use</span><span><i>Socialising power</i>: determined through use; at present often determined by the idea one has of the product</span><span><i>Pedagogy</i>: through the idea one has of the product</span></div>
<div class="fcard qa"><b>Visible</b><span><i>Brand</i>: creates preconceptions that can hinder informed purchasing</span><span><i>Appearance</i>: fundamental for understanding whether there may be a risk of injury to the child</span><span><i>Material</i>: mainly related to understanding how durable the toy is</span><span><i>Lifespan</i>: determined by the first impression, which is then confirmed or not through use of the product</span></div>
<div class="fcard qa"><b>Toy safety</b><span>Primary or mandatory certificates</span><span>Secondary or voluntary certificates</span></div>
<div class="fcard qa"><b>Environmental</b><span>Brand</span><span>Eco-label</span><span>Eco-rating</span></div>
</div><figcaption>Four kinds of quality. Play and visible quality are perceived; safety and environmental quality can be measured.</figcaption></figure>'''
    cert = '''<figure class="flow3">
<div class="fcol"><h5>Primary or mandatory certificates</h5><div class="fcard"><b>ASTM F963-08</b><span>North America</span></div><div class="fcard"><b>ISO 8124</b><span>Europe (EN 71 in Italy)</span><span>Issued by I.I.S.G.; display of the logo is mandatory</span><span>Semi-optional placement: the standard specifies its size but gives no indication of a standard position</span></div></div>
<div class="fcol"><h5>Can be confused and counterfeited</h5><div class="fcard"><img class="mk" src="img/p100_787.webp" alt="CE marks: a genuine one and counterfeit examples"><span>China Export mark; real examples of counterfeit CE marks</span></div></div>
<div class="fcol"><h5>Secondary or voluntary certificates</h5><div class="fcard"><img class="mk" src="img/p100_790.webp" alt="Giocattoli Sicuri mark"><span>I.I.S.G. also grants authorisation to use the Safe Toys mark as further proof of safety</span><span>Set up by secondary national bodies, they certify that the toy complies with the standards in force</span><span>Unknown to most, they are easily ignored by consumers; they can cause confusion</span></div></div>
<figcaption>Safety certificates for toys, as of 2010.</figcaption></figure>'''
    env = '''<figure class="flow3">
<div class="fcol"><h5>Brand</h5><div class="fcard"><b>Most used strategy</b><span>Rarely backed by real certification</span><span>The problem of environmental simulacra</span></div></div>
<div class="fcol"><h5>Eco-label</h5><div class="fcard"><b>Mainly about materials</b><span>They provide specific values on the eco-sustainable production of the product from one point of view</span><span>Known only within the sector and among users sensitive to environmental issues</span><span>The cost of certification is proportional to the product's production volume</span></div></div>
<div class="fcol"><h5>Eco-rating (Walmart)</h5><div class="fcard"><b>Questionnaire: 15 questions</b><span>Aimed at companies</span><span>The 4 points: Energy and Climate · Material Efficiency · Natural Resources · People and Community</span></div><div class="fcard"><b>Aims</b><span>Creation of an eco-database on companies</span><span>Updating and innovating sales and production systems</span><span>Informing users about the environmental impact of companies</span></div></div>
<figcaption>Three ways companies communicate environmental quality.</figcaption></figure>'''
    labels = '''<figure class="labels">
<div class="lcol force"><h5>In force</h5><div class="fcard"><img class="lg" src="img/p104_815.webp" alt="Nordic Swan Ecolabel"><b>Nordic Swan</b><span>Nordic ecolabelling programme; covers the Scandinavian countries and Iceland</span><span>CE certification required · annual fee proportional to sales</span>
<span><i>Requirements</i>: description of the flow chart; suppliers specified; recycling programme declared; wood and wood products must be certified (FSC or equivalent), but this is not required for plastics and metals; heavy metals must be below set values or absent; phthalates, BPA and other mutagens must be absent; fragrances are banned</span></div></div>
<div class="lcol dev"><h5>In development</h5><div class="fcard"><b>Canada · Ecologo</b></div><div class="fcard"><img class="lg" src="img/p104_811.webp" alt="Australian Environmental Choice label"><b>Australian Environmental Choice</b></div></div>
<div class="lcol none"><h5>No information received</h5><div class="fcard"><img class="lg" src="img/p104_817.webp" alt="Taiwan Green Mark"><b>Taiwan · Green Mark</b></div><div class="fcard"><img class="lg" src="img/p104_816.webp" alt="Czech eco-label"><b>Czech Republic · Eco-label</b></div><div class="fcard"><img class="lg" src="img/p104_822.webp" alt="Hong Kong Green Label"><b>Hong Kong · Green Label</b></div></div>
<div class="lcol sec"><h5>Worth mentioning: applicable to toys but belonging to other product categories</h5><div class="fcard"><img class="lg" src="img/p104_819.webp" alt="GOTS label"><b>Global Organic Textile Standard</b><span>Certifies that organic-fibre fabrics such as cotton are produced without GMOs or pesticides, respecting workers, the soil and much more.</span></div><div class="fcard"><b>Forest Stewardship Council</b><span>Certifies that paper and wood come from reprocessing and from certified forests with controlled felling</span></div>
<p class="k">The number of eco-labels today is extremely high: hard to remember, hard to understand, ignored by consumers because they know little about them.</p></div>
<figcaption>Eco-labels for toys in 2010, by status. See the update notes for what has changed.</figcaption></figure>'''
    return f'''
<section class="chapter c-sky" id="quality"><div class="wrap"><h2>Quality</h2><p class="lede">Play, visible, safety and environmental quality, and how certificates and labels try to communicate them.</p></div></section>
<section class="band"><div class="wrap">
<div class="cols"><div>{quote(97,'"We spent hours')}<p class="src">Pasquale, father of a 10-year-old girl. Interview of 08-04-2010.</p><h4>The analysis</h4>{p(97,"<i>Play </i>and")}</div><div><h4>Play</h4>{p(97,"The simplest and most effective")}<h4>Visible</h4>{p(97,"It can be divided")}</div></div>{q4}</div></section>
<section class="band alt" id="safety"><div class="wrap"><h3>Safety of the toy</h3>
<div class="cols"><div>{quote(99,'"At present I can say')}<p class="src">Natale Consanni, Director General of the Istituto Italiano Sicurezza dei Giocattoli, interview for Toy Store, Jan/Feb 2009, pp. 20–22.</p><h4>Certificates</h4>{p(99,"There are two main")}</div><div>{p(99,"In Italy, certification")}{p(99,"This gives rise")}</div></div>{cert}</div></section>
<section class="band" id="environmental"><div class="wrap"><h3>Environmental quality</h3>
<div class="cols"><div>{quote(101,'"Walmart Stores')}{p(101,"Companies work in three")}<h4>Brand (not certified)</h4>{p(101,"Linked mainly to")}</div><div><h4>Eco-label (certified)</h4>{p(101,"Companies that choose")}<h4>Eco-rating (certified)</h4>{p(101,"Eco-rating is an initiative")}</div></div>{env}
{note("*1 walmartstores.com/pressroom/news/9280.aspx", "*2 “Walmart embroiled in child labour scandal”, Irish Independent, 2-11-2009, by Stephen Foley", "*3 “At Wal-Mart, Labeling to Reflect Green Intent”, New York Times, 15-07-2009, by Stephanie Rosenbloom")}</div></section>
<section class="band alt" id="ecolabels"><div class="wrap"><h3>Eco-labels</h3>
<div class="cols"><div>{quote(103,'"Some ecolabels')}{p(103,"Eco-labels are a fundamental")}</div><div><h4>Primary or toy-specific</h4>{p(103,"Organisations have responded")}</div></div>{labels}
{note(T(103,"*1"),"*2 www.ecolabelling.org",T(103,"*3"),T(103,"*4"))}</div></section>'''


# ---------------------------------------------------------------- chapter: meta-design
NEEDS = [
    ('Donatability', 'explicit', 'Keep the product in circulation until it is completely broken', 'Provide for use in school settings',
     ['Give the product a neutral look to leave room for interpretation', 'Adaptable to different play purposes', 'Transformation into a construction system']),
    ('Integration', 'explicit', 'Extend the life of the packaging', 'The packaging becomes an active part of play',
     ['Becomes an obstacle/ramp on the track', 'Tool for customising the product']),
    ('Manipulation', 'explicit', 'Teach respect for products and repair to extend their life', 'Repair objects before they are disposed of',
     ['The product takes itself apart at each use and must be reassembled to play', 'Combine the components correctly in order to use it', 'It works only after the components have been adjusted']),
    ('Localisation', 'explicit', 'Reduce the distance between those involved in production and distribution', 'Sourcing resources in the same place as production and distribution',
     ['Use secondary raw material from the geographical area concerned and with the highest recycling rate', 'Raw materials, dyes, additives and mechanical components not made in-house must come from the geographical area concerned']),
    ('Assessment', 'explicit', 'Enable users to make informed purchases', "Buy with awareness of the product's real quality",
     ['Objective demonstration of the gestures the product calls for', 'Testing methods through the packaging']),
    ('Flexibility', 'explicit', 'Encourage passing on between different types of users', 'Offer various ways to play',
     ['If partly broken, the remaining components become another toy', 'Both a vehicle and a construction system']),
    ('Compliance', 'explicit', 'Use of materials and energy supply that meet eco-sustainability criteria', 'Use of eco-sustainable energy and materials',
     ['Powered by mechanical winding or by the elements: water, wind...', 'Use of certified materials', 'If using secondary raw material, choose the one with the highest recycling rate']),
    ('Independence', 'explicit', 'Independent, modular components for easier disposal and product variants', 'Components independent of the product',
     ['Modular, interlocking, stand-alone components', 'Use of simple joints to make disassembly easier']),
    ('Understandability', 'explicit', 'Strengthen information on eco-sustainability and safety', 'Make materials and disposal methods understandable',
     ['Disposal method shown on each component', 'Packaging carries a qualitative information table listing the materials used and disposal methods']),
    ('Reprocessability', 'implicit', 'Ease of disposal', 'Help users dispose of the product correctly',
     ["Use raw materials that match the types recycled in the product's destination area", 'Cardboard (FSC) only', 'Minimise the material used', 'Minimise surface treatments']),
    ('Safety', 'implicit', "Ensure the child's safety and health", "Ensure the child's safety and security",
     ['There must be no materials that could put the child at risk; for specific performance requirements refer to the EN 71 standard, and for additives, heavy metals and fragrances follow the SWAN standards.',
      'There must be no elements that could put the child at risk; for specific performance requirements refer to the EN 71 standard.',
      'Identify and eliminate weak points prone to breaking that could put the child at risk']),
]


def ch_meta():
    sel = '''<figure class="funnel">
<div class="fr"><div class="fcard"><b>Children 6–8 years</b><span>Characteristics considered: concentration · intuition · advanced logic</span></div>
<div class="fcard"><b>Play</b><span>Activity · Manipulation</span></div>
<div class="fcard"><b>Toy</b><span>Vehicles · Construction</span></div></div>
<div class="fout">The buildable vehicle</div>
<figcaption>From the target group to the product type.</figcaption></figure>'''
    rows = ''
    for n, kind, need, req, perf in NEEDS:
        rows += f'<article class="need {kind}"><h5>{n}<span class="tag">{"Explicit need" if kind=="explicit" else "Implicit need"}</span></h5><p class="k">{esc(need)}</p><div class="rq"><b>Requirement</b><span>{esc(req)}</span></div><div class="rq"><b>Performance</b>{ul(perf)}</div></article>'
    cycle = cyc([
        ('Acquisition', '<p>Quality label. The packaging allows a preliminary trial of the product to assess its quality.</p>'),
        ('Interaction with the child', '<p>Vehicle powered by manual mechanical winding. The packaging becomes a launch ramp. When launched from the ramp, it comes apart and must be rebuilt to play again: it teaches repair. With the mechanical component removed, the construction system remains.</p>'),
        ("Parent's role", '<p>Disposal: the mechanical part is fully disassemblable and reprocessable, compatible with the recycling systems in the area; the same applies to the non-mechanical parts. Donation: once the mechanical component is disposed of, the rest can be donated to a school as a construction system.</p>'),
        ('Reprocessing', '<p>The construction system is single-material and suited to the disposal systems in the area.</p>')])
    assess = [('packaging', ['FSC certified', 'Single-material', 'Becomes part of play', 'Recyclable']), ('life', ['Reprocessability', 'Gift']),
              ('modularity', ['Ease of disassembly', 'Modularity']), ('energy', ['Alternative energy', 'Materials compliant with SWAN certification']),
              ('flexibility', ['Multiform', 'Multi-play']), ('origin', ['Local sourcing of resources, production and distribution']),
              ('education', ['Teaches repair and recovery'])]
    ah = ''.join(f'<div class="fac f-{k} ok">{ico(k,"ico big")}<h4>{FN[k]}</h4>{ul(v,"ticks")}</div>' for k, v in assess)
    return f'''
<section class="chapter c-sun" id="meta"><div class="wrap"><h2>Meta-design assessment</h2><p class="lede">A toy for children aged 6 to 8: the multi-play buildable vehicle.</p></div></section>
<section class="band"><div class="wrap cols">
<div><h3>Identification: context and product</h3><h4>Process</h4>{p(107,"Our target group")}<h4>The buildable vehicle</h4>{p(107,"It combines activity")}</div><div>{sel}</div></div></section>
<section class="band alt" id="needs"><div class="wrap"><h3>Needs system: definition of requirements and performance</h3>
<div class="cols"><div><h4>Explicit and implicit needs</h4>{p(109,"The needs are defined")}</div><div><h4>Requirements and performance</h4>{p(109,"At this point we define")}</div></div>
<div class="needs">{rows}</div></div></section>
<section class="band" id="concept"><div class="wrap"><h3>Concept: multi-play buildable vehicle</h3>
<div class="cols"><div><h4>Interaction with the child</h4>{p(115,"With the product's performance")}<h4>Acquisition</h4>{p(115,"When buying, parents")}</div><div><div class="mini-art">{HERO_SVG.replace('class="hero-art"','class="concept-art"')}</div><h4>The parent's role</h4>{p(115,"If the mechanical part")}</div></div>
{cycle}</div></section>
<section class="band alt" id="assessment"><div class="wrap"><h3>Assessment</h3><div class="narrow">{p(117,"Assessing the toy against")}</div><div class="facs">{ah}</div>
{note("* The term certifiable is used because environmental certification takes place after the product has been produced")}</div></section>'''


def ch_appendix():
    M = [('Totter Tower', 'p121_980.webp', 'www.hape-international.ca', '+3', 'Made in China', 'Bamboo - Longevity', None),
         ('Bilibo', 'p121_979.webp', 'www.bilibo.com', '+2', 'Made in China', 'HD polyethylene - High play flexibility', 'Alex Hochstrasser'),
         ('Dolphin', 'p121_981.webp', 'www.everearthglobal.com', '+5', 'Made in China', 'TPU thermoplastic polyurethane', None),
         ('Piperoid', 'p122_985.webp', 'www.piperoid.jp', '+8', 'Made in Japan', 'Interlocking paper tubes - Highly flexible', None),
         ('Bioloid', 'p122_984.webp', 'www.bioloid.it', '+9', None, 'Interchangeable components', None),
         ('Training bike', 'p122_986.webp', 'www.ecoboo.co.uk', '+3', 'Made in China', 'Bamboo - fast-renewable raw material', None)]
    cards = ''
    for n, im, url, age, made, why, des in M:
        meta = ' · '.join(x for x in [age, made, ('Designer ' + des) if des else None] if x)
        cards += f'<article class="men"><img src="img/{im}" alt="{n}"><h4>{n}</h4><p class="why">{esc(why)}</p><p class="k">{esc(meta)}</p><p class="k">{esc(url)}</p></article>'
    return f'''<section class="band" id="appendix"><div class="wrap"><h2 class="aph">Appendix: toys worth mentioning</h2><div class="mens">{cards}</div></div></section>'''


NAV = [
    ('toy', 'What a toy is', [('#intro', 'Introduction'), ('#classification', 'Definition and classification'), ('#self', 'Self-made toys'), ('#types', 'Thirteen toy types'), ('#factors', 'Seven eco-sustainability factors')]),
    ('children', 'Children and stages of development', [('#play-types', 'Play types'), ('#age-0-2', '0–2 years: sensorimotor stage'), ('#age-2-7', '2–7 years: pre-operational stage'), ('#age-7-12', '7–12 years: concrete operations'), ('#child-relationship', 'How children relate to toys')]),
    ('relationship', 'Who buys and discards toys', [('#actors', 'Actors overview'), ('#distributors', 'Distributors'), ('#parents', 'Parents'), ('#teachers', 'Teachers and school')]),
    ('quality', 'Quality, safety and labels', [('#quality-types', 'Four kinds of quality'), ('#safety', 'Safety certificates'), ('#environmental', 'Environmental claims'), ('#ecolabels', 'Eco-labels')]),
    ('analysis', '26 toys analysed', [('#overview', 'Overview table')] + [(f'#cat-{slug(c)}', title_case(c)) for c in CATS_ORDER]),
    ('meta', 'Designing the buildable vehicle', [('#identification', 'Target group and product'), ('#needs', 'Needs and requirements'), ('#concept', 'Concept'), ('#assessment', 'Assessment')]),
    ('appendix', 'Toys worth mentioning', [('#appendix', 'Totter Tower, Bilibo, Dolphin, Piperoid, Bioloid, Training bike')]),
    ('updates', 'What changed since 2010', [('#updates', 'Twelve notes on laws, labels, figures and companies')]),
]


def nav_html():
    li = ''
    for k, t, ss in NAV:
        sub = ''.join(f'<li><a href="{h}">{esc(x)}</a></li>' for h, x in ss if h != f'#{k}')
        li += f'<li class="chap" data-ch="{k}"><a class="ch" href="#{k}" data-ch="{k}">{esc(t)}</a>' + (f'<ul>{sub}</ul>' if sub else '') + '</li>'
    return f'''<nav class="side" aria-label="Contents"><div class="navbar"><button type="button" class="tog" aria-expanded="false" aria-controls="toclist">Contents</button><span class="here"></span></div>
<div class="toclist" id="toclist"><a class="home" href="#top">The eco-sustainability of toys</a><ol>{li}</ol></div></nav>'''


exec(open('build/v2.py').read())
CSS_HEAD = open('build/head.css').read()
CSS_BODY = open('build/body.css').read()
JS = open('build/page.js').read()

out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The eco-sustainability of toys</title>
<meta name="claude:search" content="A redesigned web edition of a bachelor's thesis in industrial design on the eco-sustainability of toys. Readers browse an analysis of 26 toys against seven eco-design factors, redrawn diagrams on how distributors, parents, children and schools get and discard toys, and notes on what has changed since 2010. Warm, playful look with sunny yellow, teal and coral, like an illustrated report or design portfolio.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600&family=Nunito:ital,wght@0,400;0,600;0,800;1,400&display=swap" rel="stylesheet">
<style>
{CSS_HEAD}
</style>
</head>
<body>
{SPRITE}
{nav_html()}
<div class="main">
<header class="hero" id="top"><div class="wrap hero-in">
<div class="hero-tx">
<h1>The eco-sustainability of toys</h1>
<p class="sub">Meta-design analysis and assessment</p>
<p class="sum">Most toys sold as “eco” in 2010 were judged on their material alone. This thesis looks at a toy's whole life, from design to disposal, analyses 26 toys and the people around them, and ends with a concept: a wind-up vehicle that leaps off its own cardboard box, falls apart and must be rebuilt to play again.</p>
<p class="author">Franco Donati</p>
</div>
<div class="hero-pic">{HERO_SVG}</div>
</div></header>

<style>{CSS_BODY}</style>
<section class="disc"><div class="wrap"><p><b>Please note.</b> This thesis was researched and written in 2009–2010. Most of the information in it, including regulations, standards, statistics, companies, products, prices and websites, dates from that time and should be updated before it is relied on. Known changes are listed in <a href="#updates">What has changed since 2010</a> at the end.</p></div></section>
{ch_toy()}
{ch_children()}
{ch_relationship()}
{ch_quality()}
{ch_analysis()}
{ch_meta()}
{ch_appendix()}
<section class="band upd-band" id="updates"><div class="wrap">
<div class="upd-head"><h2>What has changed since 2010</h2><p>The thesis text above is unchanged. These notes flag facts, rules and examples that are out of date, with sources. Checked December 2026.</p></div>
<div class="upds">{updates()}</div>
</div></section>
<footer class="foot"><div class="wrap"><p><b>The eco-sustainability of toys: meta-design analysis and assessment.</b> Franco Donati.</p><p class="cred">Bachelor's thesis in Industrial Design, Politecnico di Torino, academic year 2009–2010. Supervisor: Paolo Tamborrini.</p><p>English translation of the original Italian edition, redesigned as a web page. Product photos come from the original thesis; prices, websites and product status are as found in 2010.</p></div></footer>
</div>
<script>
for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}
{JS}
</script>
</body>
</html>'''
open('index.html', 'w').write(out)
print('ok', len(out) // 1024, 'KB')
