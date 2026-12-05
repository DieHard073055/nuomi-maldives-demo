import json, re, sys
cat = json.load(open(sys.argv[1])); imgs = json.load(open(sys.argv[2])); out = sys.argv[3]
SMALL = {'and','with','for','of','the','a','in','to','or'}
ACR = {'led':'LED','sus304':'SUS304','3d':'3D','oya':'OYA','m1':'M1','3p':'3P'}
def tcase(s):
    s = re.sub(r'[（(]\s*HIGH CLASS GR\w*\s*[)）]?', '', s, flags=re.I)
    s = s.replace('（','(').replace('）',')').strip(' ,')
    ws = re.split(r'(\s+)', s.lower()); r=[]
    for i,w in enumerate(ws):
        if w.isspace(): r.append(w); continue
        k=w.strip('(),')
        if k in ACR: w=w.replace(k,ACR[k])
        elif i>0 and k in SMALL: pass
        else: w = re.sub(r'^([(\']?)(\w)', lambda m:m.group(1)+m.group(2).upper(), w)
        r.append(w)
    return re.sub(r'\s+',' ',''.join(r)).strip()
TITLE = {
 'aluminium-concealed-dual-handle-for-base-cabinet':'Concealed Dual Handle with Light, Base Cabinet','aluminium-concealed-handle':'Concealed Handle with Light, Base Cabinet',
 'stainless-steel-hanging-rack-set-a':'Stainless Steel Hanging Rack Set A','encanto-double-layer-cutlery-tray-mulity-functiona':'Encanto Double-layer Cutlery Basket',
 'led-silicone-light-strip-led-temperature-adjustabl':'LED Silicone Light Strip, Tunable','double-control-of-door-sensor-switch3p':'Double-control Door Sensor Switch',
 'ralphie-series-360-rotatable-multi-layer-shoes-rac':'Ralphie 360° Rotating Shoe Rack, 6 Tiers','ralphie-series-high-rotatable-multifunctional-shel':'Ralphie High Rotating Multifunctional Shelf',
 'ralphie-series-soft-close-top-install-trousers-rac':'Ralphie Top-install Soft-close Trousers Rack','ralphie-series-soft-closing-decorations-shelf-high':'Ralphie Soft-closing Decorations Shelf',
 'wingless-hinge-fast-mounted':'Wingless Hinge, Fast-mounted','three-section-force-hinges-for-aluminum-frame':'Three-section Force Hinge for Aluminium Frame',
 'carlow-series-kitchen-sink-2':'Carlow Kitchen Sink, Single Bowl','carlow-series-kitchen-sink-1':'Carlow Kitchen Sink, Large','carlow-series-kitchen-sink':'Carlow Kitchen Sink, Double Bowl',
 'intelligent-door-lockm1':'Smart Door Lock M1','intelligent-door-lock':'Smart Door Lock M9',
 'encanto-180-turntable-shelf':'Encanto 180° Two-tier Turntable Basket','three-side-pull-out-basket':'Dawn Three-side Pull-out Basket',
 'champagn-e-rose-kitchen-pantry-roll-out-5-tiers':'Champagne Rose Pantry Roll-out, 5 Tiers','eancanto-mini-pantry-roll-out':'Encanto Mini Pantry Roll-out',
 'encanto-iner-pullout-basket-for-cutlery':'Encanto Inner Pull-out Basket for Cutlery','encanto-side-basket-attched-door-under-sink':'Encanto Under-sink Door Basket',
 'encanto-double-layer-cutlery-tray-mulity-functiona':'Encanto Double-layer Cutlery Basket','youth-high-end-trinodal-ball-bearing-rebounding-1':'Youth Trinodal Ball-bearing Slide, Rebound',
 'youth-high-end-trinodal-ball-bearing-rebounding':'Youth Trinodal Ball-bearing Slide, Black','furniture-motion-hardware-oya-drawer-box-brilliant':'OYA Drawer Box, Brilliant White',
 'furniture-motion-hardware-oya-drawer-box-with-squa':'OYA Drawer Box with Square Rod','concealed-slide-concealed-synchronous-damping-slid':'Concealed Synchronous Damping Slide',
 'concealed-synchronous-damping-slidewith-handle-pus':'Concealed Damping Slide, Push-open','built-in-light-barflanged-lampshadecolor-temperatu':'Built-in Light Bar, Flanged',
 'built-in-ultranarrow-light-bar-3000k-6000k-8-10-on':'Built-in Ultra-narrow Light Bar','led-silicone-light-strip-led-temperature-adjustabl':'LED Silicone Light Strip, Tunable',
 'ultra-thin-constant-voltage-power-source-with-smar':'Ultra-thin Power Source with Smart Control','surface-mounted-rearing-lighting-upwards-and-downw':'Surface-mounted Up and Down Light',
 'cabinet-baseboard-with-lightng':'Cabinet Baseboard with Lighting','kitchen-dustbin-1':'Kitchen Dustbin, Double','kitchen-sink-sus304-sink':'SUS304 Kitchen Sink',
 'wardrobe-hardware-touch-screen-smart-code-case':'Touch-screen Smart Code Case','hera-wardrobe-electric-cloth-care-machine':'Hera Electric Cloth-care Machine',
 'ralphie-series-360-rotatable-multi-layer-shoes-rac':'Ralphie 360° Rotating Shoe Rack, 6 Tiers','violet-360-rotatable-multi-tier-shoes-rack':'Violet 360° Rotating Shoe Rack',
 'multifunctional-basket-with-cutlery-tray':'Multifunctional Basket with Cutlery Tray, Deep','horus-multifunctional-two-layers-basket':'Horus Two-layer Multifunctional Basket',
 'pantry-roll-out-4-tiers':'Amethyst Pantry Roll-out, 4 Tiers','wireless-door-control-hand-sweep-sensor-switch':'Wireless Door and Hand-sweep Sensor',
 'rebound-open':'Rebound Push Latch','encanto-series-aircraft-carrier-cabin':'Encanto Aircraft Carrier Tall Unit',
}
SERIES = ['Encanto','Amethyst','Dawn','Champagne Rose','Hanging','Violet','Ralphie','OYA','Hera','Horus','Carlow','Youth']
def series(p,t):
    for x in SERIES:
        if x.lower() in t.lower(): return x
    s=(t+' '+p['maldives']['product_type']+' '+' '.join(p['maldives']['collections'])).lower().replace('voilet','violet').replace('dwan','dawn').replace('champagn','champagne').replace('champagnee','champagne')
    for x in SERIES:
        if x.lower() in s: return x
    if 'hanging' in s: return 'Hanging'
    return None
def dept_type(p,t):
    c=set(p['maldives']['collections']); tl=t.lower()
    if 'lock' in tl: return 'doors','Smart locks'
    if 'glass door' in tl: return 'doors','Glass-frame doors'
    if re.search(r'slide',tl): return 'hardware','Drawer slides'
    if 'handle' in tl and 'cupboard' not in tl: return 'doors','Handles'
    if 'lighting-system' in c or re.search(r'light|led|spotlight|sensor|power source|switch|extension wire',tl): return 'lighting','LED and controls'
    if re.search(r'hinge',tl): return 'hardware','Hinges'
    if re.search(r'slide',tl): return 'hardware','Drawer slides'
    if 'oya' in tl: return 'hardware','Drawer systems'
    if 'rebound' in tl or 'latch' in tl: return 'hardware','Push latches'
    if re.search(r'balcony|ironing',tl): return 'wardrobe','Laundry and balcony'
    if 'hera' in tl: return 'wardrobe','Cloth care'
    if c & {'voilet-wardrobe','wardrrobe-storage','wardrobe-hardware'} or re.search(r'trouser|shoe|hanger|mirror|tie rack|wardrobe|rattan|decorations',tl): return 'wardrobe','Wardrobe fittings'
    if 'sink' in tl: return 'kitchen','Sinks and faucets'
    if 'faucet' in tl: return 'kitchen','Sinks and faucets'
    if 'dustbin' in tl: return 'kitchen','Bins'
    if re.search(r'corner',tl): return 'kitchen','Corner units'
    if re.search(r'pantry|tall unit|tiers|aircraft',tl): return 'kitchen','Pantry roll-outs'
    if 'lifter' in tl: return 'kitchen','Lifters'
    if 'hanging' in tl or 'shelf' in tl: return 'kitchen','Wall and shelf'
    return 'kitchen','Pull-out baskets'
def widths(p,vars_,dt):
    desc=p['maldives']['description_text']
    res=[]
    for v in vars_:
        m=re.search(r'(\d{3})\s*mm',v['title'],re.I); res.append(int(m.group(1)) if m else None)
    if all(x is None for x in res):
        lines=[int(x) for x in re.findall(r'\)\s*(\d{3})\s*mm',desc)]
        if len(lines)==len(vars_): res=lines
    if all(x is None for x in res) and dt[1] in ('Pull-out baskets','Lifters') and len(vars_)>1:
        g=[]
        for v in vars_:
            m=re.match(r'\d{3}(\d)\d{3}',v['model_code'] or '')
            g.append(int(m.group(1))*100 if m and m.group(1) in '456789' else None)
        if None not in g and len(set(g))==len(g): res=g
    return res
def clean_desc(p):
    n=p.get('nuomihome'); conf=p['match']['confidence']
    if n and conf in ('high','medium'):
        pts=[re.sub(r'^\d+\s*[:：.、]\s*','',x).strip() for x in n['short_description_text'].split('\n') if x.strip()]
        lead=(n['description_text'] or '').split('\n')[0].strip()
        return lead, [x for x in pts if len(x)>8][:6]
    t=p['maldives']['description_text']
    ls=[x.strip() for x in t.split('\n') if x.strip() and not re.search(r'\d+\s*\*|specification|^\(?\d',x,re.I)]
    ls=[x for x in ls if x.lower()!=p['maldives']['title'].lower()]
    return (ls[0] if ls else ''), ls[1:5]
prods=[]
for p in cat:
    m=p['maldives']; key=m['handle']
    t=next((v for k,v in TITLE.items() if key==k or (len(k)>=50 and key.startswith(k))), None) or tcase(m['title'])
    dt=dept_type(p,t); s=series(p,t)
    vs=[v for v in m['variants']]
    W=widths(p,vs,dt)
    var=[]
    for v,w in zip(vs,W):
        price=float(v['price_mvr'] or 0)
        lab=v['title'] if v['title']!='Default Title' else (v['model_code'] or 'Standard')
        lab=re.sub(r'\s*\(?\d{3}\s*mm\)?','',lab).strip(' -/') or lab
        finish=None
        mm=re.match(r'(Champagne gold|Champayne gold|Grey|Gray)\s*/\s*(.*)',lab,re.I)
        if mm: finish='Champagne gold' if 'cham' in mm.group(1).lower() else 'Grey'; lab=mm.group(2)
        var.append({'code':lab,'w':w,'finish':finish,'price':price,'avail':bool(v['available']) and price>0})
    dims=[{'w':x['w'],'d':x['d'],'h':x['h']} for x in p['dimensions_mm']]
    lead,pts=clean_desc(p)
    im=imgs.get(p['key'],[])
    prods.append({'h':key,'t':t,'dept':dt[0],'type':dt[1],'series':s,'v':var,'dims':dims,'lead':lead,'pts':pts,
                  'img':[x['src'] for x in im],'imgFrom':[x['from'] for x in im],'conf':p['match']['confidence']})
json.dump(prods,open(out,'w'),ensure_ascii=False,separators=(',',':'))
import collections
print(len(prods), collections.Counter(x['dept'] for x in prods), collections.Counter(x['type'] for x in prods))
print(sum(1 for x in prods if any(v['w'] for v in x['v'])),'with widths')
