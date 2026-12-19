import json,re,base64,os,html as H
d=os.path.dirname(os.path.abspath(__file__));rd=lambda p:open(d+'/'+p).read()
t=rd('template.html');font=t[t.index('@font-face'):t.index(':root{')]
v1=rd('lista-v1.html');P=json.loads(re.search(r'const P=(\[.*?\]),K=',v1,re.S)[1]);filas=re.search(r'<tbody>(.*?)</tbody>',v1,re.S)[1]
P=[p for p in P if p[0]!='Textos que piden los fondos'];P[0][0]='Para saber qué fondos mirar';P[0][1]='Al final de este tema aparece qué fondos conviene mirar, según dónde trabajan. El resto se va a pedir al presentarse.';G=json.loads(rd('guia.json'))
old={x[0]:x for p in json.loads(re.search(r'const P=(\[.*?\]),K=',v1,re.S)[1]) for x in p[2]}
CFG=json.loads(rd('compartido.json')) if os.path.exists(d+'/compartido.json') else {}
# id, título, para qué, límite, idioma, texto
T=[
('Para cualquier fondo',[
 ('sint','Síntesis','Mecenazgo y CCEBA piden hasta 250 caracteres.',250,'es',old['sint'][5]),
 ('desc','Descripción de la compañía','Mecenazgo pide hasta 1.000 caracteres.',1000,'es',old['desc'][5]),
 ('metodo','Cómo trabajamos','Sirve cuando preguntan por la metodología. El límite depende del fondo.',None,'es','Organizamos el trabajo en tres períodos de cuatro meses: investigación, exposición y descanso. En la investigación hacemos pruebas, prácticas e intercambios. En la exposición ensayamos, decidimos cómo mostrar lo que investigamos y producimos las fechas. El descanso es parte del método: deja decantar lo que apareció.\n\nTrabajamos con partituras abiertas: consignas simples que cada intérprete resuelve a su manera. Las decisiones artísticas las toma [quiénes y cómo deciden]. Por ejemplo, en [ensayo o función], [qué propuso alguien del grupo y cómo cambió la obra].'),
 ('acces','Participación y accesibilidad','Iberescena puntúa la inclusión.',None,'es','Partimos de que no es el cuerpo el que discapacita, sino el entorno. Por eso primero adaptamos el espacio, los tiempos y las consignas, y después ensayamos. Integran la compañía [cantidad] personas, de las cuales [cantidad] son personas con discapacidad. Participan como [intérpretes, dirección, música, producción] y deciden sobre [qué cosas].\n\nPara que cada persona pueda trabajar contamos con [apoyos, traslados, horarios, pausas]. Para el público ofrecemos [rampa, señas, función distendida, audiodescripción].'),
 ('bio','Modelo de bio','CCEBA pide hasta 700 caracteres por persona, en tercera persona.',700,'es','[Nombre] es [rol en la compañía]. Se formó en [dónde o con quién] y trabaja desde [año] en [danza, teatro, música, artes visuales]. En Anómala Escénica Sur participa de [obras] y se ocupa de [tarea]. Le interesa [tema o búsqueda]. Antes formó parte de [grupo, obra o espacio].'),
]),
('Un proyecto de ejemplo: Teddy Movimiento',[
 ('proy','El proyecto','Es una obra propia, así que no depende del permiso de otro autor.',None,'es','Queremos hacer [cantidad] funciones de Teddy Movimiento en [lugar], entre [mes] y [mes].\n\nEs una obra para un espacio cubierto por cientos de peluches. Empieza con música improvisada, con sintetizadores o piano. A partir de esa música, quienes participan se mueven en relación entre sí y con los peluches, que se vuelven paisaje, soporte y relato. De ese juego salen escenas sobre la ternura, la infancia y la suavidad.\n\nLa interpretan [cantidad] personas con y sin discapacidad. Cada función es distinta, porque parte de lo que propone cada intérprete ese día.\n\nEsperamos a [cantidad] personas por función. Invitamos especialmente a [escuelas, centros de día, familias, vecinas y vecinos]. La entrada será [gratuita, a la gorra, con valor].\n\nAl terminar vamos a tener [registro en video, nuevas fechas, un taller], para que la obra siga circulando.'),
 ('plata','En qué se usa el dinero','El límite depende del fondo.',None,'es','El aporte paga [monto] de honorarios para las personas que actúan, [monto] de traslados accesibles, [monto] de sonido y [monto] de materiales y lavado de peluches. El resto del costo lo cubrimos con [otra fuente]. Si el total no alcanza, hacemos primero [qué parte].'),
 ('publico','A quiénes llega','INT, Iberescena y Mecenazgo preguntan por el público o el impacto.',None,'es','La propuesta está pensada para [edades y barrios]. Calculamos [cantidad] personas en [cantidad] funciones. Vamos a convocar a través de [organizaciones, escuelas, redes] y a reservar lugares para [a quiénes]. Para saber si funcionó, vamos a registrar [asistencia, comentarios, nuevas invitaciones].'),
]),
('Para firmar',[
 ('nota','Nota para designar a una persona responsable','Proteatro y Movilidad del FNA piden una nota firmada. Si el fondo tiene su propio modelo, usen ese.',None,'es','[Lugar y fecha]\n\nQuienes firmamos, integrantes de Anómala Escénica Sur, designamos a [nombre] para que nos represente en la postulación a [fondo y línea] con el proyecto [título].\n\nAutorizamos a esa persona a presentar la documentación, recibir las notificaciones y, si el proyecto es elegido, cobrar el aporte y rendir los gastos.\n\n[Nombre, documento y firma de cada integrante: completar solo en la copia que se entrega]'),
]),
]
for g in T:
    for x in g[1]:
        assert not x[3] or len(x[5])<=x[3],(x[0],len(x[5]))
F=[ # nombre, link, tipo, cierre ISO, texto de fecha, quién, monto, inicio para calendario
 dict(n='Awesome Disability',u='https://www.awesomefoundation.org/en/chapters/disability',r='mensual',m='USD 1.000',q='Conviene que se presente una persona. Es en inglés.',f='Recibe del 1 al 10 de cada mes.'),
 dict(n='Prince Claus Seed Award',u='https://princeclausfund.nl/awards-and-programmes/seed-award/2027-call-for-applications',c='2027-01-11T16:00:00Z',m='€5.000',q='Para una persona en sus primeros 5 años de carrera. No es para el grupo.',f='Cierra el 11 de enero de 2027 a las 13:00 de Argentina, o antes si llega a 2.000 postulaciones.'),
 dict(n='Pro Helvetia, viaje de investigación',u='https://prohelvetia.ch/en/find-support/research-trip-to-switzerland/',r='siempre',m='Cubre gastos',q='Para una o dos personas, en Suiza. Es en inglés.',f='Recibe todo el año.'),
]
Z=[('Mecenazgo de la Ciudad','26 de febrero al 31 de marzo de 2026','Desde enero'),('Instituto Nacional del Teatro, Producción de Obra','Cerró el 30 de noviembre de 2026; el reglamento preveía abril a noviembre','Desde marzo'),('Iberescena, Coproducción','26 de mayo al 23 de julio de 2026','Desde abril'),('CCEBA, Plataforma Cardinal','Cerró el 24 de julio de 2026','Una vez por mes'),('Fondo Nacional de las Artes, Puesta en Escena','Cerró el 10 de septiembre de 2026','Una vez por mes'),('Fondo Nacional de las Artes, Movilidad','Cerró el 4 de noviembre de 2026','Una vez por mes'),('Prodanza, Proteatro y Fondo Metropolitano','Edición 2026: no encontramos las fechas','Una vez por mes')]
filas=re.sub(r'<tr class="g"><th[^>]*>Se puede ahora</th></tr>.*?(?=<tr class="g">)','',filas,flags=re.S)
mirar={'Mecenazgo, persona':'enero','Instituto Nacional del Teatro':'marzo','Iberescena':'abril'}
def fila(m):
    x=m[0]
    if 'class="g"' in x: return x
    for a,b in mirar.items():
        if a in x: x=x.replace('</td>',f' <b>Empiecen a mirar en {b}.</b></td>',1)
    for k,n in enumerate(('Cuándo','Monto','A tener en cuenta')): x=re.sub(r'<td>',f'<td data-l="{n}">',x,count=1)
    return x
filas=re.sub(r'<tr.*?</tr>',fila,filas,flags=re.S)
# preguntas del paso 1: id, pregunta, ayuda, tipo, valor inicial
Q=[
 ('quien','¿Quién firma el pedido?','Nombre y apellido de una persona del grupo.','txt'),
 ('rol','¿Qué hace esa persona en Anómala?','Por ejemplo: «bailarina y coordinadora».','txt'),
 ('historia','¿Cómo llegó a la compañía?','Una o dos frases.','area'),
 ('lugar','¿Dónde harían el proyecto?','Por ejemplo: «el club del barrio, en Avellaneda».','txt'),
 ('cuando','¿Cuándo?','Por ejemplo: «en abril y mayo de 2027».','txt'),
 ('cuantas','¿Cuántas funciones?','Solo el número.','txt'),
 ('actuan','¿Cuántas personas actúan?','Solo el número.','txt'),
 ('publico','¿Cuánta gente puede ir a cada función?','Solo el número.','txt'),
 ('invitan','¿A quiénes van a invitar?','Por ejemplo: «escuelas, centros de día y familias del barrio».','txt'),
 ('gastos','¿En qué gastarían los 1.000 dólares?','Por ejemplo: «500 para pagar a quienes actúan, 300 para traslados y 200 para sonido».','area'),
 ('otras','¿Qué otra plata o ayuda tienen?','Si no hay, escriban «por ahora, ninguna». También cuentan un espacio prestado o trabajo voluntario.','area'),
 ('sin','¿Qué pasaría si no consiguen esos 1.000 dólares?','Por ejemplo: «no podríamos pagar los traslados».','area'),
 ('decide','¿Qué deciden las personas con discapacidad en la compañía?','Es la pregunta más importante. Cuenten cómo es de verdad, con un ejemplo.','area'),
 ('sirve','¿En qué les sirve este proyecto a las personas con discapacidad?','Por ejemplo: trabajo pago, mostrar lo que hacen, encontrarse con otras personas.','area'),
]
# textos del formulario, en su mismo orden: id, pregunta tal como aparece, qué quiere decir, límite, plantilla
X=[
 ('a1','Título del proyecto','',50,'Teddy Movimiento: danza entre peluches'),
 ('a2','¡Cuéntanos acerca de tu impresionante proyecto!','',2000,'Queremos hacer funciones de Teddy Movimiento.\n\nEs una obra de teatro-danza en un espacio cubierto por cientos de peluches. Empieza con música improvisada, con sintetizadores o piano. A partir de esa música, quienes participan se mueven en relación entre sí y con los peluches, que se vuelven paisaje, soporte y relato. De ese juego salen escenas sobre la ternura, la infancia y la suavidad.\n\nParticipan personas con y sin discapacidad. Cada función es distinta, porque parte de lo que propone cada intérprete ese día.\n\nLugar: {lugar}\nFecha: {cuando}\nCantidad de funciones: {cuantas}\nPersonas que actúan: {actuan}\nPúblico por función: {publico}\nA quiénes vamos a invitar: {invitan}'),
 ('a3','¿Cómo utilizarás el dinero?','',500,'Cómo vamos a usar los 1.000 dólares: {gastos}'),
 ('a4','Cuéntanos un poco sobre tí','Habla de quien firma el pedido.',500,'Nombre: {quien}\nMi tarea en la compañía: {rol}\nCómo llegué: {historia}\n\nAnómala Escénica Sur es una compañía argentina independiente de teatro-danza formada por personas con y sin discapacidad.'),
 ('a5','1. If you attached photos… 2. REQUIRED: What are your other funding sources…','Pide describir las fotos, si suben alguna, y contar qué otra plata tienen y por qué estos 1.000 dólares son decisivos.',None,'1. No adjuntamos fotos.\n\n2. Otros fondos o ayudas: {otras}\nPor qué los 1.000 dólares son decisivos: {sin}'),
 ('a6','REQUIRED: We fund projects led by Disabled people…','Pide contar el rol de quien firma si no tiene discapacidad, en qué beneficia el proyecto a las personas con discapacidad y cómo participan en las decisiones.',None,'Mi tarea en el proyecto: {rol}\n\nQué deciden las personas con discapacidad de la compañía: {decide}\n\nEn qué les sirve este proyecto: {sirve}'),
]
assert len(X[0][4])<=50
css=font+'''*{box-sizing:border-box;margin:0}[hidden]{display:none!important}html{scroll-behavior:smooth;scroll-padding-top:74px;-webkit-text-size-adjust:100%}
body{background:#e6e4dc;color:#17131f;font:400 1.0625rem/1.55 DM,sans-serif;--t:#211b34;--p:#d8d6ca}
h1,h2,h3,summary{font-family:Plex,monospace;color:var(--t);line-height:1.2;text-wrap:balance}h1{font-size:clamp(1.9rem,4.6vw,3rem)}h2{font-size:clamp(1.6rem,3.2vw,2.2rem)}h3{font-size:1.2rem}
a{color:inherit;text-underline-offset:.2em}.f{width:min(1080px,100% - 2.2rem);margin:auto}.b{max-width:66ch;margin-top:.7rem}section{padding:clamp(2.6rem,6vw,4.5rem) 0 0}
:focus-visible{outline:3px solid #6a5ba0;outline-offset:2px}
.top{position:sticky;top:0;z-index:9;background:var(--t);color:#e6e4dc}.top .f{display:flex;gap:0 1.3rem;overflow-x:auto;scrollbar-width:none}.top a{display:flex;align-items:center;min-height:54px;white-space:nowrap;text-decoration:none}.top a:hover{text-decoration:underline}.top a:last-child{margin-left:auto}
button,.bt{font:700 1rem/1.2 DM,sans-serif;min-height:44px;padding:.5rem 1.1rem;background:var(--p);color:var(--t);border:2px solid var(--t);cursor:pointer}button:hover{background:#fff}.fu{background:var(--t);color:#e6e4dc}.fu:hover{background:#000}button:disabled{opacity:.45;cursor:default}
/* guía */
#deck{margin-top:1.6rem;border:2px solid var(--t);background:var(--p);display:flex;flex-direction:column}
.dia{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:2rem;align-items:center;min-height:min(50vw,350px);padding:clamp(1.4rem,4vw,3.2rem)}.dia h3{font-size:clamp(1.7rem,4.2vw,3rem)}.dia .s{font-size:1.2rem;margin:.5rem 0 1.2rem}.dia ul{padding-left:1.2rem;font-size:clamp(1.1rem,1.9vw,1.35rem)}.dia li{margin:.35rem 0}.dia img{width:100%;max-height:240px;object-fit:contain}
#sub{background:var(--t);color:#fff;min-height:5.2rem;padding:.8rem 1.2rem;font-size:clamp(1.1rem,2.1vw,1.35rem);line-height:1.4;display:grid;place-items:center;text-align:center}
.ctl{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem;padding:.8rem 1rem}.ctl #num{margin-left:auto}
#barra{height:6px;background:#aaa69c}#barra i{display:block;height:100%;width:0;background:#6a5ba0}
details.tr{margin-top:.8rem}details.tr p{margin:.7rem 0;max-width:68ch}details.tr summary{font:700 1rem DM;cursor:pointer;min-height:44px;display:flex;align-items:center}
/* fechas */
.ya{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1rem;margin-top:1rem}.ya li{background:var(--p);border:2px solid var(--t);padding:1.1rem 1.2rem;display:flex;flex-direction:column;gap:.35rem}.ya h4{font:700 1.15rem/1.2 Plex,monospace;color:var(--t)}.ya h3,#ya h3{margin-top:1.8rem}.ya .d{font:700 1.45rem/1.15 Plex,monospace;color:var(--t)}.ya .d.ap{background:var(--t);color:#e6e4dc;padding:.35em .5em}.ya a{margin-top:auto;padding-top:.5rem;font-weight:700}
.t{overflow-x:auto;margin-top:1.2rem}table{border-collapse:collapse;width:100%;min-width:680px;background:var(--p)}td,th{text-align:left;vertical-align:top;padding:.7rem .8rem;border-bottom:1px solid #8f8b96}th[scope=row]{width:27%}.g th{background:var(--t);color:#e6e4dc;font-family:Plex,monospace}
/* textos, lista, respuestas */
.av{background:var(--t);color:#e6e4dc;padding:1.3rem 1.5rem;margin:1.3rem 0}.av strong{font:700 1.25rem/1.3 Plex,monospace;display:block;margin-bottom:.4rem}.av p{max-width:68ch}
details.q{background:var(--p);border:2px solid var(--t);margin-top:.8rem}details.q>summary{cursor:pointer;padding:1rem 1.2rem;font-weight:700;font-size:1.1rem;display:flex;justify-content:space-between;gap:1rem}details.q>summary span{font:400 1rem DM;white-space:nowrap}.c{padding:0 1.2rem 1.4rem}
.i{margin-top:1.4rem}label{font-weight:700;display:block}small{display:block;font-size:.95rem;color:#4a4558;margin:.1rem 0 .35rem}
input,select,textarea{width:100%;font:inherit;color:inherit;padding:.6rem .7rem;background:#fff;border:1px solid #6f6a7c;border-radius:0}textarea{min-height:96px;resize:vertical;field-sizing:content}
.k{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1.1rem;margin-top:.5rem}.k .m{color:#9b1c1c;font-weight:700}.k .r{margin-left:auto;display:flex;gap:.5rem}
.lin{display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center;margin-top:1.2rem}
#res{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr));gap:2rem;margin-top:1.4rem;align-items:start}#res h3{font-size:1.1rem}#res form{background:var(--p);border:2px solid var(--t);padding:.2rem 1.2rem 1.3rem}#res form button{margin-top:1.2rem}
#rs{list-style:none;padding:0}#rs li{border-top:2px solid var(--t);padding:.9rem 0 1.1rem}#rs p{white-space:pre-wrap;margin:.3rem 0 .6rem;overflow-wrap:anywhere}#rs small{margin:0 0 .5rem}
#est,#ok{margin-top:.8rem}footer{padding:3rem 0}
body{overflow-wrap:break-word}select,input,textarea,button{max-width:100%}h3,label,summary b{overflow-wrap:anywhere;min-width:0}
.bt{display:inline-flex;align-items:center;text-decoration:none}a.bt:hover{background:#fff}a.fu:hover{background:#000}.gr{min-height:56px;font-size:1.1rem;padding:.6rem 1.5rem}
.ini{padding-top:clamp(1.6rem,4vw,3rem)}.ini .lin{margin-top:1.1rem}
.arr{display:inline-flex;align-items:center;min-height:44px;margin-top:1rem}
.paso{border-top:2px solid var(--t);margin-top:2.6rem;padding-top:1.6rem}.paso h3{font-size:clamp(1.35rem,2.6vw,1.75rem)}
.pr{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));gap:0 2rem}.pr .an{grid-column:1/-1}
.tx{background:var(--p);border:2px solid var(--t);padding:1.1rem 1.2rem 1.2rem;margin-top:1rem}.tx label{font-size:1.1rem}.tx .nota{margin-top:.5rem}
.ob{font:700 .9rem DM,sans-serif;background:var(--t);color:#e6e4dc;padding:.15em .5em;margin-left:.5em}
.k .r{flex-wrap:wrap}.enl{display:block;margin-top:1.4rem;border-top:1px solid var(--t);padding-top:1rem}summary b{min-width:min(100%,8rem)}summary{flex-wrap:wrap}details.q summary span{white-space:normal!important;flex:0 1 auto;min-width:0;max-width:100%}.lis{padding-left:1.3rem;margin:.8rem 0 0}.lis li{margin:.45rem 0;max-width:66ch}
#alerta{position:sticky;top:0;z-index:20;background:#9b1c1c;color:#fff;padding:.8rem 1.1rem;text-align:center;font-weight:700}
.ya a.li{font-weight:700;display:inline-flex;align-items:center;min-height:44px}td a,th a{display:inline-flex;align-items:center;min-height:44px}
details.tr summary{text-decoration:underline;text-underline-offset:.2em}#x .avi,.avi{font-weight:700;margin-top:.4rem}.avi:empty{display:none}details.q>.b{padding:1rem 1.1rem 0}#sirven{background:#e6e4dc;padding:.9rem 1.1rem;margin-top:1.3rem}#sirven p{margin:.3rem 0}
@media(max-width:47.5em){.dia{grid-template-columns:minmax(0,1fr);gap:.6rem;min-height:330px;align-content:center;padding:1.3rem}.dia img{height:70px;width:auto;max-width:50%;order:-1}#sub{min-height:7.4rem}.ctl #num{margin-left:0}.k .r{margin-left:0}
.top{position:static}.top .f{flex-wrap:wrap;overflow:visible}.top a{min-height:44px;text-decoration:underline}.top a:last-child{margin-left:0}html{scroll-padding-top:12px}
table,tbody,tr,td,th{display:block;min-width:0;width:auto!important}table{background:none}thead{display:none}tbody tr{background:var(--p);border:2px solid var(--t);margin-bottom:.8rem;padding:.5rem 0}tr.g{padding:0}td,th{border:0;padding:.3rem 1rem}.g th{padding:.7rem 1rem}td::before{content:attr(data-l) ": ";font-weight:700}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
js=r'''
const G=__G__,T=__T__,P=__P__,F=__F__,C=__C__,Q=__Q__,X=__X__;
const $=i=>document.getElementById(i),E=(t,o={},...h)=>{const e=Object.assign(document.createElement(t),o);e.append(...h.filter(x=>x!=null));return e};
const KA='anomala-awesome-v1',KT='anomala-textos-v1',KL='anomala-lista-v1',KR='anomala-respuestas-v1',KB='anomala-borrador-v1';
/* guardar: siempre relee antes, para que dos pestañas no se pisen; si falla, avisa */
const mem={},ls={g:(k,d)=>{try{const v=localStorage.getItem(k);return mem[k]??(v?JSON.parse(v):d)}catch(e){return mem[k]??d}},
 s:(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));delete mem[k];$('alerta').hidden=true;return true}catch(e){mem[k]=v;$('alerta').hidden=false;return false}},
 c:(k,id,v)=>{const d=ls.g(k,{});if(v===undefined)delete d[id];else d[id]=v;return ls.s(k,d)}};
const oyen=[];addEventListener('storage',e=>oyen.forEach(f=>f(e.key)));
function copiado(b,t){b.dataset.t??=b.textContent;b.textContent=t;clearTimeout(b._r);b._r=setTimeout(()=>b.textContent=b.dataset.t,2200)}
async function copiar(t,b){let ok=true;try{await navigator.clipboard.writeText(t)}catch(_){const x=E('textarea',{value:t});document.body.append(x);x.select();ok=document.execCommand('copy');x.remove();b.focus()}copiado(b,ok?'Copiado':'No se pudo copiar');return ok}
async function mandar(t){if(navigator.share&&matchMedia('(pointer:coarse)').matches){try{await navigator.share({text:t});return}catch(e){if(e.name==='AbortError')return}}open('https://wa.me/?text='+encodeURIComponent(t),'_blank','noopener')}
/* dos toques para lo que borra o reemplaza */
function seguro(b,pide,f){b.addEventListener('click',()=>{if(b._s){clearTimeout(b._s);b._s=0;b.textContent=b._t;f()}else{b._t=b.textContent;b.textContent=pide;b._s=setTimeout(()=>{b._s=0;b.textContent=b._t},5000)}})}
const faltan=v=>(v.match(/\[[^\[\]]*\]/g)||[]).length,sueltos=v=>/[\[\]]/.test(v.replace(/\[[^\[\]]*\]/g,''));
/* un toque dentro de un corchete lo selecciona entero, listo para escribir encima */
function corchetes(a){a.addEventListener('click',()=>{const p=a.selectionStart;if(p!==a.selectionEnd)return;const v=a.value,i=v.lastIndexOf('[',p-1),f=v.indexOf(']',p);if(i<0||f<0||v.slice(i+1,p).includes(']')||v.slice(p,f).includes('['))return;a.setSelectionRange(i,f+1)})}
function cuenta(a,max,n,q){const m=a.value.length,k=faltan(a.value);n.textContent=m+(max?' de '+max:'')+' caracteres'+(max&&m>max?'. Sobran '+(m-max)+'.':'');n.className=max&&m>max?'m':'';q.textContent=k?(k==1?'Falta 1 dato':'Faltan '+k+' datos'):sueltos(a.value)?'Quedó un corchete suelto: bórrenlo':'Sin datos pendientes'}

/* ---- guía ---- */
(()=>{const au=$('au'),dib=JSON.parse($('dib').textContent);let n=0,sub=true,quiere=false,cambia=false,vel=1,fin=false;
 const cap=()=>{const c=G[n].c.filter(x=>x[0]<=au.currentTime+.05).pop()||G[n].c[0];if($('subt').textContent!==c[2])$('subt').textContent=c[2];$('bi').style.width=(au.duration?au.currentTime/au.duration*100:0)+'%'};
 const pinta=()=>{$('play').textContent=quiere?'Pausar':fin?'Escuchar de nuevo':(n||au.currentTime>.1?'Seguir':'Escuchar')};
 const ir=(i,s)=>{n=i;fin=false;const g=G[n];$('dt').textContent=g.t;$('ds').textContent=g.s;$('dp').replaceChildren(...g.p.map(x=>E('li',{textContent:x})));$('di').src=dib[g.d];$('num').textContent=(n+1)+' de '+G.length;
  $('irs').hidden=!g.ir;if(g.ir){$('irs').href='#'+g.ir[0];$('irs').textContent=g.ir[1]}$('err').hidden=true;
  $('ant').disabled=!n;$('sig').disabled=n==G.length-1;cambia=true;au.src='audio/'+(n+1)+'.mp3?v=3';au.playbackRate=vel;cap();if(s)toca();else pinta()};
 const toca=()=>{quiere=true;fin=false;au.play().then(()=>{$('err').hidden=true;cambia=false}).catch(e=>{if(e.name!=='AbortError'){quiere=false;$('err').hidden=false;pinta()}});pinta()};
 const boton=()=>{if(quiere){quiere=false;au.pause();pinta()}else if(fin)ir(0,true);else toca()};
 $('play').onclick=boton;$('oir').onclick=()=>{$('deck').scrollIntoView({block:'start'});if(!quiere)boton()};
 $('ant').onclick=()=>ir(n-1,quiere);$('sig').onclick=()=>ir(n+1,quiere);
 $('irs').onclick=()=>{if(quiere){quiere=false;au.pause();pinta()}};
 $('cc').onclick=e=>{sub=!sub;e.target.textContent=sub?'Ocultar subtítulos':'Ver subtítulos';$('sub').hidden=!sub};
 $('vel').onchange=e=>{vel=+e.target.value;au.defaultPlaybackRate=au.playbackRate=vel};
 au.ontimeupdate=cap;au.onplaying=()=>{cambia=false;quiere=true;pinta()};
 au.onpause=()=>{if(quiere&&!cambia&&!au.ended){quiere=false;pinta()}};
 au.onended=()=>{if(n<G.length-1)ir(n+1,true);else{quiere=false;fin=true;pinta()}};
 const alto=()=>{const D=document.querySelector('.dia'),S=$('sub');D.style.minHeight=S.style.minHeight='';let a=0,b=0;const t0=$('subt').textContent;
  G.forEach(g=>{$('dt').textContent=g.t;$('ds').textContent=g.s;$('dp').replaceChildren(...g.p.map(x=>E('li',{textContent:x})));$('irs').hidden=!g.ir;if(g.ir)$('irs').textContent=g.ir[1];a=Math.max(a,D.offsetHeight);g.c.forEach(c=>{$('subt').textContent=c[2];b=Math.max(b,S.offsetHeight)})});
  D.style.minHeight=a+'px';if(b)S.style.minHeight=b+'px';const g=G[n];$('dt').textContent=g.t;$('ds').textContent=g.s;$('dp').replaceChildren(...g.p.map(x=>E('li',{textContent:x})));$('irs').hidden=!g.ir;if(g.ir)$('irs').textContent=g.ir[1];$('subt').textContent=t0};
 ir(0);alto();document.fonts.ready.then(alto);let aw=innerWidth;addEventListener('resize',()=>{if(innerWidth!==aw){aw=innerWidth;alto()}});$('tra').append(...G.map(g=>E('p',{},E('strong',{textContent:g.t+'. '}),g.v)))})();

/* ---- fechas ---- */
const dia=864e5,fl=d=>d.toLocaleDateString('es-AR',{day:'numeric',month:'long',year:'numeric'}),cero=d=>new Date(d.getFullYear(),d.getMonth(),d.getDate()),falta=(d,h)=>Math.round((cero(d)-cero(h))/dia),dd=n=>n==0?'hoy':n==1?'mañana':'en '+n+' días';
function estado(x){const h=new Date();if(x.r=='siempre')return{a:1,g:'Siempre abierto',t:x.f};
 if(x.r=='mensual'){if(h.getDate()<=10){const z=new Date(h.getFullYear(),h.getMonth(),10);return{a:1,u:1,g:'Cierra '+dd(falta(z,h)),t:'Este mes recibe hasta el '+fl(z)+'.'}}
  const a=new Date(h.getFullYear(),h.getMonth()+1,1);return{a:0,g:'Abre '+dd(falta(a,h)),t:'Recibe del 1 al 10 de '+a.toLocaleDateString('es-AR',{month:'long',year:'numeric'})+'. Pueden ir preparando todo desde ahora.'}}
 const z=new Date(x.c);return z<h?{a:-1,g:'Cerrado',t:'Cerró el '+fl(z)+'. Miren el link para saber si hay una nueva edición.'}:{a:1,u:falta(z,h)<=30,g:'Cierra '+dd(falta(z,h)),t:x.f}}
function fechas(){const s={1:[],0:[],'-1':[]};F.forEach(x=>{const e=estado(x);s[e.a].push(E('li',{},E('span',{className:'d'+(e.u?' ap':''),textContent:e.g}),E('h4',{textContent:x.n}),E('span',{textContent:x.m}),E('span',{textContent:e.t}),E('span',{textContent:x.q}),x.r=='mensual'?E('a',{className:'li',href:'#postular',textContent:'Prepararlo paso a paso'}):E('a',{className:'li',href:x.u,target:'_blank',rel:'noopener',textContent:'Ver la página del fondo'})))});
 $('ya').replaceChildren(...[[1,'Abiertos ahora'],[0,'Abren pronto'],[-1,'Ya cerraron']].filter(([k])=>s[k].length).flatMap(([k,t])=>[E('h3',{textContent:t}),E('ul',{className:'ya'},...s[k])]));
 const e=estado(F[0]);$('cuando').textContent=e.g+'. '+e.t;$('hoy').textContent=e.a==1?'Hoy ya se puede enviar. '+e.t:'Todavía no lo envíen: '+e.g.toLowerCase()+'. Solo leen lo que llega del 1 al 10 de cada mes. Guarden acá los textos en inglés y vuelvan ese día.'}
fechas();document.addEventListener('visibilitychange',()=>{if(!document.hidden)fechas()});

/* ---- postularse: preguntas -> textos ---- */
(()=>{const R={},W={};const val=id=>(ls.g(KA,{})[id]||'').trim();
 const arma=p=>p.replace(/\{(\w+)\}/g,(_,id)=>{let v=val(id);if(!v)return '['+Q.find(q=>q[0]==id)[1].replace(/[¿?]/g,'').toLowerCase()+']';v=v[0].toUpperCase()+v.slice(1);return /[.!?…]$/.test(v)?v:v+'.'});
 const cabeza=()=>{const n=Q.filter(q=>val(q[0])).length;$('nq').textContent=n+' de '+Q.length+' contestadas'};
 Q.forEach(([id,l,h,t])=>{const a=E(t=='area'?'textarea':'input',{id:'q-'+id,value:val(id)});if(t!='area')a.type='text';a.setAttribute('aria-describedby','qh-'+id);const av=E('small',{className:'avi'});av.setAttribute('role','status');a.oninput=()=>{ls.c(KA,id,a.value);cabeza();X.forEach(x=>W[x[0]].datos());const v=X.map((x,i)=>x[4].includes('{'+id+'}')&&W[x[0]].viejo()?i+1:0).filter(Boolean);av.textContent=v.length?'Este cambio no entró en '+(v.length>1?'los textos ':'el texto ')+v.join(' y ')+', porque ya lo editaron a mano. Cámbienlo también ahí.':''};R[id]=a;
  $('pq').append(E('div',{className:'i'+(t=='area'?' an':'')},E('label',{htmlFor:a.id,textContent:l}),E('small',{id:'qh-'+id,textContent:h}),a,av))});
 X.forEach(([id,l,h,max,p],i)=>{const a=E('textarea',{id:'x-'+id}),n=E('span'),q=E('span'),en=E('textarea',{id:'e-'+id,lang:'en'}),n2=E('span'),q2=E('span'),nota=E('p',{className:'nota'}),cp=E('button',{type:'button',className:'fu',textContent:'Copiar en inglés'}),tr=E('button',{type:'button',textContent:'Traducir al inglés'}),re=E('button',{type:'button',textContent:'Rearmar con mis respuestas'}),un=E('button',{type:'button',textContent:'Recuperar mi versión'});
  cp.setAttribute('aria-label','Copiar en inglés: '+l);tr.setAttribute('aria-label','Traducir al inglés: '+l);const mano=()=>ls.g(KA,{})['x_'+id],ant=()=>ls.g(KA,{})['y_'+id];
  const ingles=()=>{cuenta(en,max,n2,q2);q2.textContent=en.value.trim()?q2.textContent:'Falta la versión en inglés'},u=()=>{cuenta(a,null,n,q);ingles();const m=mano()!==undefined;nota.textContent=m?'Ya lo editaron a mano: las respuestas nuevas no entran solas.':'';nota.hidden=!m;re.hidden=!m;un.hidden=m||ant()===undefined};
  en.value=ls.g(KA,{})['en_'+id]??(id=='a1'?'Teddy Movement: dancing among stuffed toys':'');en.oninput=()=>{ls.c(KA,'en_'+id,en.value);ls.c(KA,'b_'+id,a.value);ingles()};corchetes(en);
  W[id]={a,en,u,viejo:()=>{const g=ls.g(KA,{})['g_'+id];return mano()!==undefined&&g!==undefined&&g!==arma(p)},viejoEn:()=>{const b=ls.g(KA,{})['b_'+id];return !!en.value.trim()&&b!==undefined&&b!==a.value},datos(){if(document.activeElement!==en){const v=ls.g(KA,{})['en_'+id];if(v!==undefined)en.value=v}if(mano()===undefined)a.value=arma(p);else if(document.activeElement!==a)a.value=mano();u()}};
  a.oninput=()=>{ls.c(KA,'x_'+id,a.value);ls.c(KA,'g_'+id,arma(p));u()};corchetes(a);cp.onclick=()=>en.value.trim()?copiar(en.value,cp):(copiado(cp,'Primero péguenlo en inglés'),en.focus());
  tr.onclick=()=>{navigator.clipboard?.writeText(a.value).catch(()=>{});open('https://translate.google.com/?sl=es&tl=en&op=translate&text='+encodeURIComponent(a.value),'_blank','noopener')};
  seguro(re,'¿Seguro? Toquen otra vez',()=>{ls.c(KA,'y_'+id,a.value);ls.c(KA,'x_'+id);W[id].datos()});un.onclick=()=>{ls.c(KA,'x_'+id,ant());ls.c(KA,'y_'+id);W[id].datos()};
  const lb=E('label',{htmlFor:a.id,textContent:(i+1)+'. '+l});a.setAttribute('aria-describedby','xh-'+id);
  $('px').append(E('div',{className:'tx'},lb,h?E('small',{id:'xh-'+id,textContent:h}):null,a,E('div',{className:'k'},n,q),nota,E('div',{className:'lin'},tr,re,un),E('label',{htmlFor:en.id,textContent:'En inglés',className:'enl'}),E('small',{id:'eh-'+id,textContent:'Peguen acá la traducción. Queda guardada hasta el día de enviar.'+(max?' El formulario acepta hasta '+max+' caracteres.':'')}),en,E('div',{className:'k'},n2,q2),E('div',{className:'lin'},cp)));W[id].datos()});
 const ult=E('div',{className:'tx'},E('b',{textContent:(X.length+1)+'. REQUIRED: (Yes/No) I confirm that I am not applying to cover my personal medical needs…'}),E('small',{textContent:'Pide confirmar que la plata no es para gastos personales, como salud, alquiler o arreglos de la casa. Si es así, escriban «Yes».'}));$('px').append(ult);
 const todo=()=>X.map(([id,l],i)=>(i+1)+'. '+l+'\n'+W[id].a.value+(W[id].en.value.trim()?'\n\nEN INGLÉS:\n'+W[id].en.value:'')).join('\n\n');
 const resumen=()=>{const l=X.map(([id,t,,max])=>{const a=W[id].a.value,e=W[id].en.value,m=[];if(faltan(a)||sueltos(a))m.push('faltan datos');if(W[id].viejo())m.push('cambiaron una respuesta que no entró en este texto');if(W[id].viejoEn())m.push('cambió el español: revisen el inglés');if(!e.trim())m.push('falta pasarlo al inglés');else if(faltan(e)||sueltos(e))m.push('el inglés tiene datos sin completar');if(max&&e.length>max)m.push('el inglés se pasa por '+(e.length-max)+' caracteres');return m.length?E('li',{},E('a',{href:'#x-'+id,textContent:t}),': '+m.join(', ')+'.'):null}).filter(Boolean);$('res1').textContent=l.length?'Antes de enviar, todavía falta:':'No falta ningún dato. Ahora léanlos una vez más, en voz alta.';$('res2').replaceChildren(...l)};
 cabeza();resumen();$('postular').addEventListener('input',resumen);$('postular').addEventListener('click',()=>setTimeout(resumen));
 $('ct').onclick=e=>copiar(todo(),e.target);$('ws').onclick=()=>mandar('Hola Sofi, este es el pedido para Awesome Disability. ¿Me ayudás a revisarlo y pasarlo al inglés?\n\n'+todo());
 oyen.push(k=>{if(k!==KA)return;Q.forEach(q=>{if(document.activeElement!==R[q[0]])R[q[0]].value=ls.g(KA,{})[q[0]]??''});X.forEach(x=>W[x[0]].datos());cabeza();resumen()})})();

/* ---- textos para otros fondos ---- */
(()=>{const L=$('tx');T.forEach(([tt,xs])=>{const c=E('div',{className:'c'});xs.forEach(([id,l,h,max,lang,ini])=>{
  const D=()=>ls.g(KT,{}),a=E('textarea',{id:'t-'+id,value:D()[id]??ini}),n=E('span'),q=E('span'),cp=E('button',{type:'button',textContent:'Copiar'}),rv=E('button',{type:'button',textContent:'Volver al borrador'}),un=E('button',{type:'button',textContent:'Recuperar mi versión'});a.setAttribute('aria-describedby','h-'+id);cp.setAttribute('aria-label','Copiar: '+l);corchetes(a);
  const u=()=>{cuenta(a,max,n,q);rv.hidden=a.value===ini;un.hidden=a.value!==ini||D()['y_'+id]===undefined};u();
  a.oninput=()=>{ls.c(KT,id,a.value);u()};cp.onclick=()=>copiar(a.value,cp);
  seguro(rv,'¿Seguro? Toquen otra vez',()=>{ls.c(KT,'y_'+id,a.value);ls.c(KT,id);a.value=ini;u()});un.onclick=()=>{a.value=D()['y_'+id];ls.c(KT,id,a.value);ls.c(KT,'y_'+id);u()};
  oyen.push(k=>{if(k===KT&&document.activeElement!==a){a.value=D()[id]??ini;u()}});
  c.append(E('div',{className:'i'},E('label',{htmlFor:'t-'+id,textContent:l}),E('small',{id:'h-'+id,textContent:h}),a,E('div',{className:'k'},n,q,E('span',{className:'r'},rv,un,cp))))});
  L.append(E('details',{className:'q'},E('summary',{},E('b',{textContent:tt}),E('span',{textContent:xs.length+(xs.length==1?' texto':' textos')})),c))})})();

/* ---- datos del grupo ---- */
(()=>{const R=[];P.forEach(([t,a,qs],i)=>{const sp=E('span'),c=E('div',{className:'c'},E('p',{textContent:a}));
 qs.forEach(([id,l,h,tipo,x])=>{const f=tipo=='sel'?E('select',{id},...x.map(v=>E('option',{value:v,textContent:v||'Elegir'}))):tipo=='area'?E('textarea',{id}):E('input',{id,type:'text'});f.value=ls.g(KL,{})[id]??'';if(h)f.setAttribute('aria-describedby',id+'-h');
  f.addEventListener('input',()=>{ls.c(KL,id,f.value);n()});oyen.push(k=>{if(k===KL&&document.activeElement!==f){f.value=ls.g(KL,{})[id]??'';n()}});c.append(E('div',{className:'i'},E('label',{htmlFor:id,textContent:l}),h?E('small',{id:id+'-h',textContent:h}):null,f))});
 if(!i)c.append(E('div',{id:'sirven',role:'status'}));$('L').append(E('details',{className:'q'},E('summary',{},E('b',{textContent:t}),sp),c));R.push([sp,qs])});
 const val=q=>$(q[0]).value.trim();
 function n(){R.forEach(([s,q])=>{const c=q.filter(val).length;s.textContent=c?c+' de '+q.length:''});
  const z=$('zona').value,o=[];if(!z){$('sirven').replaceChildren(E('p',{textContent:'Elijan dónde trabajan para ver qué fondos mirar.'}));return}
  o.push('En todo el país: Instituto Nacional del Teatro y Fondo Nacional de las Artes.');o.push('Mecenazgo sirve si el proyecto se hace en la Ciudad de Buenos Aires.');
  if(/Ciudad|los dos/.test(z))o.push('Con domicilio en la Ciudad: Prodanza, Proteatro y Fondo Metropolitano.');if(/Provincia de|los dos/.test(z))o.push('En la Provincia: CPTI. Pregunten si sigue activo.');
  if($('cbu').value=='No'&&/Ciudad|los dos/.test(z))o.push('Para Prodanza y Fondo Metropolitano hace falta una cuenta bancaria: no pagan a billeteras virtuales.');
  $('sirven').replaceChildren(E('b',{textContent:'Para mirar cuando abran'}),...o.map(x=>E('p',{textContent:x})))}n();
 const tx=()=>P.map(([t,,q])=>[t,q.filter(val)]).filter(x=>x[1].length).map(([t,q])=>'## '+t+'\n'+q.map(x=>'- '+x[1]+'\n  '+val(x)).join('\n')).join('\n\n');
 document.querySelectorAll('.cl').forEach(b=>b.onclick=()=>{const t=tx();t?copiar(t,b):copiado(b,'Todavía no hay datos')});document.querySelectorAll('.wl').forEach(b=>b.onclick=()=>{const t=tx();t?mandar(t):copiado(b,'Todavía no hay datos')})})();

/* ---- respuestas que se repiten ---- */
(()=>{const on=!!(C.form&&C.hoja);let R=[],edita=null,ver=null;const cl=s=>s.trim().toLowerCase(),vivas=()=>{const m=new Map();R.forEach(r=>{m.delete(cl(r.p));m.set(cl(r.p),r)});return[...m.values()].reverse().filter(r=>r.r.trim())};
 const bor=()=>ls.s(KB,{p:$('rp').value,r:$('rr').value,q:$('rq').value}),limpia=()=>{$('rp').value=$('rr').value='';edita=null;bor()};
 const b0=ls.g(KB,{});$('rp').value=b0.p||'';$('rr').value=b0.r||'';$('rq').value=b0.q||'';
 const enviar=async r=>{if(!on){const l=ls.g(KR,[]).filter(x=>cl(x.p)!==cl(r.p)&&(!edita||cl(x.p)!==cl(edita)));if(r.r)l.push(r);const ok=ls.s(KR,l);R=l;pinta();return ok}
  const uno=async x=>{const d=new FormData();d.append(C.e[0],x.p);d.append(C.e[1],x.r);d.append(C.e[2],x.q);await fetch('https://docs.google.com/forms/d/e/'+C.form+'/formResponse',{method:'POST',mode:'no-cors',body:d})};
  await uno(r);if(edita&&cl(edita)!==cl(r.p))await uno({p:edita,r:'',q:r.q});for(let i=0;i<5;i++){await new Promise(z=>setTimeout(z,1500));await leer();const v=R.filter(x=>cl(x.p)===cl(r.p)).pop();if(v&&v.r===r.r)return true}return null};
 const pinta=()=>{const l=vivas();$('rs').replaceChildren(...(l.length?l.map(r=>{const b=E('button',{type:'button',textContent:'Copiar'}),e=E('button',{type:'button',textContent:'Cambiar'}),x=E('button',{type:'button',textContent:'Borrar'});[b,e,x].forEach(k=>k.setAttribute('aria-description',r.p));b.onclick=()=>copiar(r.r,b);
   const carga=()=>{edita=r.p;$('rp').value=r.p;$('rr').value=r.r;bor();$('rr').focus()};e.onclick=()=>{if($('rr').value.trim()&&$('rr').value!==r.r&&!e._s){e._s=1;e.textContent='Hay algo sin guardar. ¿Reemplazar?';setTimeout(()=>{e._s=0;e.textContent='Cambiar'},5000)}else carga()};
   seguro(x,'¿Borrar? Toquen otra vez',async()=>{edita=null;await enviar({p:r.p,r:'',q:''})});return E('li',{},E('h3',{textContent:r.p}),E('p',{textContent:r.r}),E('small',{textContent:[r.q,r.f].filter(Boolean).join(', ')}),E('span',{className:'lin',style:'margin:0'},b,e,x))}):[E('li',{textContent:'Todavía no hay respuestas guardadas. La primera puede ser «Desde cuándo trabajamos».'})]))};
 async function leer(){if(!on){R=ls.g(KR,[]);pinta();return}try{const t=await(await fetch('https://docs.google.com/spreadsheets/d/'+C.hoja+'/gviz/tq?tqx=out:json&headers=1&_='+Date.now())).text();const j=JSON.parse(t.slice(t.indexOf('{'),t.lastIndexOf('}')+1));R=j.table.rows.map(x=>x.c||[]).filter(c=>c[1]&&c[1].v).map(c=>({f:((c[0]&&c[0].f)||'').split(' ')[0],p:String(c[1].v),r:String((c[2]&&c[2].v)||''),q:String((c[3]&&c[3].v)||'')}));$('est').textContent='Estas respuestas las ve todo el grupo.';pinta()}catch(e){$('est').textContent='No pudimos leer las respuestas guardadas. Revisen la conexión y recarguen la página.'}}
 $('pub').textContent=on?'Estas respuestas son públicas para quien tenga el link. No guarden documentos, datos del banco, teléfonos personales ni datos de salud.':'Por ahora se guardan solo en este aparato: el resto del grupo no las ve. No guarden documentos, datos del banco ni datos de salud.';
 $('fr').addEventListener('input',()=>{ver=null;$('rg').textContent='Guardar respuesta';bor()});
 $('fr').onsubmit=async e=>{e.preventDefault();const r={p:$('rp').value.trim(),r:$('rr').value.trim(),q:$('rq').value.trim(),f:new Date().toLocaleDateString('es-AR')},b=$('rg');if(!r.p||!r.r){$('ok').textContent='Falta escribir '+(r.p?'la respuesta':'la pregunta')+'.';$(r.p?'rr':'rp').focus();return}
  const ya=vivas().find(x=>cl(x.p)===cl(r.p));if(ya&&(!edita||cl(edita)!==cl(r.p))&&ver!==r.p){ver=r.p;b.textContent='Sí, reemplazar';$('ok').textContent='Ya hay una respuesta para esa pregunta: «'+ya.r.slice(0,80)+'». ¿La reemplazan?';return}
  ver=null;b.textContent='Guardar respuesta';b.disabled=true;$('ok').textContent='Guardando…';try{const k=await enviar(r);$('ok').textContent=k?(on?'Guardado para todo el grupo.':'Guardado en este aparato.'):k===null?'Se envió, pero todavía no aparece. Recarguen en un minuto para comprobarlo. Su texto sigue acá.':'No se pudo guardar en este aparato. Copien su texto antes de cerrar.';if(k)limpia()}catch(x){$('ok').textContent='No se pudo guardar. Su texto sigue en el formulario: prueben de nuevo.'}b.disabled=false};
 oyen.push(k=>{if(k===KR)leer()});leer()})();
'''
b64=lambda n:"data:image/png;base64,"+base64.b64encode(open(d+'/src/'+n+'.png','rb').read()).decode()
J=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
for k,v in (('__G__',G),('__T__',T),('__P__',P),('__F__',F),('__C__',CFG),('__Q__',Q),('__X__',X)): js=js.replace(k,J(v))
h=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Anómala: fondos</title><style>{css}</style></head><body>
<p id="alerta" role="alert" hidden>No se está guardando lo que escriben. Copien su texto antes de cerrar la página.</p>
<nav class="top" aria-label="Secciones"><div class="f"><a href="#postular">Postularse</a><a href="#fechas">Fechas</a><a href="#textos">Textos</a><a href="#respuestas">Respuestas</a><a href="#lista">Datos</a><a href="../">Ver la página</a></div></nav>
<main>
<section class="f ini" id="guia"><h1>Cómo pedir un fondo</h1><p class="b">Una página para el grupo de Anómala. Los ayuda a pedir plata para un proyecto, paso a paso. Pueden frenar y seguir otro día.</p>
<div class="lin"><button class="fu gr" id="oir">Escuchar la guía</button><a class="bt gr" href="#postular">Empezar</a></div>
<div id="deck" role="region" aria-label="Guía con voz"><div class="dia"><div><h3 id="dt"></h3><p class="s" id="ds"></p><ul id="dp"></ul><a class="bt" id="irs" style="margin-top:1rem" href="#postular"></a></div><img id="di" alt=""></div><div id="sub"><span id="subt"></span></div><div id="barra"><i id="bi"></i></div>
<div class="ctl"><button class="fu" id="play">Escuchar</button><button id="ant">Anterior</button><button id="sig">Siguiente</button><button id="cc">Ocultar subtítulos</button><select id="vel" aria-label="Velocidad de la voz" style="width:auto;min-height:44px"><option value=".8">Más lento</option><option value="1" selected>Velocidad normal</option><option value="1.25">Más rápido</option></select><span id="num"></span></div></div>
<audio id="au" preload="auto"></audio><p id="err" class="b" role="alert" hidden>No se pudo reproducir la voz. Pueden leer el texto completo acá abajo.</p>
<details class="tr"><summary>Leer la guía completa</summary><div id="tra"></div></details></section>

<section class="f" id="postular"><h2>Empiecen por este: Awesome Disability</h2><p class="b">Da 1.000 dólares para un proyecto. No pide estar registrados como asociación en el formulario, pero tampoco aclara si acepta grupos: conviene que firme una persona.</p><p class="b"><strong id="cuando"></strong></p>
<div class="av"><strong>Antes de empezar, háblenlo en el grupo</strong><p>Este fondo es para proyectos liderados por personas con discapacidad que benefician a otras personas con discapacidad. Van a tener que contar cómo se toman las decisiones en Anómala. Si hoy no es así, avísenle a Sofi antes de seguir.</p></div>
<div class="paso" id="paso1"><h3>Paso 1. Contesten en español</h3><p class="b">Con una frase alcanza. Se guarda solo en este aparato mientras escriben. No pongan documentos, datos del banco ni datos de salud.</p><p class="b" id="nq" role="status"></p><div class="pr" id="pq"></div></div>
<div class="paso" id="paso2"><h3>Paso 2. Lean los textos y háganlos suyos</h3><div class="av"><strong>Estos textos son un comienzo. Ustedes los pueden hacer mucho mejor.</strong><p>Los escribió una inteligencia artificial a partir del PDF de la compañía, con sus respuestas. No estuvo en los ensayos ni conoce a las personas. Léanlos en voz alta y cambien todo lo que no suene a ustedes.</p></div><p class="b">Cada título es la pregunta tal como aparece en el formulario. El proyecto de ejemplo es Teddy Movimiento: si eligen otro, cambien el título y la descripción.</p><p class="b">El fondo pide las respuestas <strong>en inglés</strong>. Pueden mandarle todo a Sofi con el botón del final, o usar «Traducir al inglés», que abre el traductor de Google. Peguen cada traducción en su lugar: queda guardada. Alguien que sepa inglés tiene que leerla antes de enviar.</p><div id="px"></div>
<div class="lin" style="margin-top:1.4rem"><button class="fu" id="ws">Mandar todo a Sofi</button><button id="ct">Copiar todo el pedido</button></div><p class="b">«Mandar todo a Sofi» abre WhatsApp o el menú para compartir. Elijan a Sofi y envíen el mensaje.</p></div>
<div class="paso" id="paso3"><h3>Paso 3. Péguenlo en el formulario</h3><p class="b"><strong id="hoy"></strong></p><p class="b" id="res1" role="status"></p><ul class="lis" id="res2"></ul>
<ol class="lis"><li>Abran el formulario con el botón de abajo. Dejen esta página abierta.</li><li>Escriban el nombre y el mail de quien firma. Revisen bien el mail: ahí les contestan. El teléfono y el sitio web pueden quedar vacíos.</li><li>Toquen «Copiar en inglés» en cada texto y péguenlo en la pregunta que tiene el mismo título.</li><li>Las fotos son opcionales. Suban solo las que tengan permiso de todas las personas que aparecen, y descríbanlas en la pregunta 5.</li><li>Pidan a otra persona que lo lea y guarden una copia. Recién ahí, envíenlo.</li></ol>
<div class="lin"><a class="bt fu gr" href="https://www.awesomefoundation.org/es/submissions/new?chapter=disability" target="_blank" rel="noopener">Abrir el formulario de Awesome</a></div><a class="arr" href="#guia">Volver arriba</a></div></section>

<section class="f" id="fechas"><h2>Fechas de todos los fondos</h2><p class="b">Los días se calculan solos cada vez que abren la página.</p><div id="ya"></div>
<details class="q" style="margin-top:2rem"><summary><b>Los demás fondos</b><span>Hoy cerrados o sin fecha</span></summary><p class="b">Relevado el 19 de diciembre de 2026. «Cerrado» habla de la última edición: todavía no hay fechas nuevas confirmadas. Montos y condiciones pueden cambiar: antes de presentarse, lean las bases.</p><div class="t"><table><thead><tr><th>Fondo</th><th>Cuándo</th><th>Monto</th><th>Qué tener en cuenta</th></tr></thead><tbody>{filas}</tbody></table></div></details><a class="arr" href="#guia">Volver arriba</a></section>
<section class="f" id="textos"><h2>Textos para otros fondos</h2><p class="b">No los necesitan para Awesome. Son borradores en español para cuando abran los demás. Toquen un dato [entre corchetes] y escriban encima. Lo que editen se guarda solo en este aparato.</p><div id="tx"></div></section>
<section class="f" id="respuestas"><h2>Respuestas que se repiten</h2><p class="b">Si una pregunta aparece en varios fondos, guárdenla acá para no escribirla de nuevo.</p><p class="b"><strong id="pub"></strong></p>
<div id="res"><form id="fr" novalidate><div class="i"><label for="rp">Pregunta</label><small id="rph">Por ejemplo: «Desde cuándo trabajamos» o «Antecedentes del grupo».</small><input id="rp" maxlength="200" aria-describedby="rph"></div><div class="i"><label for="rr">Respuesta</label><textarea id="rr" rows="5"></textarea></div><div class="i"><label for="rq">Quién la escribió (opcional)</label><input id="rq" maxlength="60"></div><button class="fu" id="rg">Guardar respuesta</button><p id="ok" role="status"></p></form><div><ul id="rs"></ul><p id="est" role="status"></p></div></div></section>
<section class="f" id="lista"><h2>Datos del grupo, para más adelante</h2><p class="b">Tampoco los necesitan para Awesome. Sirven para completar la página de Anómala y para los otros fondos. Abran un tema, contesten lo que sepan y dejen el resto vacío.</p><p class="b"><strong>No escriban acá</strong> números de DNI, CUIT o CBU, ni diagnósticos o datos de salud.</p><div id="L"></div><div class="lin"><button class="fu wl">Mandar los datos a Sofi</button><button class="cl">Copiar los datos</button></div><a class="arr" href="#guia">Volver arriba</a></section>
</main><footer class="f"><a href="../">Anómala Escénica Sur</a></footer>
<script type="application/json" id="dib">{J({k:b64(k) for k in ('smile','together','glass','shapes')})}</script><script>{js}</script></body></html>'''
h=re.sub(r'\{\{([\w.\-]+woff2)\}\}',lambda x:"data:font/woff2;base64,"+base64.b64encode(open(d+'/src/'+x[1],'rb').read()).decode(),h)
open(d+'/../fondos/index.html','w').write(h);print('fondos',len(h)//1024,'KB')
