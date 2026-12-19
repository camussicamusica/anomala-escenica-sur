# Latinoamérica con el sur arriba. Datos: Natural Earth (dominio público), vía world-atlas countries-50m.json
import json,math,sys
T=json.load(open(sys.argv[1]));sc,tr=T['transform']['scale'],T['transform']['translate']
N="Mexico,Guatemala,Belize,Honduras,El Salvador,Nicaragua,Costa Rica,Panama,Cuba,Haiti,Dominican Rep.,Jamaica,Puerto Rico,Trinidad and Tobago,Colombia,Venezuela,Guyana,Suriname,Ecuador,Peru,Brazil,Bolivia,Paraguay,Chile,Argentina,Uruguay,Falkland Is.".split(',')
def dp(p,e):
    if len(p)<3:return p
    (x1,y1),(x2,y2)=p[0],p[-1];L=math.hypot(x2-x1,y2-y1);m=k=0
    for i in range(1,len(p)-1):
        x,y=p[i];d=abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L if L else math.hypot(x-x1,y-y1)
        if d>m:m,k=d,i
    return dp(p[:k+1],e)[:-1]+dp(p[k:],e) if m>e else [p[0],p[-1]]
P=lambda lo,la:(-lo*4,math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))*4)   # x e y invertidos: giro de 180 grados
A=[]
for a in T['arcs']:
    x=y=0;r=[]
    for dx,dy in a:
        x+=dx;y+=dy;r.append(P(x*sc[0]+tr[0],y*sc[1]+tr[1]))
    A.append(dp(r,.55))
def anillo(r):
    o=[]
    for i in r:
        a=A[i] if i>=0 else A[~i][::-1];o+=a[1:] if o else a
    return o
area=lambda p:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1])))/2
R=[];vistos=set()
for g in T['objects']['countries']['geometries']:
    n=g['properties']['name'];ps=[g['arcs']] if g['type']=='Polygon' else g.get('arcs',[])
    if n not in N and n!='France':continue
    vistos.add(n)
    for p in ps:
        a=anillo(p[0])
        if n=='France' and not all(200<x<225 and 5<y<30 for x,y in a):continue
        if area(a)>(2 if n in('Puerto Rico','Falkland Is.','Trinidad and Tobago') else 9) and min(x for x,_ in a)>130 and max(x for x,_ in a)<480:R.append(a)
print('faltan',set(N)-vistos,file=sys.stderr)
X=[x for a in R for x,_ in a];Y=[y for a in R for _,y in a];x0,y0=min(X),min(Y)
k=400/(max(Y)-y0);d=''.join('M'+'L'.join(f'{(x-x0)*k+3:.1f} {(y-y0)*k+3:.1f}' for x,y in a)+'Z' for a in R)
open('src/mapa.svg','w').write(f'<svg class="mapa" viewBox="0 0 {(max(X)-x0)*k+6:.0f} 406" aria-hidden="true"><path d="{d}"/></svg>')
print(len(d),(max(X)-x0)*k,file=sys.stderr)
