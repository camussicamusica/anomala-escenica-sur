import subprocess,json,re,os
d=os.path.dirname(os.path.abspath(__file__));A=d+'/../fondos/audio'
G=[
("Cómo usar esta página","Para pedir plata para un proyecto",["Pueden pausar cuando quieran","Tiene voz y subtítulos","No hace falta hacerlo todo hoy"],"smile",None,
 "Hola. Esta página los ayuda a pedir plata para un proyecto de Anómala. Pueden pausar esta guía, o repetirla, todas las veces que quieran."),
("Qué es un fondo","Dinero para hacer un proyecto",["No es un préstamo","Hay que contar en qué se gasta","Se pide con un formulario"],"together",None,
 "Un fondo da dinero para hacer un proyecto. No es un préstamo. Para pedirlo se completa un formulario: quiénes son, qué quieren hacer, y en qué van a gastar la plata."),
("Elijan un fondo","Tóquenlo para abrirlo",["Arriba están los que se pueden pedir","Cada uno dice cuándo cierra","Empiecen por Awesome Disability"],"shapes",["fondos","Ver los fondos"],
 "Primero, elijan un fondo de la lista. Cada uno dice cuánto da y cuándo cierra. Para empezar, les proponemos Awesome Disability."),
("Miren qué falta","El fondo y Anómala, juntos",["Primero, qué pide el fondo","Después, lo que ya tenemos escrito","Lo vacío es lo que falta"],"glass",["fondos","Ver los fondos"],
 "Al abrirlo, van a ver qué es ese fondo, y lo que ya tenemos de Anómala para pedirlo. Lo que está escrito, ya está. Lo que aparece vacío, es porque todavía falta ese dato."),
("Completen un dato","De a uno, sin apuro",["Escriban, o toquen el micrófono y hablen","Toquen «Guardar»","Sirve para todos los fondos"],"together",["faltan","Ver qué falta"],
 "Para completar un dato, escriban en el casillero vacío, o toquen el micrófono, y hablen. Después, toquen Guardar. Una frase alcanza. La respuesta le llega a Sofi. Cada dato se escribe una sola vez, y sirve para todos los fondos."),
("Háganlo suyo","Los textos son un comienzo",["Léanlos en voz alta","Cambien lo que no suene a ustedes","Cuenten algo que pasó de verdad"],"smile",None,
 "Los textos que ya están son un comienzo. Ustedes conocen este trabajo mejor que nadie. Léanlos en voz alta, y cambien lo que no suene a ustedes."),
("Preséntense","Cuando no falte nada",["Copien cada texto","Péguenlo en el formulario del fondo","Que otra persona lo lea antes"],"glass",["fondos","Elegir un fondo"],
 "Cuando no falte nada, abran el formulario del fondo, copien cada texto, y péguenlo. Antes de enviar, pidan que otra persona lo lea. Si se traban, escríbanle a Sofi. Mucha suerte."),
]
from concurrent.futures import ThreadPoolExecutor
t=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
def uno(a):
    i,(ti,su,pu,dib,ir,voz)=a;m=f'{A}/{i}.mp3';v=f'/tmp/anomala-{i}.srt'
    dice=voz.replace('Awesome Disability','Ósom Disabíliti')          # para que se pronuncie bien
    subprocess.run(['uvx','edge-tts','--voice','es-AR-ElenaNeural','--rate=-6%','--text',dice,'--write-media',m,'--write-subtitles',v],check=True,capture_output=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','80k',m+'.tmp.mp3'],check=True);os.replace(m+'.tmp.mp3',m)
    c=[[t(a),t(b),' '.join(x.split()).replace('Ósom Disabíliti','Awesome Disability')] for a,b,x in re.findall(r'(\d\d:\d\d:\d\d[,.]\d+) --> (\d\d:\d\d:\d\d[,.]\d+)\s*\n(.*?)(?=\n\n|\Z)',open(v).read(),re.S)];os.remove(v)
    l=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',m],capture_output=True,text=True).stdout)
    return dict(t=ti,s=su,p=pu,d=dib,ir=ir,c=c,v=voz,l=l,ok=' '.join(x[2] for x in c)==voz)
with ThreadPoolExecutor(4) as e: out=list(e.map(uno,enumerate(G,1)))
for o in out: print(o['t'],round(o['l'],1),o.pop('ok'))
json.dump(out,open(d+'/guia.json','w'),ensure_ascii=False);print('total',sum(o['l'] for o in out))
