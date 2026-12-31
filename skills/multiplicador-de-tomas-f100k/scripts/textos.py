"""Paso 6: TEXTOS-PARA-PUBLICAR.md, en orden. uso: textos.py <carpeta de trabajo>"""
import json,os
from comun import tanda,trabajo
trabajo();T=tanda()
o=['# Textos para publicar\n']
for n,k in enumerate(sorted(T,key=lambda k:T[k].get('orden',99)),1):
    x=T[k];g=' '.join(x['gancho']).replace('*','');f=x.get('ficha') or {};p=f'finales/{k}.json';d=f" · {json.load(open(p))['dur']:.0f} s" if os.path.exists(p) else ''
    g=' '.join(w if i==0 or w.isupper() or w in x.get('nombres',[]) else w.lower() for i,w in enumerate(g.split()))
    o.append(f"## {n}. {k}.mp4{d}\n**Gancho:** {g}\n\n{x.get('caption','')}\n")
    if x.get('antes'): o.append(f"⚠️ Antes de publicar: {x['antes']}\n")
    if f.get('link'): o.append(f"Referencia: {f['link']} · {f.get('metrica','sin medir')}\n")
open('TEXTOS-PARA-PUBLICAR.md','w',encoding='utf-8').write('\n'.join(o));print(len(T),'textos en TEXTOS-PARA-PUBLICAR.md')
