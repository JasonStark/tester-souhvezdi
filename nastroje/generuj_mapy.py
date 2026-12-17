"""Generuje mapky souhvězdí (SVG bez popisků).
Hvězdy: d3-celestial (BSD, (c) Olaf Frohn), https://github.com/ofrohn/d3-celestial/tree/master/data
        soubory stars.6.json (kreslené hvězdy) a stars.8.json (poloha hvězd ve spojnicích).
Spojnice: Stellarium, kultura "modern" (CC BY-SA 4.0),
        https://github.com/Stellarium/stellarium/blob/master/skycultures/modern/index.json
        (stejné obrazce, jaké ukazuje Stellarium).
Použití: python3 generuj_mapy.py <slozka_s_daty> <souhvezdi.json> <vystupni_slozka>
         (slozka_s_daty obsahuje stars.6.json, stars.8.json a index.json ze Stellaria)
"""
import json, math, sys, os

data_dir, souhvezdi_path, out_dir = sys.argv[1:4]
stars = json.load(open(os.path.join(data_dir, 'stars.6.json')))['features']
hip = {f['id']: f['geometry']['coordinates'] for f in json.load(open(os.path.join(data_dir, 'stars.8.json')))['features']}
stel = json.load(open(os.path.join(data_dir, 'index.json')))['constellations']
lines = {c['id'].split()[-1]: [[hip[h] for h in l] for l in c['lines']] for c in stel}
items = json.load(open(souhvezdi_path))['souhvezdi']

def vec(ra, de):
    ra, de = math.radians(ra), math.radians(de)
    return (math.cos(de)*math.cos(ra), math.cos(de)*math.sin(ra), math.sin(de))

def gnomonic(ra, de, ra0, de0):
    ra, de, ra0, de0 = map(math.radians, (ra, de, ra0, de0))
    c = math.sin(de0)*math.sin(de) + math.cos(de0)*math.cos(de)*math.cos(ra-ra0)
    if c <= -0.3: return None
    k = 2/(1+c)  # stereografická projekce: tvary zůstávají věrné i u velkých souhvězdí
    x = k*math.cos(de)*math.sin(ra-ra0)
    y = k*(math.cos(de0)*math.sin(de) - math.sin(de0)*math.cos(de)*math.cos(ra-ra0))
    return (-x, -y)  # východ vlevo (pohled na oblohu), sever nahoru (SVG y dolů)

W = 600
for it in items:
    abbr = it['zkratka']
    segs = lines[abbr]
    pts = [p for s in segs for p in s]
    v = [sum(c) for c in zip(*[vec(*p) for p in pts])]
    n = math.sqrt(sum(c*c for c in v))
    ra0 = math.degrees(math.atan2(v[1], v[0])); de0 = math.degrees(math.asin(v[2]/n))
    proj = [gnomonic(p[0], p[1], ra0, de0) for p in pts]
    ext = max(max(abs(p[0]), abs(p[1])) for p in proj)
    half = max(ext * 1.3, 2*math.tan(math.radians(14)/2))  # pole aspoň ~28°
    mag_limit = 5.2 if half < 0.5 else 4.6
    scale = (W/2) / half
    def xy(p):
        q = gnomonic(p[0], p[1], ra0, de0)
        if q is None: return None
        x, y = W/2 + q[0]*scale, W/2 + q[1]*scale
        if -5 <= x <= W+5 and -5 <= y <= W+5: return (round(x, 1), round(y, 1))
        return None
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}">',
           f'<rect width="{W}" height="{W}" fill="#0b0d24"/>']
    for s in segs:
        ps = [xy(p) for p in s]
        if all(ps):
            out.append('<polyline points="' + ' '.join(f'{x},{y}' for x, y in ps) + '" fill="none" stroke="#7fb6e8" stroke-opacity=".75" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    for p in pts:  # každý vrchol spojnice dostane tečku, i když je hvězda slabá (např. Mira)
        q = xy(p)
        if q: out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="1.6" fill="#fff"/>')
    for f in sorted(stars, key=lambda f: -f['properties']['mag']):
        m = f['properties']['mag']
        if m > mag_limit: continue
        q = xy(f['geometry']['coordinates'])
        if not q: continue
        r = max(1.3, 6.8 - 1.1*m)
        out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="{r:.1f}" fill="#fff"/>')
    out.append('</svg>')
    open(os.path.join(out_dir, it['id'] + '.svg'), 'w').write('\n'.join(out))
    print(it['id'], abbr, round(ra0, 1), round(de0, 1), f'pole {4*math.degrees(math.atan(half/2)):.0f}°')
