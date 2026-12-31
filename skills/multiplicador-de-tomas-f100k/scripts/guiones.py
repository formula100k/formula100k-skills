"""Paso 4: GUIONES-PARA-GRABAR.md, lo que lees en voz alta de cada video. uso: guiones.py <carpeta de trabajo>"""
from comun import tanda,trabajo
trabajo();T=tanda();o=['# Guiones para grabar\n','Lee cada uno de corrido, con tu voz normal y en un lugar sin eco. Un audio por video, con el nombre que ves en el título, dentro de la carpeta `voz`.\n']
for k,x in T.items():
    if x.get('frases'): o.append(f'## {k}.m4a\n\n'+'\n\n'.join(x['frases'])+'\n')
open('GUIONES-PARA-GRABAR.md','w',encoding='utf-8').write('\n'.join(o));print(len(o)-2,'guiones en GUIONES-PARA-GRABAR.md')
