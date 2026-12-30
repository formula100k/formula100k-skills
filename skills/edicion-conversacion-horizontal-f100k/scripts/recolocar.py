"""Tras cambiar el corte: pasa los tiempos del plan viejo al nuevo usando las palabras. uso: recolocar.py plan_viejo palabras_viejas palabras_nuevas.json duracion plan.json"""
import sys,json,bisect
pv,wv,wn,dur,out=sys.argv[1:]; V=json.load(open(wv,encoding='utf8')); N=[tuple(x) for x in json.load(open(wn,encoding='utf8'))]
n=lambda w:''.join(c for c in w.lower() if c.isalnum())
import difflib
a,b=[n(w[0]) for w in V],[n(w[0]) for w in N]; par={}
for q in difflib.SequenceMatcher(None,a,b,False).get_matching_blocks(): par.update({q.a+k:q.b+k for k in range(q.size)})
falta=[V[i][0] for i in range(len(V)) if i not in par]; print('palabras que Whisper no escribió igual (tiempo estimado):',falta); assert len(falta)<=len(V)*.06
R=[]
for i,(w,x,y) in enumerate(V):      # la que falta se ubica pegada a la palabra anterior, con su distancia vieja
    R.append((w,)+N[par[i]][1:] if i in par else (w,round(R[-1][1]+x-V[i-1][1],3),round(R[-1][1]+y-V[i-1][1],3)))
N=R
A,B=[w[1] for w in V],[w[1] for w in N]
def mv(t):
    if t<=A[0]: return t
    i=min(range(len(A)),key=lambda k:abs(A[k]-t)); return round(max(0,B[i]+t-A[i]),3)
def rec(o):
    if isinstance(o,dict): return {k:(mv(v) if k in('t','en','hasta','de') and isinstance(v,(int,float)) else rec(v)) for k,v in o.items()}
    return [rec(x) for x in o] if isinstance(o,list) else o
P=rec(json.load(open(pv,encoding='utf8'))); P['dur']=float(dur); json.dump(P,open(out,'w',encoding='utf8'),ensure_ascii=False,indent=1); json.dump(N,open('palabras.json','w',encoding='utf8'),ensure_ascii=False)
print([(e['t'],e['tipo']) for e in P['escenas']]); print(' '.join(f'{w}@{a:.2f}' for w,a,b in N))
