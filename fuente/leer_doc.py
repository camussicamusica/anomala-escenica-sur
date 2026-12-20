# Lee el Doc compartido bajado como texto (.txt) y dice qué cambió. No modifica nada: los cambios los aprueba Sofi.
# python3 leer_doc.py doc.txt   (lo privado se informa solo como «contestado», sin mostrarlo)
import sys,re
from fondos_datos import D
HUECO='Escriban acá'
def lee(txt):
    L=[x.strip().lstrip('\ufeff') for x in txt.replace('\r','').split('\n')];q={v[1]:k for k,v in D.items()};T={v[0] for v in D.values()};r={};k=None
    for x in L:
        if x in q and q[x] not in r: k=q[x];r[k]=[];continue
        if x in T: k=None;continue
        if k and x: r[k].append(x)
    out={}
    for k,l in r.items():
        l=[x for x in l if not re.search(r'Lo piden? \d+ fondos?\.$',x)]
        out[k]='\n\n'.join(l).replace(HUECO,'').strip(' :')
    return out
if __name__=='__main__':
    r=lee(open(sys.argv[1]).read());
    for k,v in D.items():
        if k not in r: print('NO ENCONTRADA (¿cambiaron el título?):',v[1]);continue
        if v[3]:
            if r[k] and not v[4]: print('CONTESTADA, PRIVADA:',k,'|',v[1])
        elif r[k]!=v[4]: print('NUEVA' if not v[4] else 'VACIADA' if not r[k] else 'CAMBIÓ',':',k,'|',v[1],'\n   ',r[k][:300])
    print('leídas',len(r),'de',len(D))
