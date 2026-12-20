# Dice qué contestaron Juan y Rebe desde la última actualización. No cambia la página.
# python3 leer_planilla.py                 -> lo nuevo (lo privado sale solo como «contestada»)
# python3 leer_planilla.py --listo FECHA   -> después de publicar: marca como incorporado hasta esa fecha
import json,os,sys,urllib.request,urllib.parse
from fondos_datos import D
d=os.path.dirname(os.path.abspath(__file__));M=d+'/incorporado.txt'
if '--listo' in sys.argv:
    f=sys.argv[sys.argv.index('--listo')+1];open(M,'w').write(f+'\n');sys.exit('Marcado hasta '+f)
if not os.path.exists(d+'/clave.txt'): sys.exit('Falta fuente/clave.txt (no se sube a GitHub). Está en la primera línea del programa de Sofi en script.google.com: const CLAVE.')
url=json.load(open(d+'/compartido.json'))['url']+'?clave='+urllib.parse.quote(open(d+'/clave.txt').read().strip())
try: z=json.load(urllib.request.urlopen(url,timeout=40))
except Exception as e: sys.exit('No se pudo leer la planilla: '+type(e).__name__)
if 'filas' not in z: sys.exit('La clave no coincide con la del programa de Google.')
desde=open(M).read().strip() if os.path.exists(M) else '';todas=z['filas']
F=[x for x in todas if x[0]>desde and not str(x[4]).startswith('Prueba')]
print('Planilla:',z['url'],'\nRespuestas en total:',len(todas),'| sin incorporar:',len(F))
for k in dict.fromkeys(x[1] for x in F):
    R=[x for x in F if x[1]==k];v=D.get(k)
    print('\n##',k,'|',v[1] if v else 'CÓDIGO DESCONOCIDO',*(['| PRIVADA'] if v and v[3] else []))
    if len(R)>1: print('   ',len(R),'respuestas: comparar antes de elegir')
    if not v or v[3]: print('    contestada. El contenido se mira solo en la planilla.');continue
    print('    Hoy en la página:',v[4] or '(vacío)')
    for x in R: print('   ',x[0][:16],'|',x[4] or 'sin nombre','|',x[3])
if todas: print('\nDespués de publicar: python3 leer_planilla.py --listo',max(x[0] for x in todas))
