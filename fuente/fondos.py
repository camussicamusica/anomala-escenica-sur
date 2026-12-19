import json,re,base64,os,html as H
d=os.path.dirname(os.path.abspath(__file__));rd=lambda p:open(d+'/'+p).read()
t=rd('template.html');font=t[t.index('@font-face'):t.index(':root{')]
v1=rd('lista-v1.html');P=json.loads(re.search(r'const P=(\[.*?\]),K=',v1,re.S)[1]);filas=re.search(r'<tbody>(.*?)</tbody>',v1,re.S)[1]
P=[p for p in P if p[0]!='Textos que piden los fondos'];G=json.loads(rd('guia.json'))
old={x[0]:x for p in json.loads(re.search(r'const P=(\[.*?\]),K=',v1,re.S)[1]) for x in p[2]}
CFG=json.loads(rd('compartido.json')) if os.path.exists(d+'/compartido.json') else {}
# id, título, para qué, límite, idioma, texto
T=[
('Para cualquier fondo',[
 ('sint','Síntesis','Mecenazgo y CCEBA piden hasta 250 caracteres.',250,'es',old['sint'][5]),
 ('desc','Descripción de la compañía','Mecenazgo pide hasta 1.000 caracteres.',1000,'es',old['desc'][5]),
 ('metodo','Cómo trabajamos','Sirve cuando preguntan por la metodología. El límite depende del fondo.',None,'es','Organizamos el trabajo en tres períodos de cuatro meses: investigación, exposición y descanso. En la investigación hacemos pruebas, prácticas e intercambios. En la exposición ensayamos, decidimos cómo mostrar lo que investigamos y producimos las fechas. El descanso es parte del método: deja decantar lo que apareció.\n\nTrabajamos con partituras abiertas: consignas simples que cada intérprete resuelve a su manera. Las decisiones artísticas las toma [quiénes y cómo deciden]. Por ejemplo, en [ensayo o función], [qué propuso alguien del grupo y cómo cambió la obra].'),
 ('acces','Participación y accesibilidad','Central para Awesome Disability. Iberescena también puntúa la inclusión.',None,'es','Partimos de que no es el cuerpo el que discapacita, sino el entorno. Por eso primero adaptamos el espacio, los tiempos y las consignas, y después ensayamos. Integran la compañía [cantidad] personas, de las cuales [cantidad] son personas con discapacidad. Participan como [intérpretes, dirección, música, producción] y deciden sobre [qué cosas].\n\nPara que cada persona pueda trabajar contamos con [apoyos, traslados, horarios, pausas]. Para el público ofrecemos [rampa, señas, función distendida, audiodescripción].'),
 ('bio','Modelo de bio','CCEBA pide hasta 700 caracteres por persona, en tercera persona.',700,'es','[Nombre] es [rol en la compañía]. Se formó en [dónde o con quién] y trabaja desde [año] en [danza, teatro, música, artes visuales]. En Anómala Escénica Sur participa de [obras] y se ocupa de [tarea]. Le interesa [tema o búsqueda]. Antes formó parte de [grupo, obra o espacio].'),
]),
('Un proyecto de ejemplo: Teddy Movimiento',[
 ('proy','El proyecto','Es una obra propia, así que no depende del permiso de otro autor. Awesome admite hasta 2.000 caracteres.',2000,'es','Queremos hacer [cantidad] funciones de Teddy Movimiento en [lugar], entre [mes] y [mes].\n\nEs una obra para un espacio cubierto por cientos de peluches. Empieza con música improvisada, con sintetizadores o piano. A partir de esa música, quienes participan se mueven en relación entre sí y con los peluches, que se vuelven paisaje, soporte y relato. De ese juego salen escenas sobre la ternura, la infancia y la suavidad.\n\nLa interpretan [cantidad] personas con y sin discapacidad. Cada función es distinta, porque parte de lo que propone cada intérprete ese día.\n\nEsperamos a [cantidad] personas por función. Invitamos especialmente a [escuelas, centros de día, familias, vecinas y vecinos]. La entrada será [gratuita, a la gorra, con valor].\n\nAl terminar vamos a tener [registro en video, nuevas fechas, un taller], para que la obra siga circulando.'),
 ('plata','En qué se usa el dinero','Awesome admite hasta 500 caracteres.',500,'es','El aporte paga [monto] de honorarios para las personas que actúan, [monto] de traslados accesibles, [monto] de sonido y [monto] de materiales y lavado de peluches. El resto del costo lo cubrimos con [otra fuente]. Si el total no alcanza, hacemos primero [qué parte].'),
 ('publico','A quiénes llega','INT, Iberescena y Mecenazgo preguntan por el público o el impacto.',None,'es','La propuesta está pensada para [edades y barrios]. Calculamos [cantidad] personas en [cantidad] funciones. Vamos a convocar a través de [organizaciones, escuelas, redes] y a reservar lugares para [a quiénes]. Para saber si funcionó, vamos a registrar [asistencia, comentarios, nuevas invitaciones].'),
]),
('En inglés, para Awesome Disability',[
 ('en1','Quiénes somos (500)','Traducción para el formulario. Revisen que diga lo mismo que su versión en español.',500,'en','Anómala Escénica Sur is an independent dance-theatre company from Argentina. We work with people historically labelled “disabled”, whom we see as multi-abled. We believe it is not the body that disables, but the environment. So we design spaces and scores where each performer can unfold their own abilities. [Who leads the company, and which roles disabled artists hold.]'),
 ('en2','El proyecto (2.000)','Completen los corchetes igual que en la versión en español.',2000,'en','We want to present [number] performances of Teddy Movimiento at [venue], between [month] and [month].\n\nIt takes place in a room whose floor is covered with hundreds of stuffed animals. It opens with improvised music on synthesizers or piano. The performers respond by moving with each other and with the toys, which become landscape, support and story. Scenes of tenderness, childhood and softness emerge from that play.\n\n[Number] performers, with and without disabilities, take part. Every performance is different because it starts from what each performer brings that day. Disabled artists lead by [how they make decisions].\n\nWe expect [number] people at each performance, and we will especially invite [schools, day centres, families, neighbours]. Admission will be [free, pay what you can, ticketed].\n\nAfterwards we will have [a video, new dates, a workshop], so that the piece can keep travelling.'),
 ('en3','El dinero (500)','Son USD 1.000 en total.',500,'en','The $1,000 will pay for [amount] in performers’ fees, [amount] in accessible transport, [amount] in sound and [amount] in materials. We will cover the remaining costs with [other source]. If we cannot raise the rest, we will start with [which part].'),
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
zf=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in Z)
css=font+'''*{box-sizing:border-box;margin:0}[hidden]{display:none!important}html{scroll-behavior:smooth;scroll-padding-top:74px;-webkit-text-size-adjust:100%}
body{background:#e6e4dc;color:#17131f;font:400 1.0625rem/1.55 DM,sans-serif;--t:#211b34;--p:#d8d6ca}
h1,h2,h3,summary{font-family:Plex,monospace;color:var(--t);line-height:1.2;text-wrap:balance}h1{font-size:clamp(1.9rem,4.6vw,3rem)}h2{font-size:clamp(1.6rem,3.2vw,2.2rem)}h3{font-size:1.2rem}
a{color:inherit;text-underline-offset:.2em}.f{width:min(1080px,100% - 2.2rem);margin:auto}.b{max-width:66ch;margin-top:.7rem}section{padding:clamp(2.6rem,6vw,4.5rem) 0 0}
:focus-visible{outline:3px solid #6a5ba0;outline-offset:2px}
.top{position:sticky;top:0;z-index:9;background:var(--t);color:#e6e4dc}.top .f{display:flex;gap:0 1.3rem;overflow-x:auto;scrollbar-width:none}.top a{display:flex;align-items:center;min-height:54px;white-space:nowrap;text-decoration:none}.top a:hover{text-decoration:underline}.top a:last-child{margin-left:auto}
button,.bt{font:700 1rem/1.2 DM,sans-serif;min-height:44px;padding:.5rem 1.1rem;background:var(--p);color:var(--t);border:2px solid var(--t);cursor:pointer}button:hover{background:#fff}.fu{background:var(--t);color:#e6e4dc}.fu:hover{background:#000}button:disabled{opacity:.45;cursor:default}
/* guía */
#deck{margin-top:1.6rem;border:2px solid var(--t);background:var(--p);display:flex;flex-direction:column}
.dia{display:grid;grid-template-columns:7fr 4fr;gap:2rem;align-items:center;min-height:min(56vw,400px);padding:clamp(1.4rem,4vw,3.2rem)}.dia h3{font-size:clamp(1.7rem,4.2vw,3rem)}.dia .s{font-size:1.2rem;margin:.5rem 0 1.2rem}.dia ul{padding-left:1.2rem;font-size:clamp(1.1rem,1.9vw,1.35rem)}.dia li{margin:.35rem 0}.dia img{width:100%;max-height:240px;object-fit:contain}
#sub{background:var(--t);color:#fff;min-height:5.2rem;padding:.8rem 1.2rem;font-size:clamp(1.1rem,2.1vw,1.35rem);line-height:1.4;display:grid;place-items:center;text-align:center}
.ctl{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem;padding:.8rem 1rem}.ctl #num{margin-left:auto}
#barra{height:6px;background:#aaa69c}#barra i{display:block;height:100%;width:0;background:#6a5ba0}
details.tr{margin-top:.8rem}details.tr p{margin:.7rem 0;max-width:68ch}details.tr summary{font:700 1rem DM;cursor:pointer;min-height:44px;display:flex;align-items:center}
/* fechas */
.ya{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.4rem}.ya li{background:var(--p);border:2px solid var(--t);padding:1.1rem 1.2rem;display:flex;flex-direction:column;gap:.35rem}.ya .d{font:700 1.45rem/1.15 Plex,monospace;color:var(--t)}.ya .d.ap{background:var(--t);color:#e6e4dc;padding:.35em .5em}.ya a{margin-top:auto;padding-top:.5rem;font-weight:700}
.t{overflow-x:auto;margin-top:1.2rem}table{border-collapse:collapse;width:100%;min-width:680px;background:var(--p)}td,th{text-align:left;vertical-align:top;padding:.7rem .8rem;border-bottom:1px solid #8f8b96}th[scope=row]{width:27%}.g th{background:var(--t);color:#e6e4dc;font-family:Plex,monospace}
/* textos, lista, respuestas */
.av{background:var(--t);color:#e6e4dc;padding:1.3rem 1.5rem;margin:1.3rem 0}.av strong{font:700 1.25rem/1.3 Plex,monospace;display:block;margin-bottom:.4rem}.av p{max-width:68ch}
details.q{background:var(--p);border:2px solid var(--t);margin-top:.8rem}details.q>summary{cursor:pointer;padding:1rem 1.2rem;font-weight:700;font-size:1.1rem;display:flex;justify-content:space-between;gap:1rem}details.q>summary span{font:400 1rem DM;white-space:nowrap}.c{padding:0 1.2rem 1.4rem}
.i{margin-top:1.4rem}label{font-weight:700;display:block}small{display:block;font-size:.95rem;color:#4a4558;margin:.1rem 0 .35rem}
input,select,textarea{width:100%;font:inherit;color:inherit;padding:.6rem .7rem;background:#fff;border:1px solid #6f6a7c;border-radius:0}textarea{min-height:96px;resize:vertical;field-sizing:content}
.k{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1.1rem;margin-top:.5rem}.k .m{color:#9b1c1c;font-weight:700}.k .r{margin-left:auto;display:flex;gap:.5rem}
.lin{display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center;margin-top:1.2rem}
#res{display:grid;grid-template-columns:5fr 6fr;gap:2rem;margin-top:1.4rem;align-items:start}#res form{background:var(--p);border:2px solid var(--t);padding:.2rem 1.2rem 1.3rem}#res form button{margin-top:1.2rem}
#rs{list-style:none;padding:0}#rs li{border-top:2px solid var(--t);padding:.9rem 0 1.1rem}#rs p{white-space:pre-wrap;margin:.3rem 0 .6rem;overflow-wrap:anywhere}#rs small{margin:0 0 .5rem}
#est,#ok{margin-top:.8rem}footer{padding:3rem 0}
@media(max-width:760px){.dia{grid-template-columns:1fr;gap:1rem;min-height:430px;align-content:center}.dia img{height:96px;width:auto;max-width:60%;order:-1}.ya,#res{grid-template-columns:1fr}.ctl #num{margin-left:0}.k .r{margin-left:0}.top a:last-child{margin-left:0}#sub{min-height:7.4rem}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
js='''
const G=__G__,T=__T__,P=__P__,F=__F__,C=__C__;
const $=i=>document.getElementById(i),E=(t,o={},...h)=>{const e=Object.assign(document.createElement(t),o);e.append(...h.filter(x=>x!=null));return e};
const ls={g:(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},s:(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
async function copiar(t,b){const a=b.textContent;let ok=true;try{await navigator.clipboard.writeText(t)}catch(_){const x=E('textarea',{value:t});document.body.append(x);x.select();ok=document.execCommand('copy');x.remove()}b.textContent=ok?'Copiado':'No se pudo copiar';setTimeout(()=>b.textContent=a,2200)}

/* ---- guía ---- */
(()=>{const au=$('au'),dib=JSON.parse($('dib').textContent);let n=0,sub=true,quiere=false;
 const cap=()=>{const c=G[n].c.filter(x=>x[0]<=au.currentTime+.05).pop()||G[n].c[0];const s=sub?c[2]:'';if($('subt').textContent!==s)$('subt').textContent=s;$('bi').style.width=(au.duration?au.currentTime/au.duration*100:0)+'%'};
 const ir=(i,s)=>{n=i;const g=G[n];$('dt').textContent=g.t;$('ds').textContent=g.s;$('dp').replaceChildren(...g.p.map(x=>E('li',{textContent:x})));$('di').src=dib[g.d];$('num').textContent=(n+1)+' de '+G.length;
  $('ant').disabled=!n;$('sig').disabled=n==G.length-1;const v=au.playbackRate;au.src='audio/'+(n+1)+'.mp3';au.playbackRate=v;cap();if(s)toca()};
 const toca=()=>{quiere=true;au.play().then(()=>$('err').hidden=true).catch(e=>{if(e.name!=='AbortError'){quiere=false;$('err').hidden=false;pinta()}});pinta()};
 const pinta=()=>{$('play').textContent=quiere?'Pausar':(n||au.currentTime>.1?'Seguir':'Escuchar la guía')};
 $('play').onclick=()=>{if(quiere){quiere=false;au.pause();pinta()}else{if(au.ended&&n==G.length-1)ir(0,true);else toca()}};
 $('ant').onclick=()=>ir(n-1,quiere);$('sig').onclick=()=>ir(n+1,quiere);
 $('cc').onclick=e=>{sub=!sub;e.target.textContent=sub?'Ocultar subtítulos':'Ver subtítulos';e.target.setAttribute('aria-pressed',sub);$('sub').hidden=!sub;cap()};
 $('vel').onchange=e=>{au.defaultPlaybackRate=au.playbackRate=+e.target.value};
 au.ontimeupdate=cap;au.onended=()=>{if(n<G.length-1)ir(n+1,true);else{quiere=false;pinta()}};
 $('deck').addEventListener('keydown',e=>{if(/SELECT/.test(e.target.tagName))return;if(e.key=='ArrowRight'&&n<G.length-1)ir(n+1,quiere);if(e.key=='ArrowLeft'&&n)ir(n-1,quiere)});
 ir(0);$('tra').append(...G.map(g=>E('p',{},E('strong',{textContent:g.t+'. '}),g.v)))})();

/* ---- fechas ---- */
(()=>{const dia=864e5,hoy=new Date(),f=d=>d.toLocaleDateString('es-AR',{day:'numeric',month:'long',year:'numeric'}),cero=d=>new Date(d.getFullYear(),d.getMonth(),d.getDate());
 const falta=d=>Math.round((cero(d)-cero(hoy))/dia),dd=n=>n==0?'hoy':n==1?'mañana':'en '+n+' días';
 $('ya').append(...F.map(x=>{let g,ap=false,ex=x.f;if(x.r=='siempre')g='Siempre abierto';
  else if(x.r=='mensual'){const d=hoy.getDate();if(d<=10){const z=new Date(hoy.getFullYear(),hoy.getMonth(),10);g='Cierra '+dd(falta(z));ap=true;ex+=' Este mes cierra el '+f(z)+'.'}else{const a=new Date(hoy.getFullYear(),hoy.getMonth()+1,1);g='Abre '+dd(falta(a));ex+=' La próxima vez: del 1 al 10 de '+a.toLocaleDateString('es-AR',{month:'long',year:'numeric'})+'.'}}
  else{const z=new Date(x.c);if(z<hoy)g='Cerrado';else{g='Cierra '+dd(falta(z));ap=falta(z)<=30}}
  return E('li',{},E('span',{className:'d'+(ap?' ap':''),textContent:g}),E('h3',{textContent:x.n}),E('span',{textContent:x.m}),E('span',{textContent:ex}),E('span',{textContent:x.q}),E('a',{href:x.u,target:'_blank',rel:'noopener',textContent:'Leer las bases'}))}))})();

/* ---- textos ---- */
(()=>{const K='anomala-textos-v1',D=ls.g(K,{}),L=$('tx');T.forEach(([tt,xs],i)=>{const c=E('div',{className:'c'});xs.forEach(([id,l,h,max,lang,ini])=>{
  const a=E('textarea',{id:'t-'+id,lang,value:D[id]??ini}),n=E('span'),q=E('span'),cp=E('button',{type:'button',textContent:'Copiar'}),rv=E('button',{type:'button',textContent:'Volver al borrador'});a.setAttribute('aria-describedby','h-'+id);
  let prev=null;const u=()=>{const m=a.value.length;n.textContent=m+(max?' de '+max:'')+' caracteres';n.className=max&&m>max?'m':'';const k=(a.value.match(/\\[[^\\]]+\\]/g)||[]).length;q.textContent=k?(k==1?'Falta 1 dato':'Faltan '+k+' datos')+' entre corchetes':'Sin corchetes pendientes';rv.textContent=prev===null?'Volver al borrador':'Deshacer';rv.hidden=prev===null&&a.value===ini};
  u();a.oninput=()=>{prev=null;D[id]=a.value;ls.s(K,D);u()};cp.onclick=()=>copiar(a.value,cp);rv.onclick=()=>{if(prev===null){prev=a.value;a.value=ini;delete D[id]}else{a.value=prev;D[id]=prev;prev=null}ls.s(K,D);u()};
  c.append(E('div',{className:'i'},E('label',{htmlFor:'t-'+id,textContent:l}),E('small',{id:'h-'+id,textContent:h}),a,E('div',{className:'k'},n,q,E('span',{className:'r'},rv,cp))))});
  L.append(E('details',{className:'q',open:!i},E('summary',{},E('b',{textContent:tt}),E('span',{textContent:xs.length+(xs.length==1?' texto':' textos')})),c))})})();

/* ---- lista ---- */
(()=>{const K='anomala-lista-v1',D=ls.g(K,{}),R=[];P.forEach(([t,a,qs],i)=>{const sp=E('span'),c=E('div',{className:'c'},E('p',{textContent:a}));
 qs.forEach(([id,l,h,tipo,x])=>{const f=tipo=='sel'?E('select',{id},...x.map(v=>E('option',{value:v,textContent:v||'Elegir'}))):tipo=='area'?E('textarea',{id}):E('input',{id,type:'text'});f.value=D[id]??'';const s=h?E('small',{id:id+'-h',textContent:h}):null;if(h)f.setAttribute('aria-describedby',id+'-h');
  f.addEventListener('input',()=>{D[id]=f.value;ls.s(K,D);n()});c.append(E('div',{className:'i'},E('label',{htmlFor:id,textContent:l}),s,f))});
 $('L').append(E('details',{className:'q',open:!i},E('summary',{},E('b',{textContent:(i+1)+'. '+t}),sp),c));R.push([sp,qs])});
 const val=q=>$(q[0]).value.trim();function n(){let a=0,b=0;R.forEach(([s,q])=>{const c=q.filter(val).length;s.textContent=c+' de '+q.length;a+=c;b+=q.length});$('n').textContent=a+' de '+b+' completas'}n();
 $('cp').onclick=e=>copiar(P.map(([t,,q])=>'## '+t+'\\n'+q.map(x=>'- '+x[1]+'\\n  '+(val(x)||'[a completar]')).join('\\n')).join('\\n\\n'),e.target)})();

/* ---- respuestas que se repiten ---- */
(()=>{const K='anomala-respuestas-v1',on=!!(C.form&&C.hoja);let R=[];
 const pinta=()=>{const m=new Map();R.forEach(r=>{const k=r.p.trim().toLowerCase();m.delete(k);m.set(k,r)});const l=[...m.values()].reverse().filter(r=>r.r.trim());
  $('rs').replaceChildren(...(l.length?l.map(r=>{const b=E('button',{type:'button',textContent:'Copiar'}),e=E('button',{type:'button',textContent:'Mejorar'});b.onclick=()=>copiar(r.r,b);e.onclick=()=>{$('rp').value=r.p;$('rr').value=r.r;$('rr').focus()};return E('li',{},E('h3',{textContent:r.p}),E('p',{textContent:r.r}),E('small',{textContent:[r.q,r.f].filter(Boolean).join(', ')}),E('span',{className:'lin',style:'margin:0'},b,e))}):[E('li',{textContent:'Todavía no hay respuestas guardadas. La primera puede ser el mail del grupo.'})]))};
 const leer=async()=>{if(!on){R=ls.g(K,[]);pinta();return}try{const t=await(await fetch('https://docs.google.com/spreadsheets/d/'+C.hoja+'/gviz/tq?tqx=out:json&headers=1&_='+Date.now())).text();const j=JSON.parse(t.slice(t.indexOf('{'),t.lastIndexOf('}')+1));R=j.table.rows.map(x=>x.c||[]).filter(c=>c[1]&&c[1].v).map(c=>({f:((c[0]&&c[0].f)||'').split(' ')[0],p:String(c[1].v),r:String((c[2]&&c[2].v)||''),q:String((c[3]&&c[3].v)||'')}));$('est').textContent='Estas respuestas las ve todo el grupo.';pinta()}catch(e){$('est').textContent='No pudimos leer las respuestas guardadas. Revisen la conexión y recarguen la página.'}};
 $('est').textContent=on?'Cargando respuestas…':'Por ahora, lo que guarden acá queda solo en este navegador. Falta conectar el formulario compartido.';
 $('fr').onsubmit=async e=>{e.preventDefault();const r={p:$('rp').value.trim(),r:$('rr').value.trim(),q:$('rq').value.trim(),f:new Date().toLocaleDateString('es-AR')},b=$('rg');if(!r.p||!r.r)return;b.disabled=true;$('ok').textContent='Guardando…';
  try{if(on){const d=new FormData();d.append(C.e[0],r.p);d.append(C.e[1],r.r);d.append(C.e[2],r.q);await fetch('https://docs.google.com/forms/d/e/'+C.form+'/formResponse',{method:'POST',mode:'no-cors',body:d});
    let hay=false;for(let i=0;i<5&&!hay;i++){await new Promise(z=>setTimeout(z,1500));await leer();hay=R.some(x=>x.p==r.p&&x.r==r.r)}$('ok').textContent=hay?'Guardado para todo el grupo.':'Se envió, pero todavía no aparece. Recarguen en un minuto para comprobarlo.';if(hay){$('rp').value=$('rr').value=''}}
   else{R.push(r);ls.s(K,R);pinta();$('ok').textContent='Guardado en este navegador.';$('rp').value=$('rr').value=''}}catch(x){$('ok').textContent='No se pudo guardar. Su texto sigue en el formulario: prueben de nuevo.'}b.disabled=false};
 leer()})();'''
b64=lambda n:"data:image/png;base64,"+base64.b64encode(open(d+'/src/'+n+'.png','rb').read()).decode()
J=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
for k,v in (('__G__',G),('__T__',T),('__P__',P),('__F__',F),('__C__',CFG)): js=js.replace(k,J(v))
h=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Anómala: fondos</title><style>{css}</style></head><body>
<nav class="top" aria-label="Secciones"><div class="f"><a href="#guia">Guía</a><a href="#fechas">Fechas</a><a href="#textos">Textos</a><a href="#lista">Lista</a><a href="#respuestas">Respuestas</a><a href="#fondos">Fondos</a><a href="../">Ver la página</a></div></nav>
<main>
<section class="f" id="guia"><h1>Cómo pedir un fondo</h1><p class="b">Una guía de menos de tres minutos, con voz y subtítulos.</p>
<div id="deck" role="region" aria-label="Guía con voz"><div class="dia"><div><h3 id="dt"></h3><p class="s" id="ds"></p><ul id="dp"></ul></div><img id="di" alt=""></div><div id="sub"><span id="subt"></span></div><div id="barra"><i id="bi"></i></div>
<div class="ctl"><button class="fu" id="play">Escuchar la guía</button><button id="ant">Anterior</button><button id="sig">Siguiente</button><button id="cc" aria-pressed="true">Ocultar subtítulos</button><select id="vel" aria-label="Velocidad de la voz" style="width:auto;min-height:44px"><option value=".8">Más lento</option><option value="1" selected>Velocidad normal</option><option value="1.25">Más rápido</option></select><span id="num"></span></div></div>
<audio id="au" preload="auto"></audio><p id="err" class="b" role="alert" hidden>No se pudo reproducir la voz. Pueden leer el texto completo acá abajo.</p>
<details class="tr"><summary>Leer la guía completa</summary><div id="tra"></div></details></section>
<section class="f" id="fechas"><h2>Fechas</h2><p class="b">Lo que se puede pedir ahora. Los días se calculan solos cada vez que abren la página.</p><ul class="ya" id="ya"></ul>
<h3 style="margin-top:2.4rem">Los que ya cerraron</h3><p class="b">No hay fechas nuevas confirmadas. «Empezar a mirar» es una sugerencia según la última edición.</p><div class="t"><table><thead><tr><th>Fondo</th><th>Última edición</th><th>Empezar a mirar</th></tr></thead><tbody>{zf}</tbody></table></div></section>
<section class="f" id="textos"><h2>Textos para copiar</h2><div class="av"><strong>Estos textos son un comienzo. Ustedes los pueden hacer mucho mejor.</strong><p>Los escribió una inteligencia artificial a partir del PDF de la compañía. No estuvo en los ensayos ni conoce a las personas. Léanlos completos, en voz alta, y cambien todo lo que no suene a ustedes. Comprueben cada dato y completen lo que está [entre corchetes] antes de enviar.</p></div><p>Lo que editen se guarda solo en este navegador.</p><div id="tx"></div></section>
<section class="f" id="lista"><h2>Lista para llenar</h2><p class="b">Sirve para juntar los datos que piden los fondos y los que faltan en la página. Se guarda solo en este navegador: cuando terminen, toquen «Copiar todo» y mándenselo a Sofi.</p><p class="b"><strong>No escriban acá</strong> números de DNI, CUIT o CBU, ni diagnósticos o datos de salud.</p><div class="lin"><button class="fu" id="cp">Copiar todo</button><span id="n" role="status"></span></div><div id="L"></div></section>
<section class="f" id="respuestas"><h2>Respuestas que se repiten</h2><p class="b">Si una pregunta aparece en varios fondos, guárdenla acá para no escribirla de nuevo.</p><p class="b"><strong>Esta página es pública.</strong> No guarden documentos, datos del banco, teléfonos personales ni datos de salud.</p>
<div id="res"><form id="fr"><div class="i"><label for="rp">Pregunta o dato</label><small id="rph">Por ejemplo: «Año de inicio» o «Antecedentes del grupo».</small><input id="rp" required maxlength="200" aria-describedby="rph"></div><div class="i"><label for="rr">Respuesta</label><textarea id="rr" required rows="5"></textarea></div><div class="i"><label for="rq">Quién la escribió (opcional)</label><input id="rq" maxlength="60"></div><button class="fu" id="rg">Guardar respuesta</button><p id="ok" role="status"></p></form><div><ul id="rs"></ul><p id="est" role="status"></p></div></div></section>
<section class="f" id="fondos"><h2>Todos los fondos</h2><p class="b">Relevado el 19 de diciembre de 2026. Los datos salen de las páginas oficiales, salvo donde dice otra cosa. Montos y condiciones pueden cambiar: antes de postular, lean las bases.</p><div class="t"><table><thead><tr><th>Fondo</th><th>Cuándo</th><th>Monto</th><th>Qué tener en cuenta</th></tr></thead><tbody>{filas}</tbody></table></div></section>
</main><footer class="f"><a href="../">Anómala Escénica Sur</a></footer>
<script type="application/json" id="dib">{J({k:b64(k) for k in ('smile','together','glass','shapes')})}</script><script>{js}</script></body></html>'''
h=re.sub(r'\{\{([\w.\-]+woff2)\}\}',lambda x:"data:font/woff2;base64,"+base64.b64encode(open(d+'/src/'+x[1],'rb').read()).decode(),h)
open(d+'/../fondos/index.html','w').write(h);print('fondos',len(h)//1024,'KB')
