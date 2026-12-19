import subprocess,json,re,os
d=os.path.dirname(os.path.abspath(__file__));A=d+'/../fondos/audio'
G=[
("Cómo usar esta página","Para pedir plata para un proyecto",["Pueden pausar cuando quieran","Tiene voz y subtítulos","No hace falta hacerlo todo hoy"],"smile",None,
 "Hola. Esta página los ayuda a pedir plata para un proyecto, paso a paso. Pueden pausar esta guía, o repetirla, todas las veces que quieran. Y no hace falta hacer todo hoy."),
("Qué es un fondo","Dinero para hacer un proyecto",["No es un préstamo","Hay que contar en qué se gasta","Se pide con un formulario"],"together",None,
 "Un fondo da dinero para hacer un proyecto. No es un préstamo. Para pedirlo se completa un formulario: quiénes son, qué quieren hacer, y en qué van a gastar la plata."),
("Empiecen por uno","Awesome Disability",["Da 1.000 dólares","Recibe del 1 al 10 de cada mes","Es para proyectos liderados por personas con discapacidad"],"shapes",["postular","Ver este fondo"],
 "Les proponemos empezar por uno solo: Awesome Disability. Da mil dólares, y recibe pedidos del uno al diez de cada mes. Es para proyectos liderados por personas con discapacidad."),
("Paso 1. Contesten","Preguntas cortas, en español",["Una frase alcanza","Se guarda mientras escriben","Si no saben algo, pregunten al grupo"],"together",["paso1","Ir a las preguntas"],
 "Paso uno. Contesten unas preguntas cortas, en español. Con una frase alcanza. Se guarda mientras escriben, así que pueden seguir otro día en el mismo aparato. Si no saben algo, pregunten al grupo."),
("Paso 2. Háganlo suyo","Los textos se arman solos",["Léanlos en voz alta","Cambien lo que no suene a ustedes","Cuenten algo que pasó de verdad"],"smile",["paso2","Ir a los textos"],
 "Paso dos. Con sus respuestas, los textos se arman solos. Pero son un comienzo. Ustedes conocen este trabajo mejor que nadie. Léanlos en voz alta, cambien lo que no suene a ustedes, y cuenten algo que haya pasado de verdad."),
("Pásenlo al inglés","Este fondo lo pide así",["Se lo mandan a Sofi, o usan el traductor","Peguen la traducción: queda guardada","Que alguien la lea antes de enviar"],"shapes",["paso2","Ir a los textos"],
 "Este fondo pide las respuestas en inglés. Pueden mandarle todo a Sofi, o usar el botón para traducir. Después, peguen cada traducción en su lugar, y queda guardada. Lo importante es que alguien que sepa inglés la lea antes de enviar."),
("Paso 3. Péguenlo","En el formulario del fondo",["Un botón abre el formulario","Copien y peguen en el mismo orden","Revisen nombre y mail"],"glass",["paso3","Ir al último paso"],
 "Paso tres. Un botón abre el formulario del fondo. Los textos están en el mismo orden que las preguntas. Copien uno, péguenlo, y sigan con el otro. Antes de enviar, revisen el nombre y el mail."),
("Y después","Queda todo para la próxima",["Hay más fondos, con sus fechas","Los textos se pueden volver a usar","Si se traban, escríbanle a Sofi"],"smile",["paso1","Empezar el paso 1"],
 "Eso es todo. Más abajo hay otros fondos, con sus fechas. La primera vez cuesta más. Después, los textos ya están, y solo hay que adaptarlos. Si se traban, escríbanle a Sofi. Mucha suerte."),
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
