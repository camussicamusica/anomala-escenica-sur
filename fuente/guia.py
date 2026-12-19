import subprocess,json,re,os
d=os.path.dirname(os.path.abspath(__file__));A=d+'/../fondos/audio'
G=[
("Cómo usar esta página","Una guía corta para presentarse a un fondo",["Pueden pausar cuando quieran","Tiene voz y subtítulos","Se puede repetir cada parte"],"smile",
 "Hola. Esta guía les muestra cómo usar esta página para presentarse a un fondo. Dura pocos minutos. Pueden pausarla, o volver atrás, todas las veces que quieran."),
("Qué es un fondo","Dinero para hacer un proyecto",["No es un préstamo","Hay que contar en qué se gastó","Piden un proyecto concreto"],"together",
 "Un fondo da dinero para hacer un proyecto. No es un préstamo. Pero casi siempre hay que contar después en qué se gastó, y guardar los comprobantes. Los fondos piden un proyecto concreto. Por ejemplo, estrenar una obra, o hacer un laboratorio."),
("1. Miren las fechas","Sección «Fechas»",["Arriba está lo que se puede pedir ahora","Cada fondo tiene su fecha de cierre","Abran el link y lean las bases"],"glass",
 "Primer paso. Miren las fechas. Arriba están los fondos que se pueden pedir ahora, y cuántos días quedan. Elijan uno solo para empezar. Después abran el link y lean las bases. Las bases son las reglas de ese fondo. Si algo no coincide con esta página, valen las bases."),
("2. Elijan un texto","Sección «Textos»",["Son borradores para copiar","Cada uno dice para qué sirve","El contador avisa si se pasan"],"shapes",
 "Segundo paso. Vayan a los textos. Hay borradores para las preguntas que más se repiten. Cada uno dice para qué sirve, y cuántos caracteres admite. El contador les avisa si se pasan."),
("3. Háganlo suyo","Lo más importante",["Léanlo en voz alta","Cambien lo que no suene a ustedes","Cuenten una escena real"],"smile",
 "Tercer paso, y el más importante. Los textos son un punto de partida. Ustedes conocen este trabajo mejor que nadie. Léanlos en voz alta. Cambien todo lo que no suene a ustedes. Y sumen algo que haya pasado de verdad en un ensayo. Una escena real convence más que una frase linda."),
("4. Completen lo que falta","Lo que está entre corchetes",["[así] se ve un dato que falta","La lista ayuda a juntar los datos","No inventen: si no lo saben, pregunten"],"shapes",
 "Cuarto paso. Completen lo que falta. Los datos que faltan están entre corchetes. La lista para llenar les ayuda a juntarlos. No hace falta hacerla toda en un día. Si no saben algo, pregunten al grupo antes de escribirlo."),
("5. Guarden lo que se repite","Sección «Respuestas»",["Escriban la pregunta y la respuesta","Así la tienen a mano la próxima vez","Sin DNI, CUIT, CBU ni datos de salud"],"together",
 "Quinto paso. Si una pregunta aparece en varios fondos, guárdenla en respuestas. Así la tienen a mano la próxima vez. No escriban ahí documentos, datos del banco, ni datos de salud."),
("6. Antes de enviar","Un último repaso",["No quedan corchetes","Está dentro del límite de caracteres","Lo leyó otra persona","Guardaron una copia"],"glass",
 "Sexto paso. Antes de enviar, revisen cuatro cosas. Que no queden corchetes. Que el texto entre en el límite. Que lo haya leído otra persona. Y que hayan guardado una copia de todo."),
("Empiecen por uno","No hace falta tener todo listo",["Un fondo","Un proyecto","Una persona responsable"],"smile",
 "Eso es todo. Para empezar alcanza con un fondo, un proyecto, y una persona responsable. La primera vez cuesta más. Después, los textos ya están, y solo hay que adaptarlos. Mucha suerte."),
]
out=[]
t=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
for i,(ti,su,pu,dib,voz) in enumerate(G,1):
    m=f'{A}/{i}.mp3';v=f'/tmp/anomala-{i}.srt'
    subprocess.run(['uvx','edge-tts','--voice','es-AR-ElenaNeural','--rate=-6%','--text',voz,'--write-media',m,'--write-subtitles',v],check=True,capture_output=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','80k',m+'.tmp.mp3'],check=True);os.replace(m+'.tmp.mp3',m)
    c=[[t(a),t(b),' '.join(x.split())] for a,b,x in re.findall(r'(\d\d:\d\d:\d\d[,.]\d+) --> (\d\d:\d\d:\d\d[,.]\d+)\s*\n(.*?)(?=\n\n|\Z)',open(v).read(),re.S)]
    out.append(dict(t=ti,s=su,p=pu,d=dib,c=c,v=voz)); os.remove(v)
    dur=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',m],capture_output=True,text=True).stdout.strip();out[-1]['l']=float(dur)
    print(i,dur,len(c),max(len(x[2]) for x in c),' '.join(x[2] for x in c)==voz)
json.dump(out,open(d+'/guia.json','w'),ensure_ascii=False)
print('total',sum(o['l'] for o in out))
