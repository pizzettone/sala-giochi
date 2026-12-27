"""Rigenera catalogo.json e index.html. Solo libreria standard: gira sul PC, nelle sessioni cloud e su GitHub.
- un file nuovo in giochi/ non ancora in catalogo viene aggiunto da solo leggendo titolo, gioco:categoria, gioco:orientamento e description
- un gioco in catalogo senza il suo file viene tolto
- v e c sono le impronte di gioco e copertina: l'app le usa per capire cosa scaricare"""
import hashlib, html, json, os, re, sys
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'catalogo.json')
D = json.load(open(C, encoding='utf-8')); cat = [c[0] for c in D['categorie']]
def impronta(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12] if os.path.exists(p) else ''
def meta(s, n):
    m = re.search(r'<meta\s+name="%s"\s+content="([^"]*)"' % re.escape(n), s, re.I); return html.unescape(m.group(1)).strip() if m else ''
noti = {g['id']: g for g in D['giochi']}
for f in sorted(os.listdir(os.path.join(R, 'giochi'))):
    id = f[:-5]
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*\.html', f): print('ATTENZIONE: nome non valido, saltato:', f); continue
    if id in noti: continue
    s = open(os.path.join(R, 'giochi', f), encoding='utf-8').read(20000); t = re.search(r'<title>(.*?)</title>', s, re.S | re.I)
    c = meta(s, 'gioco:categoria')
    if c not in cat: print('ATTENZIONE: categoria mancante o sconosciuta per', id, '-> passatempi'); c = 'passatempi'
    noti[id] = dict(id=id, titolo=html.unescape(t.group(1)).strip() if t else id, categoria=c, descrizione=meta(s, 'description'), orientamento=meta(s, 'gioco:orientamento') or 'auto')
    D['giochi'].append(noti[id]); print('aggiunto:', id, 'in', c)
D['giochi'] = [g for g in D['giochi'] if os.path.exists(os.path.join(R, 'giochi', g['id'] + '.html'))]
for g in D['giochi']:
    for k in ('titolo', 'descrizione'): g[k] = re.sub(r'\s+', ' ', g[k]).strip()
    if g['categoria'] not in cat: sys.exit('categoria sconosciuta: %s (%s)' % (g['categoria'], g['id']))
    g['v'] = impronta(os.path.join(R, 'giochi', g['id'] + '.html')); g['c'] = impronta(os.path.join(R, 'copertine', g['id'] + '.jpg'))
D['vetrina'] = [i for i in D['vetrina'] if any(g['id'] == i and g['c'] for g in D['giochi'])]
if not D['giochi']: sys.exit('nessun gioco')
def scrivi(p, t): open(p, 'w', encoding='utf-8', newline='\n').write(t)
scrivi(C, '{\n "categorie": %s,\n "vetrina": %s,\n "giochi": [\n  %s\n ]\n}\n' % (json.dumps(D['categorie'], ensure_ascii=False), json.dumps(D['vetrina']), ',\n  '.join(json.dumps(g, ensure_ascii=False) for g in D['giochi'])))
P = dict(categorie=D['categorie'], vetrina=D['vetrina'], giochi=[[g[k] for k in ('id', 'titolo', 'categoria', 'descrizione', 'v', 'c')] for g in D['giochi']])
scrivi(os.path.join(R, 'index.html'), open(os.path.join(R, 'strumenti', 'modello.html'), encoding='utf-8').read().replace('/*DATI*/null', json.dumps(P, ensure_ascii=False).replace('<', '\\u003c')))
print(len(D['giochi']), 'giochi')
