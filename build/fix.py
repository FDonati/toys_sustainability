import json, re
P=json.load(open('build/products.json'))
fix={
 ('RED WOOD GREEN CARDS','Type of ink not clearly stated'):('neg','energy'),
 ('JUMP ROPE','Made in California Distributed only in North America'):('pos','origin'),
 ('DREAMBALL','Waste that will never be reprocessed for lack of adequate collection systems'):('neg','life'),
 ('DREAMBALL','Recycling/Reuse Zero waste'):('pos','education'),
 ('PLAYMAIS','Deteriorates quickly'):('neg','life'),
 ('WINDMILL GENERATOR','Use of alternative energy'):('pos','education'),
 ('WINDMILL GENERATOR','Can be assembled with other products and salvaged objects'):('pos','flexibility'),
 ('WALKING ELEPHANT','Wood from spent rubber trees 1:1 replanting Soy-based adhesives'):('pos','energy'),
 ('PEAT','Made in China'):(None,None),
 ('DINO ADVENTURE RIG','Made in Canada, near the areas the material comes from'):('pos','origin'),
 ('H2GO','Complex to dispose of because of the various materials involved'):('neg','life'),
 ('H2GO','Exchange and gifting are discouraged by the monetary value of the product'):('neg','life'),
 ('CUBEBOT','Folds into a cube for easier storage'):('pos','packaging'),
}
def split(raw):
    parts=[x.strip() for x in raw.split(' | ')]
    if len(parts)>1 and all(x[:1].isupper() or x[:1].isdigit() for x in parts) and all(len(x.split())<=4 for x in parts):
        return parts
    return [' '.join(parts)]
for p in P:
    p['name']=p['name'].replace(' | ',' ')
    allit=[('pos',e) for e in p['pos']]+[('neg',e) for e in p['neg']]
    p['pos']=[];p['neg']=[]
    for kind,e in allit:
        joined=e['t'].replace(' | ',' ')
        f=e['f']
        if (p['name'],joined) in fix:
            kind,f=fix[(p['name'],joined)]
            if kind is None: continue
        for t in split(e['t']):
            p[kind].append({'f':f,'t':t})
    meta=p['meta']; m={'url':None,'age':None,'price':None,'made':None,'designer':None,'profile':False,'notes':[]}
    for x in meta:
        parts=[s.strip() for s in x.split(' | ')]
        if x.startswith(('www','http')): m['url']=x
        elif x.upper().startswith('DESIGNER'): m['designer']=parts[1] if len(parts)>1 else ''
        elif x.startswith('PRODUCT PROFILE'): m['profile']=True
        elif x.startswith('Made in'): m['made']=x
        elif x[0] in '+0' or 'months' in x:
            m['age']=parts[0]
            if parts[1:]: m['price']=' · '.join(parts[1:])
        elif any(c in x for c in '$£€'): m['price']=(m['price']+' · ' if m['price'] else '')+x.replace(' | ',' · ')
        else: m['notes'].append(x.replace(' | ',' '))
    for n in list(m['notes']):
        if n.startswith(('Creating imaginary','Products can')):
            p['pos'].append({'f':'education','t':n}); m['notes'].remove(n)
    p['m']=m
json.dump(P,open('build/products.json','w'),ensure_ascii=False,indent=1)
print(sum(len(p['pos']) for p in P), sum(len(p['neg']) for p in P))
for p in P[:3]: print(p['name'],[e['t'] for e in p['pos']])
