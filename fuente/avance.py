# Qué tan completo está cada fondo y qué respuestas destraban más. python3 avance.py
from fondos_datos import D,F
hay=lambda x:bool(D[x][4]);L=[]
for f in F:
    ids=list(dict.fromkeys(x for q in f['i'] for x in q[2]));L.append((sum(map(hay,ids))/len(ids),sum(map(hay,ids)),len(ids),f,[x for x in ids if not hay(x)]))
print('FONDO | TENEMOS | ESTADO | FALTA')
for p,a,b,f,m in sorted(L,key=lambda x:(-x[0],x[2])):
    e='cerrado' if f.get('z') else 'cierra '+f['c'][:10] if f.get('c') else {'mensual':'1 al 10 de cada mes','siempre':'todo el año'}.get(f.get('r'),'sin fecha')
    print(f"{f['n']} ({f['id']}) | {a} de {b}, {p:.0%} | {e} | {', '.join(m) or 'nada'}")
n={x:[f['id'] for *_,f,m in L if x in m] for x in D if not hay(x)}
print('\nRESPUESTAS QUE MÁS DESTRABAN')
for x,v in sorted(n.items(),key=lambda t:-len(t[1]))[:8]: print(f"{x}{' (privada)' if D[x][3] else ''}: {D[x][1]} -> {len(v)} fondos")
