"""Freno de la multiplicación: que sean N videos DISTINTOS y no el mismo con otro título.
uso: revisar_tanda.py <carpeta de trabajo>   (antes de pedir voz y otra vez después de renderizar) · código 1 = hay fallas"""
import itertools,json,os,re,sys
from comun import tanda,trabajo
trabajo();T=tanda()
mal=[];ojo=[];pal=lambda s: re.findall(r'[\wáéíóúñü]+',s.replace('*',''))
def usos(k):
    """[(fuente, desde, hasta)] en segundos de la toma original; imágenes cuentan los segundos en pantalla"""
    P=T[k]['plan'];f=f'finales/{k}.json';c=json.load(open(f))['cortes'] if os.path.exists(f) else None;r=[]
    if c and len(c)!=len(P['tomas'])+1: c=None
    for n,t in enumerate(P['tomas']):
        d=c[n+1]-c[n] if c else 2.
        for p in t['p']:
            r.append((p['v'],p['t'],p['t']+d*p.get('sp',1),d) if 'v' in p else ('img:'+p['img']+str(p.get('c','')),0,d,d))
    return r
U={k:usos(k) for k in T}
for k,x in T.items():
    g=' '.join(x['gancho']);n=len(pal(g))
    if n>(9 if x.get('tutorial') else 5): mal.append(f'{k}: gancho de {n} palabras («{g}»)')
    fi=x.get('ficha') or {}
    if not all(fi.get(c) for c in('link','metrica','copia')): ojo.append(f'{k}: sin referencia medida (ficha: link, metrica, copia); es una apuesta, no un formato probado')
    if not x.get('familia'): mal.append(f'{k}: falta la familia de ángulo')
    if not x.get('caption'): ojo.append(f'{k}: falta el caption')
    for p in(p for t in x['plan']['tomas'] for p in t['p']):
        f=f"base/{p['v']}.mp4" if 'v' in p else os.path.expanduser(p['img'])
        if not os.path.exists(f): mal.append(f'{k}: no existe {f}')
for a,b in itertools.combinations(T,2):
    A,B=U[a][0],U[b][0]
    if A[0]==B[0] and abs(A[1]-B[1])<1.5: mal.append(f'{a} y {b} abren con la misma toma ({A[0]} en el {A[1]:.1f})')
    if [w.lower() for w in pal(' '.join(T[a]['gancho']))]==[w.lower() for w in pal(' '.join(T[b]['gancho']))]: mal.append(f'{a} y {b}: mismo gancho')
    def com(X,Y): return sum(min(x[3],max([max(0,min(x[2],y[2])-max(x[1],y[1]))/max(.01,x[2]-x[1])*x[3] for y in Y if y[0]==x[0]] or [0])) for x in X)/sum(x[3] for x in X)
    c=min(com(U[a],U[b]),com(U[b],U[a]))   # cuenta solo si se repiten los DOS: un video corto puede vivir dentro de uno largo
    if c>.5: mal.append(f'{a} y {b} comparten {c:.0%} de las tomas: son el mismo video')
    elif c>.35: ojo.append(f'{a} y {b} comparten {c:.0%} de las tomas')
K=list(T)
O=sorted(K,key=lambda k:T[k].get('orden',99))
for a,b in zip(O,O[1:]):
    if T[a].get('familia')==T[b].get('familia'): ojo.append(f'orden: {a} y {b} van seguidos y son de la misma familia')
if os.path.exists('tomas.json'):
    s=set(json.load(open('tomas.json')))-{u[0] for k in K for u in U[k]}
    if s: ojo.append('tomas sin usar: '+', '.join(sorted(s)))
print(*['❌ '+m for m in mal],*['👀 '+o for o in ojo],sep='\n')
print(f'{len(K)} videos · {len(set(x.get("familia") for x in T.values()))} familias · {"FALLA" if mal else "OK"}');sys.exit(bool(mal))
