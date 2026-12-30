"""Tras cambiar el corte: pasa los tiempos del plan viejo al nuevo usando las palabras. uso: recolocar.py plan_viejo palabras_viejas palabras_nuevas.json duracion plan.json"""
import sys,json,bisect
pv,wv,wn,dur,out=sys.argv[1:]; V=json.load(open(wv)); N=[tuple(x) for x in json.load(open(wn))]
n=lambda w:''.join(c for c in w.lower() if c.isalnum())
import difflib
a,b=[n(w[0]) for w in V],[n(w[0]) for w in N]; par={}
for q in difflib.SequenceMatcher(None,a,b,False).get_matching_blocks(): par.update({q.a+k:q.b+k for k in range(q.size)})
falta=[V[i][0] for i in range(len(V)) if i not in par]; print('Palabras que ya no están en el corte (normal si las quitaste):',falta); 
if len(falta)>len(V)*.35: sys.exit('✗ El texto cambió demasiado: conviene escribir el plan de nuevo.')
IDX={i:par.get(i,min(par.values(),key=lambda b:abs(N[b][1]-V[i][1])) if par else 0) for i in range(len(V))}
R=[]
for i,(w,x,y) in enumerate(V):      # la que falta se ubica pegada a la palabra anterior, con su distancia vieja
    R.append((w,)+N[par[i]][1:] if i in par else (w,round(R[-1][1]+x-V[i-1][1],3),round(R[-1][1]+y-V[i-1][1],3)))
N=R
A,B=[w[1] for w in V],[w[1] for w in N]
def mv(t):
    if t<=A[0]: return t
    i=min(range(len(A)),key=lambda k:abs(A[k]-t)); return round(max(0,B[i]+t-A[i]),3)
def rec(o):
    if isinstance(o,dict): return {k:(mv(v) if k in('t','en','hasta','de') and isinstance(v,(int,float)) else IDX.get(v,v) if k=='w' and isinstance(v,int) and 'h' not in o else rec(v)) for k,v in o.items()}
    if isinstance(o,list) and len(o)==2 and isinstance(o[0],str) and isinstance(o[1],int): return [o[0],IDX.get(o[1],o[1])]   # ["texto", palabra]
    return [rec(x) for x in o] if isinstance(o,list) else o
P=rec(json.load(open(pv))); P['dur']=float(dur); json.dump(P,open(out,'w'),ensure_ascii=False,indent=1)
print([(e['t'],e['tipo']) for e in P['escenas']])
