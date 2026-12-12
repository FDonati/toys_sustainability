import re, json, math
pages={}
cur=None
for line in open('en_pages.txt'):
    line=line.rstrip('\n')
    m=re.match(r'## p(\d+)',line)
    if m: cur=int(m.group(1)); pages[cur]=[]; continue
    m=re.match(r'(\w+)@(\d+),(\d+): (.*)',line)
    if m and cur: pages[cur].append({'r':m.group(1),'x':int(m.group(2)),'y':int(m.group(3)),'t':m.group(4)})
json.dump(pages,open('build/pages.json','w'),ensure_ascii=False)
imgs=json.load(open('images.json'))
LOGOS={'p027_149.webp','p029_182.webp','p030_212.webp','p045_443.webp'}
SECT=[('life',-120,-70),('modularity',-70,-10),('energy',-10,40),('flexibility',40,100),('origin',100,140),('education',140,181),('packaging',-181,-120)]
def factor(dx,dy):
    a=math.degrees(math.atan2(dy,dx))
    for n,lo,hi in SECT:
        if lo<=a<hi: return n
    return 'education'
NEGMAP=[('not certified','energy'),('ink','energy'),('plastic is not stated','energy'),('type of plastic','energy'),
 ('Collection','life'),('reprocess','life'),('Waste','life'),('Fragility','life'),('Deteriorates','life'),('Exchange and gifting','life'),('Complex to dispose','life'),
 ('Made in','origin'),('Material returned','origin'),('Distribution','packaging'),('packaging','packaging'),('Pieces','modularity'),('disassemble','modularity'),('Many materials','energy'),('No environmental','energy'),('Connections','education'),('Hydrogen','energy'),('Disposal','life')]
def negfactor(t):
    for k,f in NEGMAP:
        if k.lower() in t.lower(): return f
    return 'life'
products=[]
for tp in range(23,48,2):
    cp=tp+1
    T=pages.get(tp,[]); C=pages.get(cp,[])
    cat=[e['t'] for e in T if e['r']=='H1']
    names=sorted([e for e in T if e['r']=='H2' and not e['t'].isdigit()],key=lambda e:e['y'])
    paras=sorted([e for e in T if e['r']=='P'],key=lambda e:e['y'])
    quotes=[e['t'] for e in T if e['r']=='Q']
    for k,nm in enumerate(names):
        y0=nm['y']; y1=names[k+1]['y'] if k+1<len(names) else 9999
        desc=[p['t'] for p in paras if y0<p['y']<y1]
        half=0 if k==0 else 1
        lo,hi=(0,400) if half==0 else (400,900)
        card=[e for e in C if lo<=e['y']<hi]
        title=[e['t'] for e in card if e['r']=='H3']
        meta=[e['t'] for e in card if e['r']=='L8' and e['x']<60]
        labels=[e for e in card if e['r']=='L8' and e['x']>=60]
        ph=[i for i in imgs if i['page']==cp and lo<= (i['bbox'][1]+i['bbox'][3])/2 <hi and i['file'] not in LOGOS]
        cx,cy=(287,227) if half==0 else (287,590)
        if ph:
            b=ph[0]['bbox']; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
        pos=[];neg=[]
        for e in labels:
            t=e['t']
            w=len(e['t'].split(' | ')[0])*4.2
            lx=e['x']+w/2; ly=e['y']+5
            if e['x']>=430: neg.append({'f':negfactor(t.replace(' | ',' ')),'t':t})
            else: pos.append({'f':factor(lx-cx,ly-cy),'t':t})
        extra=[i['file'] for i in imgs if i['page']==tp and y0-60< (i['bbox'][1]+i['bbox'][3])/2 <y1 and i['file'] not in LOGOS]
        products.append({'cat':cat[0] if cat else '','name':title[0] if title else nm['t'],'h2':nm['t'],'desc':desc,'meta':meta,
            'pos':pos,'neg':neg,'img':ph[0]['file'] if ph else None,'extra':extra,'quote':quotes[0] if quotes else None,'tp':tp})
json.dump(products,open('build/products.json','w'),ensure_ascii=False,indent=1)
for p in products:
    print(f"\n## {p['cat']} / {p['name']} img={p['img']} extra={p['extra']}\n meta={p['meta']}")
    for e in p['pos']: print('  +',e['f'],'|',e['t'])
    for e in p['neg']: print('  -',e['f'],'|',e['t'])
