# Antes de publicar: que nada privado vaya al repo público y que los fondos estén bien cargados.
import os,re,subprocess
from fondos_datos import D,F
d=os.path.dirname(os.path.abspath(__file__));R=d+'/..';m=[]
for k,v in D.items():
    if len(v)!=6: m.append(k+': tiene que tener 6 partes');continue
    if v[3] and v[4] not in('','sí') or v[3] and v[5]: m.append(k+': es privada, solo puede decir «sí»')
    if not v[3] and bool(v[4])!=bool(v[5]): m.append(k+': falta el español o el inglés')
if len({f['id'] for f in F})<len(F): m.append('hay dos fondos con el mismo id')
for f in F:
    for c in('id','n','m','u','que','quien','i'):
        if not f.get(c): m.append(f.get('id','?')+': falta '+c)
    for q,lim,ids in f['i']:
        m+=[f"{f['id']}: el código {x} no existe" for x in ids if x not in D]
g=lambda *a:subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
sube=g('ls-files','-co','--exclude-standard').split('\n')
clave=open(d+'/clave.txt').read().strip() if os.path.exists(d+'/clave.txt') else None
for p in filter(None,sube):
    q=os.path.join(R,p)
    if os.path.isfile(q):
        s=open(q,'rb').read()
        if clave and clave.encode() in s: m.append('¡La clave está en '+p+'!')
        if p.endswith(('.py','.json','.md')) and re.search(rb'\b\d{2}\.\d{3}\.\d{3}\b|\b(20|23|24|27|30|33)-\d{8}-\d\b|\b\d{22}\b',s):
            for x in re.findall(rb'\b\d{2}\.\d{3}\.\d{3}\b|\b(?:20|23|24|27|30|33)-\d{8}-\d\b|\b\d{22}\b',s): 
                if b'$'+x not in s: m.append(p+': parece un DNI, CUIT o CBU')
h=os.path.join(R,'fondos/index.html')
if os.path.getmtime(h)<os.path.getmtime(d+'/fondos_datos.py'): m.append('falta correr python3 fondos.py')
print('\n'.join('MAL: '+x for x in m) or f'Todo bien: {len(F)} fondos, {len(D)} preguntas.');raise SystemExit(bool(m))
