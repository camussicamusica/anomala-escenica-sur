import json,re,base64,os
from fondos_datos import D,F
import calendario as CAL
d=os.path.dirname(os.path.abspath(__file__));rd=lambda p:open(d+'/'+p).read()
t=rd('template.html');font=t[t.index('@font-face'):t.index(':root{')];G=json.loads(rd('guia.json'))
# compartido.json: {"url": "https://script.google.com/macros/s/…/exec"}. Sin eso, las respuestas se mandan por WhatsApp.
C=json.loads(rd('compartido.json')) if os.path.exists(d+'/compartido.json') else {}
# lo privado nunca llega a la página: solo si está o no está
DP={k:dict(q=v[1],h=v[2],p=v[3],es='' if v[3] else v[4],en='' if v[3] else v[5],ok=1 if v[3] and v[4] else 0) for k,v in D.items()}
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
.av{background:var(--t);color:#e6e4dc;padding:1.3rem 1.5rem;margin:1.3rem 0}.av strong{font:700 1.25rem/1.3 Plex,monospace;display:block;margin-bottom:.4rem}.av p{max-width:68ch}
small{display:block;font-size:.95rem;color:#4a4558;margin:.1rem 0 .35rem}input,textarea{width:100%;font:inherit;color:inherit;padding:.6rem .7rem;background:#fff;border:1px solid #6f6a7c;border-radius:0}textarea{min-height:88px;resize:vertical;field-sizing:content}label{font-weight:700;display:block}.qn{max-width:22rem;margin-top:1rem}.cal{margin-top:1.4rem;max-width:44rem}.cn{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.5rem}.cn .bt{white-space:nowrap;padding:.5rem .8rem}.cn h3{order:-1;width:100%;text-align:center}.cn h3{margin:0;text-align:center}.cn .bt:disabled{opacity:.35;cursor:default}
.cg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;margin-top:1rem}.cs{text-align:center;font-weight:700;font-size:.9rem;padding:.2rem 0}
.cd{position:relative;min-width:0;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:3px;min-height:52px;padding:5px 2px;font:inherit;font-size:1rem;border:1px solid rgba(0,0,0,.14);background:transparent;color:inherit}
button.cd{cursor:pointer;font-weight:700;background:var(--p)}button.cd:hover{outline:2px solid var(--t)}.cd.hoy{background:#ffd84d;outline:3px solid var(--t);outline-offset:-3px}.cd.ult .cn2{border-bottom:3px solid var(--t)}
.cb{display:flex;flex-direction:column;gap:2px;width:100%}.cb i,.mu{display:block;height:8px;border-radius:2px;background:var(--c,#2b2a33)}.cb i.es,.mu.es{background:repeating-linear-gradient(90deg,var(--c,#2b2a33) 0 5px,transparent 8px 11px)}
.mu{display:inline-block;width:1.6rem;vertical-align:middle}.mu.ul{height:auto;width:auto;background:none;border-bottom:3px solid var(--t);font-weight:700}.mu.ul::before{content:'12'}.cl{max-width:100%}
.ch{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem;font-weight:700;margin:0 0 1rem}.ch .cd{display:inline-block;min-height:1.4rem;width:1.6rem;padding:0}
.celi{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.8rem}.celi p{width:100%;margin:0}.ct{margin:1.4rem 0 0}
.cl{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.1rem;font-size:.95rem;margin:.9rem 0 0}.cl .cd{display:inline-block;width:1.4rem;min-height:1.4rem;vertical-align:middle}
.ce{list-style:none;padding:0;margin:1.2rem 0 0;display:grid;gap:.9rem}.ce li{border:2px solid var(--t);border-left:12px solid var(--c);background:var(--p);padding:.9rem 1.1rem;color:var(--t);scroll-margin:5rem}.ce li.es{border-left-style:dashed}.ce .cf{display:block;font-weight:700;font-size:1.15rem;min-height:0;color:inherit}
.ce li>b{display:block;margin-top:.2rem;font-size:.95rem}.ce p{margin:.3rem 0}.ce li>a{display:inline-flex;align-items:center;min-height:44px}

.cas{margin-top:.6rem}.dic{display:flex;gap:.6rem;align-items:flex-start}.dic textarea,.dic input{flex:1;min-width:0}.dic input{min-height:52px}.mic{flex:none;width:52px;height:52px;padding:0;display:grid;place-items:center;border-radius:50%}.mic.on{background:#a3262a;color:#fff;border-color:#a3262a;animation:late 1.4s infinite}@keyframes late{50%{box-shadow:0 0 0 7px #a3262a44}}@media(prefers-reduced-motion:reduce){.mic.on{animation:none;box-shadow:0 0 0 5px #a3262a44}}.cas .ok{font-weight:400;margin-top:.5rem}.cas .ok:empty{display:none}.cas .ya3{border-left:4px solid var(--t);padding-left:.7rem;margin:0 0 .6rem}.cas .lin{margin-top:.6rem}
select{font:inherit;color:inherit;padding:.6rem .7rem;background:#fff;border:1px solid #6f6a7c;border-radius:0}
.lin{display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center;margin-top:1.2rem}footer{padding:3rem 0}footer a{display:inline-flex;align-items:center;min-height:44px}@media(max-width:480px){.top a:last-child{display:none}}
body{overflow-wrap:break-word}select,input,textarea,button{max-width:100%}h3,label,summary b{overflow-wrap:anywhere;min-width:0}
.bt{display:inline-flex;align-items:center;text-decoration:none}a.bt:hover{background:#fff}a.fu:hover{background:#000}.gr{min-height:56px;font-size:1.1rem;padding:.6rem 1.5rem}
.ini{padding-top:clamp(1.6rem,4vw,3rem)}.ini .lin{margin-top:1.1rem}
.arr{display:inline-flex;align-items:center;min-height:44px;margin-top:1rem}
.ob{font:700 .9rem DM,sans-serif;background:var(--t);color:#e6e4dc;padding:.15em .5em;margin-left:.5em}
details.tr summary{text-decoration:underline;text-underline-offset:.2em}
@media(max-width:47.5em){.dia{grid-template-columns:minmax(0,1fr);gap:.6rem;min-height:330px;align-content:center;padding:1.3rem}.dia img{height:70px;width:auto;max-width:50%;order:-1}#sub{min-height:7.4rem}.ctl #num{margin-left:0}.k .r{margin-left:0}
.top{position:static}.top .f{flex-wrap:wrap;overflow:visible;gap:0 .95rem}.top a{min-height:44px;text-decoration:underline}.top a:last-child{margin-left:0}html{scroll-padding-top:12px}
}
.lis{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,19rem),1fr));gap:1rem;margin-top:1rem}
.lis a{display:flex;flex-direction:column;gap:.4rem;height:100%;background:var(--p);border:2px solid var(--t);padding:1.1rem 1.2rem;text-decoration:none}.lis a:hover{background:#fff}.lis b{font:700 1.2rem/1.2 Plex,monospace;color:var(--t);overflow-wrap:anywhere}.lis .m{font-weight:700}
.et{align-self:flex-start;font:700 .95rem/1.25 DM,sans-serif;border:2px solid var(--t);padding:.2em .55em}.et.ab{background:var(--t);color:#e6e4dc}
.av2{margin-top:auto;padding-top:.5rem}.bar{display:block;height:10px;border:2px solid var(--t);background:#e6e4dc;margin-top:.35rem}.bar i{display:block;height:100%;background:var(--t)}
#uno{padding-top:1.4rem}.dos{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,8fr);gap:2rem;align-items:start;margin-top:1.2rem}
.izq{position:sticky;top:70px;max-height:calc(100vh - 86px);overflow:auto;background:var(--p);border:2px solid var(--t);padding:1.3rem 1.4rem}.izq h3{margin-top:1.1rem;font-size:1.05rem}.izq p{margin-top:.2rem}.izq .et{display:inline-block}.izq .lin{margin-top:1.3rem}
.it{border:2px solid var(--t);background:#f3f1ea;margin-top:1rem;padding:1.1rem 1.2rem 1.2rem}.it:first-of-type{margin-top:.9rem}.it h3{display:flex;flex-wrap:wrap;gap:.4rem .8rem;justify-content:space-between}.it h3 span{flex:none;font:700 .95rem/1.3 DM,sans-serif}.it .tex{white-space:pre-wrap;margin-top:.6rem;max-width:66ch}.it .lin{margin-top:.8rem}.it>small{margin-top:.2rem}
.fal{border:2px dashed #6f6a7c;padding:.9rem 1rem;margin-top:.8rem}.fal p{font-weight:700}.ya2{margin-top:.8rem}
.faltan{list-style:none;padding:0;margin-top:1rem;display:grid;gap:.8rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr))}.faltan li{border:2px dashed #6f6a7c;padding:1rem 1.1rem}.faltan .lin{margin-top:.7rem}
@media(max-width:47.5em){.dos{grid-template-columns:minmax(0,1fr);gap:1.4rem}.izq{position:static;max-height:none}}
@media(max-height:640px){.izq{position:static;max-height:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
js=r'''
const G=__G__,D=__D__,F=__F__,C=__C__,PE=__PE__;
const $=i=>document.getElementById(i),E=(t,o={},...h)=>{const e=Object.assign(document.createElement(t),o);e.append(...h.filter(x=>x!=null));return e};
function copiado(b,t){b.dataset.t??=b.textContent;b.textContent=t;clearTimeout(b._r);b._r=setTimeout(()=>b.textContent=b.dataset.t,2200)}
async function copiar(t,b){let ok=true;try{await navigator.clipboard.writeText(t)}catch(_){const x=E('textarea',{value:t});document.body.append(x);x.select();ok=document.execCommand('copy');x.remove();b.focus()}copiado(b,ok?'Copiado':'No se pudo copiar');return ok}
/* ---- guía ---- */
(()=>{const au=$('au'),dib=JSON.parse($('dib').textContent);let n=0,sub=true,quiere=false,cambia=false,vel=1,fin=false;
 const cap=()=>{const c=G[n].c.filter(x=>x[0]<=au.currentTime+.05).pop()||G[n].c[0];if($('subt').textContent!==c[2])$('subt').textContent=c[2];$('bi').style.width=(au.duration?au.currentTime/au.duration*100:0)+'%'};
 const pinta=()=>{$('play').textContent=quiere?'Pausar':fin?'Escuchar de nuevo':(n||au.currentTime>.1?'Seguir':'Escuchar')};
 const ir=(i,s)=>{n=i;fin=false;const g=G[n];$('dt').textContent=g.t;$('ds').textContent=g.s;$('dp').replaceChildren(...g.p.map(x=>E('li',{textContent:x})));$('di').src=dib[g.d];$('num').textContent=(n+1)+' de '+G.length;
  $('irs').hidden=!g.ir;if(g.ir){$('irs').href='#'+g.ir[0];$('irs').textContent=g.ir[1]}$('err').hidden=true;
  $('ant').disabled=!n;$('sig').disabled=n==G.length-1;cambia=true;au.src='audio/'+(n+1)+'.mp3?v=6';au.playbackRate=vel;cap();if(s)toca();else pinta()};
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

const dia=864e5,fl=d=>d.toLocaleDateString('es-AR',{day:'numeric',month:'long',year:'numeric'}),cero=d=>new Date(d.getFullYear(),d.getMonth(),d.getDate()),falta=(d,h)=>Math.round((cero(d)-cero(h))/dia),dd=n=>n==0?'hoy':n==1?'mañana':'en '+n+' días';
function estado(x){const h=new Date();if(x.r=='siempre')return{a:1,g:'Siempre abierto',t:x.f};
 if(x.r=='mensual'){if(h.getDate()<=10){const z=new Date(h.getFullYear(),h.getMonth(),10);return{a:1,u:1,g:'Cierra '+dd(falta(z,h)),t:'Este mes recibe hasta el '+fl(z)+'.'}}
  const a=new Date(h.getFullYear(),h.getMonth()+1,1);return{a:0,g:'Abre '+dd(falta(a,h)),t:'Recibe del 1 al 10 de '+a.toLocaleDateString('es-AR',{month:'long',year:'numeric'})+'. Pueden ir preparando todo desde ahora.'}}
 const z=new Date(x.c);return z<h?{a:-1,g:'Cerrado',t:'Cerró el '+fl(z)+'. Miren el link para saber si hay una nueva edición.'}:{a:1,u:falta(z,h)<=30,g:'Cierra '+dd(falta(z,h)),t:x.f}}

/* ---- lo que hay y lo que falta ---- */
const hay=x=>!!D[x].es||!!D[x].ok,pub=x=>D[x].es&&!D[x].p;
const est=i=>{const n=i[2].filter(hay).length;return n==i[2].length?'Listo':n?'Falta una parte':'Falta'};
const cuenta=f=>{const t=[...new Set(f.i.flatMap(i=>i[2]))];return[t.filter(hay).length,t.length]};
/* contestar en la página: se guarda mientras escriben y, al enviar, va a la planilla de Sofi */
let mem={},hayYa=new Set();const KB='anomala-casilleros-v1',ls={g(){try{return JSON.parse(localStorage.getItem(KB))||mem}catch(e){return mem}},s(k,v){const o=ls.g();o[k]=v;mem=o;try{localStorage.setItem(KB,JSON.stringify(o))}catch(e){}}};
/* fechas: calendario del mes, arranca hoy; un color por fondo; tocar un día lleva al fondo */
let MES=0;
function fechas(ir){const z=n=>String(n).padStart(2,'0'),hoy=new Date(),hs=hoy.getFullYear()+'-'+z(hoy.getMonth()+1)+'-'+z(hoy.getDate());
 $('siempre').textContent=F.filter(x=>x.r=='siempre').map(x=>x.n).join(', ')||'ninguno';$('sinf').textContent=F.filter(x=>x.z&&!PE.some(p=>p.id==x.id)).map(x=>x.n).join(', ');
 MES=ir===0?0:Math.max(0,Math.min(12,MES+(ir||0)));const M=hoy.getMonth()+MES,y=hoy.getFullYear()+Math.floor(M/12),m=M%12+1,k=y+'-'+z(m),fin=k+'-'+z(new Date(y,m,0).getDate());
 const may=t=>t[0].toUpperCase()+t.slice(1),fx=x=>new Date(x+'T12:00:00'),lar=x=>fx(x).getDate()+' de '+fx(x).toLocaleDateString('es-AR',{month:'long'});
 const en=s=>PE.filter(p=>s>=p.d&&s<=p.h),mes=PE.filter(p=>p.d<=fin&&p.h>=k+'-01');
 const cuando=p=>p.t=='mes'?'Del 1 al 10 de '+fx(p.d).toLocaleDateString('es-AR',{month:'long'}):p.t=='ok'?'Abierto hasta el '+lar(p.h)+(p.hora?', '+p.hora+' de Argentina':''):p.d==p.h?'Cierre probable: '+lar(p.h):'Probable: del '+lar(p.d)+' al '+lar(p.h);
 const ir_=id=>{location.hash='#'+id};
 const g=[...'LMMJVSD'].map(d=>E('div',{className:'cs',textContent:d,ariaHidden:'true'}));
 for(let i=0;i<(new Date(y,m-1,1).getDay()+6)%7;i++)g.push(E('div',{}));
 for(let d=1;d<=new Date(y,m,0).getDate();d++){const s=k+'-'+z(d),ps=en(s),hoyc=s==hs,ult=ps.some(p=>p.h==s&&p.t!='mes');
  const ch=[E('span',{className:'cn2',textContent:d}),E('span',{className:'cb'},...ps.slice(0,4).map(p=>E('i',{className:p.t=='est'?'es':'',style:'--c:'+p.col})))];
  const lab=d+(hoyc?', hoy':'')+(ps.length?': '+ps.map(p=>p.n+(p.h==s&&p.t!='mes'?', último día':'')+(p.t=='est'?', fecha estimada':'')).join('; '):'');
  g.push(ps.length?E('button',{className:'cd'+(hoyc?' hoy':'')+(ult?' ult':''),type:'button',ariaLabel:lab,onclick:()=>{if(ps.length==1)return ir_(ps[0].id);$('celi').replaceChildren(E('p',{},E('b',{textContent:'El '+lar(s)+' hay:'})),...ps.map(p=>E('a',{className:'bt',href:'#'+p.id,style:'border-left:10px solid '+p.col},p.n)));$('celi').scrollIntoView({block:'nearest'})}},...ch):E('div',{className:'cd'+(hoyc?' hoy':''),ariaLabel:lab},...ch))}
 $('cal').replaceChildren(
  E('p',{className:'ch'},E('span',{className:'cd hoy',ariaHidden:'true'}),' Hoy es '+hoy.toLocaleDateString('es-AR',{weekday:'long',day:'numeric',month:'long'})+'.',MES?E('button',{className:'bt',type:'button',textContent:'Volver a hoy',onclick:()=>fechas(0)}):''),
  E('div',{className:'cn'},E('button',{className:'bt',type:'button',textContent:'← Antes',disabled:MES==0,onclick:()=>fechas(-1)}),E('h3',{textContent:may(new Date(y,m-1,1).toLocaleDateString('es-AR',{month:'long',year:'numeric'})),ariaLive:'polite'}),E('button',{className:'bt',type:'button',textContent:'Después →',disabled:MES==12,onclick:()=>fechas(1)})),
  E('div',{className:'cg'},...g),E('div',{id:'celi',className:'celi'}),
  E('p',{className:'cl'},E('span',{},E('i',{className:'mu',ariaHidden:'true'}),' Fecha confirmada'),E('span',{},E('i',{className:'mu es',ariaHidden:'true'}),' Fecha estimada (como el año pasado)'),E('span',{},E('span',{className:'mu ul',ariaHidden:'true'}),' Número subrayado: último día para enviar')),
  E('h3',{className:'ct',textContent:mes.length?'Este mes':'Este mes no hay fechas de fondos.'}),
  E('ul',{className:'ce'},...mes.map(p=>E('li',{style:'--c:'+p.col,className:p.t=='est'?'es':''},E('a',{className:'cf',href:'#'+p.id,textContent:p.n}),E('b',{textContent:cuando(p)}),E('p',{textContent:p.nota}),p.m?E('p',{className:'b',textContent:'Cuánto da: '+p.m}):'',E('a',{href:'#'+p.id,textContent:'Ver qué pide y qué nos falta →'})))))}
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
const como=C.url?(SR?'Escriban la respuesta, o toquen el micrófono y hablen. Después toquen «Guardar».':'Escriban la respuesta y toquen «Guardar».')+' Le llega a Sofi, que la revisa y actualiza la página.':'Escriban la respuesta y toquen «Mandar a Sofi»: se abre WhatsApp con todo escrito.';
const ya=x=>{const e=ls.g()['ok_'+x];return e?'Ya la mandaron: «'+e+'». Sofi la va a revisar.':hayYa.has(x)?'Alguien del grupo ya la contestó. Sofi la va a revisar.':''};
/* dictado: el navegador pasa la voz a texto; acá no se guarda audio */
let mic=null;
const MIC='<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/></svg>',ALTO='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><rect x="6" y="6" width="12" height="12" fill="currentColor"/></svg>';
function dictar(a,b,m,q,fin){let r=null,base='',vivo=false,oyo=false;const pinta=()=>{b.innerHTML=vivo?ALTO:MIC;b.classList.toggle('on',vivo);b.setAttribute('aria-label',(vivo?'Terminar de grabar: ':'Contestar hablando: ')+q)};
 const yo={fin(t){if(!vivo)return;vivo=false;if(mic===yo)mic=null;try{r.abort()}catch(e){}pinta();m.textContent=t??(oyo?fin||'Listo. Léanlo, corrijan si hace falta y toquen «'+(C.url?'Guardar':'Mandar a Sofi')+'».':'No se escuchó nada. Toquen el micrófono y prueben otra vez.')}};
 const arranca=()=>{base=a.value.trim();if(base)base+=' ';r=new SR();r.lang='es-AR';r.interimResults=true;r.continuous=!/Android/i.test(navigator.userAgent);const x=r;
  r.onresult=e=>{if(!vivo||x!==r)return;const t=[...e.results].map(z=>z[0].transcript.trim()).filter(Boolean).join(' ');if(!t)return;oyo=true;a.value=(base+(base?t:t[0].toUpperCase()+t.slice(1))).slice(0,a.maxLength);a.dispatchEvent(new Event('input'));m.textContent='Grabando. Toquen el cuadrado para terminar.'};
  r.onerror=e=>{if(x!==r||e.error==='aborted')return;if(e.error==='no-speech')return yo.fin();yo.fin(/not-allowed|service/.test(e.error)?'El micrófono está bloqueado. Permítanlo en el navegador, o escriban la respuesta.':e.error==='audio-capture'?'No encontramos un micrófono. Pueden escribir la respuesta.':'Se cortó la grabación. Lo que ya está escrito queda. Toquen el micrófono para seguir.')};
  r.onend=()=>{if(vivo&&x===r)setTimeout(()=>{if(vivo&&x===r)try{arranca()}catch(e){yo.fin()}},150)};r.start()};
 b.onclick=()=>{if(vivo)return yo.fin();if(mic)mic.fin();vivo=true;oyo=false;mic=yo;pinta();m.textContent='Grabando. Hablen, y toquen el cuadrado para terminar.';try{arranca()}catch(e){yo.fin('No se pudo abrir el micrófono. Pueden escribir la respuesta.')}};
 a.addEventListener('input',e=>{if(e.isTrusted)yo.fin('')});pinta();return yo}
/* si el navegador guardó una versión vieja, se actualiza sola (los borradores quedan guardados) */
const VER='@@VER@@';async function alDia(){try{const r=await fetch('version.txt',{cache:'no-store'}),v=r.ok?(await r.text()).trim():'';if(!/^[0-9a-f]{10}$/.test(v)||v===VER||mic||location.search==='?v='+v||document.querySelector('.cas button:disabled')||document.activeElement.matches('input,textarea'))return;location.replace(location.pathname+'?v='+v+location.hash)}catch(e){}}
alDia();document.addEventListener('visibilitychange',()=>document.hidden||alDia());
addEventListener('hashchange',()=>mic&&mic.fin(''));addEventListener('pagehide',()=>mic&&mic.fin(''));
let nc=0;function casilla(x,ini){const d=D[x],a=E('textarea',{id:'c'+(++nc),rows:3,maxLength:8000,value:ls.g()['b_'+x]??ini??''}),b=E('button',{type:'button',className:'fu',textContent:C.url?'Guardar':'Mandar a Sofi'}),m=E('p',{className:'ok'}),y=E('p',{className:'ok ya3',textContent:ya(x)});m.setAttribute('role','status');y.dataset.x=a.dataset.x=x;a.setAttribute('aria-label',d.q);
 b.setAttribute('aria-label',b.textContent+': '+d.q);a.oninput=()=>{ls.s('b_'+x,a.value);m.textContent='';document.querySelectorAll('textarea[data-x="'+x+'"]').forEach(o=>{if(o!==a)o.value=a.value})};
 const g=SR?E('button',{type:'button',className:'mic'}):null;const dic=g&&dictar(a,g,m,d.q);
 b.onclick=async()=>{if(dic)dic.fin('');const v=a.value.trim();if(!v||v===(ini||'').trim()){m.textContent=v?'Todavía no cambiaron nada.':'Primero escriban la respuesta.';a.focus();return}
  if(!C.url){open('https://wa.me/?text='+encodeURIComponent('Hola Sofi, va un dato de Anómala.\n\n'+d.q+'\n'+v),'_blank','noopener');return}
  b.disabled=true;m.textContent='Guardando…';const ct=new AbortController(),t=setTimeout(()=>ct.abort(),30000);
  try{const z=await(await fetch(C.url,{method:'POST',signal:ct.signal,headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({id:x,r:v,q:ls.g().quien||''})})).json();if(!z.ok)throw 0;ls.s('ok_'+x,v.length>120?v.slice(0,120)+'…':v);m.textContent='Guardado. Gracias.';marcas()}
  catch(e){m.textContent='No se pudo guardar. Su respuesta sigue acá: revisen la conexión y toquen otra vez.'}clearTimeout(t);b.disabled=false};
 return E('div',{className:'cas'},y,E('div',{className:'dic'},g,a),E('div',{className:'lin'},b),m)}
const marcas=()=>document.querySelectorAll('.ya3').forEach(p=>p.textContent=ya(p.dataset.x));
if(C.url)fetch(C.url).then(r=>r.json()).then(z=>{hayYa=new Set(z.hay||[]);marcas()}).catch(()=>{});
const priv=x=>D[x].p?'Esto no se publica: lo ve solo Sofi. ':'';
const hueco=x=>E('div',{className:'fal'},E('p',{textContent:D[x].q}),D[x].h||D[x].p?E('small',{textContent:(D[x].h?D[x].h+' ':'')+priv(x)}):null,casilla(x));
const cambiar=x=>{const c=E('details',{className:'tr'},E('summary',{textContent:'Cambiar este texto: '+D[x].q}));c.addEventListener('toggle',()=>{if(c.open&&!c._h){c._h=1;if(D[x].h)c.append(E('small',{textContent:D[x].h}));c.append(casilla(x,D[x].es))}});return c};
const est2=f=>f.z?{a:-1,g:f.z,t:f.f}:estado(f);

/* ---- lista de fondos ---- */
function lista(){const s={2:[],1:[],0:[],'-1':[]};F.forEach(f=>{const e=est2(f),[n,t]=cuenta(f);s[f.id=='awesome'?2:e.a].push(E('li',{},E('a',{href:'#'+f.id},E('span',{className:'et'+(e.a==1?' ab':''),textContent:e.g}),E('b',{textContent:f.n}),E('span',{className:'m',textContent:f.m}),E('span',{textContent:f.que}),E('span',{className:'av2'},'Tenemos '+n+' de '+t+' datos',E('span',{className:'bar'},E('i',{style:'width:'+Math.round(n/t*100)+'%'}))))))});
 $('ls').replaceChildren(...[[2,'Para empezar'],[1,'Abiertos ahora'],[0,'Abren pronto'],[-1,'Hoy cerrados o sin fecha']].filter(([k])=>s[k].length).flatMap(([k,t])=>[E('h3',{textContent:t,style:'margin-top:1.8rem'}),k==-1?E('p',{className:'b',textContent:'Pueden abrirlos igual, para ir juntando lo que piden.'}):null,E('ul',{className:'lis'},...s[k])]).filter(Boolean))}
const veces=x=>F.filter(f=>f.i.some(i=>i[2].includes(x))).length;
$('fl').append(...Object.keys(D).filter(x=>!hay(x)).map(x=>[x,veces(x)+(x=='decide'?99:0)]).sort((a,b)=>b[1]-a[1]).slice(0,6).map(([x])=>E('li',{},E('strong',{textContent:D[x].q}),E('small',{textContent:(D[x].h?D[x].h+' ':'')+priv(x)+(veces(x)>1?'Lo piden '+veces(x)+' fondos.':'Lo pide 1 fondo.')}),casilla(x))));
document.querySelectorAll('.como').forEach(p=>p.textContent=como);
const nombre=i=>{i.value=ls.g().quien||'';i.oninput=()=>{ls.s('quien',i.value);document.querySelectorAll('.quien').forEach(o=>{if(o!==i)o.value=i.value})}};
const conMic=i=>{if(!SR)return i;const g=E('button',{type:'button',className:'mic'}),m=E('p',{className:'ok'});m.setAttribute('role','status');dictar(i,g,m,'¿Quién contesta?','Listo. Corrijan el nombre si hace falta.');return E('div',{className:'cas'},E('div',{className:'dic'},g,i),m)};
{const i=$('qn1'),p=i.parentNode;nombre(i);p.append(conMic(i))}

/* ---- un fondo: a la izquierda el fondo, a la derecha Anómala ---- */
function uno(f){const e=est2(f),[n,t]=cuenta(f);
 const izq=E('aside',{className:'izq'},E('span',{className:'et'+(e.a==1?' ab':''),textContent:e.g}),
  ...[['Qué es',f.que],['Cuánto da',f.m],['Quién puede pedirlo',f.quien],['Cuándo',e.t+(f.desde?' Empiecen a mirar en '+f.desde+'.':'')],['A tener en cuenta',f.ojo],f.en?['Idioma','Es en inglés. Los textos que ya tenemos están traducidos por una inteligencia artificial: alguien que sepa inglés los tiene que leer antes de enviar.']:null].filter(Boolean).flatMap(([a,b])=>[E('h3',{textContent:a}),E('p',{textContent:b})]),
  E('div',{className:'lin'},E('a',{className:'bt',href:f.u,target:'_blank',rel:'noopener',textContent:'Ver la página del fondo'})));
 const der=E('div',{},E('h2',{textContent:'Lo que tenemos de Anómala'}),E('p',{className:'b'},E('strong',{textContent:'Tenemos '+n+' de '+t+' datos. '}),f.nota),E('p',{className:'b',textContent:como}));
 const qi=E('input',{type:'text',id:'qn2',className:'quien',maxLength:60});nombre(qi);der.append(E('div',{className:'qn'},E('label',{htmlFor:'qn2',textContent:'¿Quién contesta? (opcional)'}),conMic(qi)));
 f.i.forEach(([ti,max,ids],k)=>{const s=est([ti,max,ids]),L=ids.filter(pub),c=E('section',{className:'it'});const tx=l=>L.map(x=>D[x][l]).filter(Boolean).join('\n\n');
  c.append(E('h3',{},(k+1)+'. '+ti,E('span',{textContent:s})));if(max)c.append(E('small',{textContent:'Acepta hasta '+max.toLocaleString('es-AR')+' caracteres.'}));
  if(L.length){const es=tx('es'),en=tx('en');c.append(E('p',{className:'tex',textContent:es}));const l=E('div',{className:'lin'});const b=E('button',{type:'button',textContent:f.en?'Copiar en inglés':'Copiar'});b.setAttribute('aria-label',b.textContent+': '+ti);b.onclick=()=>copiar(f.en?en:es,b);l.append(b);c.append(l);
   if(f.en)c.append(E('details',{className:'tr'},E('summary',{textContent:'Leer la versión en inglés'}),E('p',{className:'tex',lang:'en',textContent:en})));L.forEach(x=>c.append(cambiar(x)))}
  ids.filter(x=>D[x].p&&D[x].ok).forEach(x=>c.append(E('p',{className:'ya2',textContent:'Ya lo tenemos, guardado aparte porque es privado: '+D[x].q})));
  ids.filter(x=>!hay(x)).forEach(x=>c.append(hueco(x)));der.append(c)});
 const fa=[...new Set(f.i.flatMap(i=>i[2]))].filter(x=>!hay(x)).length,pr=E('section',{className:'it'});pr.append(E('h3',{textContent:'Para presentarse'}),E('p',{className:'b',textContent:fa?(fa==1?'Todavía falta 1 dato.':'Todavía faltan '+fa+' datos.')+' Complétenlos primero.':'No falta ningún dato. Léanlo todo una vez más, en voz alta.'}));
 if(e.a==0)pr.append(E('p',{className:'b',textContent:'Todavía no lo envíen: '+e.g.toLowerCase()+'.'}));if(e.a==-1)pr.append(E('p',{className:'b',textContent:'Ahora no se puede enviar. Pueden dejarlo listo para cuando abra.'}));
 if(f.fin)pr.append(E('p',{className:'b',textContent:f.fin}));if(f.ap)pr.append(E('p',{className:'b',textContent:'Copien cada texto y péguenlo en la pregunta del mismo tema. Pidan que otra persona lo lea antes de enviar.'}),E('div',{className:'lin'},E('a',{className:'bt fu',href:f.ap,target:'_blank',rel:'noopener',textContent:'Abrir el formulario'})));der.append(pr);
 $('u1').textContent=f.n;$('u2').replaceChildren(izq,der)}
let pos=0,antes=null;function ruta(){const f=F.find(x=>'#'+x.id==location.hash);const era=!$('uno').hidden;$('uno').hidden=!f;$('todo').hidden=!!f;document.title=(f?f.n+' · ':'')+'Anómala: fondos';
 if(f){uno(f);if(!era){antes=f.id}scrollTo({top:0,behavior:'instant'});$('u1').focus({preventScroll:true});if(!$('au').paused)$('play').click()}
 else if(era){const h=location.hash.slice(1);if(h&&h!='fondos'&&$(h))$(h).scrollIntoView({behavior:'instant'});else{const a=document.querySelector('.lis a[href="#'+antes+'"]');if(a){a.scrollIntoView({block:'center',behavior:'instant'});a.focus({preventScroll:true})}}}}
lista();fechas();addEventListener('hashchange',ruta);ruta();document.addEventListener('visibilitychange',()=>{if(!document.hidden)lista()});

/* ---- lo que alguien haya escrito en la versión anterior no se pierde ---- */
try{const t=[['anomala-awesome-v1'],['anomala-textos-v1'],['anomala-lista-v1'],['anomala-respuestas-v1']].flatMap(([k])=>{const v=JSON.parse(localStorage.getItem(k)||'null');return!v?[]:Array.isArray(v)?v.map(r=>r.p+': '+r.r):Object.entries(v).filter(([c,x])=>String(x).trim()&&!/^[gby]_/.test(c)).map(([c,x])=>c.replace(/^x_|^en_/,'')+': '+x)});if(t.length){$('viejo').hidden=false;$('cv').onclick=e=>copiar(t.join('\n\n'),e.target)}}catch(e){}
'''
b64=lambda n:"data:image/png;base64,"+base64.b64encode(open(d+'/src/'+n+'.png','rb').read()).decode()
J=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
for k,v in (('__G__',G),('__D__',DP),('__F__',F),('__C__',C),('__PE__',CAL.periodos())): js=js.replace(k,J(v))
h=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Anómala: fondos</title><style>{css}</style></head><body>
<nav class="top" aria-label="Secciones"><div class="f"><a href="#fondos">Fondos</a><a href="#fechas">Fechas</a><a href="#faltan">Qué falta</a><a href="#guia">Guía</a><a href="../">Ver la página</a></div></nav>
<main>
<div id="uno" class="f" hidden><a class="bt" href="#fondos">Volver a los fondos</a><h1 id="u1" tabindex="-1" style="margin-top:1.1rem;outline:0"></h1><div class="dos" id="u2"></div><a class="arr" href="#fondos">Volver a los fondos</a></div>
<div id="todo">
<section class="f ini" id="guia"><h1>Fondos para Anómala</h1><p class="b">Elijan un fondo. Van a ver qué pide y, al lado, lo que ya tenemos escrito y lo que falta.</p>
<p class="b" id="viejo" hidden><strong>Tienen respuestas de la versión anterior guardadas en este aparato.</strong> <button id="cv" type="button">Copiar esas respuestas</button></p>
<div class="lin"><a class="bt fu gr" href="#fondos">Elegir un fondo</a><button class="gr" id="oir">Escuchar la guía</button></div></section>
<section class="f" id="fondos"><h2>Elijan un fondo</h2><div id="ls"></div><p class="b">Relevado el 19 de diciembre de 2026. Montos, fechas y condiciones pueden cambiar: antes de presentarse, lean las bases.</p></section>
<section class="f" id="fechas"><h2>Fechas</h2><p class="b">El calendario de los fondos. Cada fondo tiene su color. Toquen un día con rayitas de color y los lleva a ese fondo. Si además lo quieren en su propio calendario, súmenlo con estos botones: se actualiza solo.</p>
<div class="lin"><a class="bt fu" href="{CAL.GOOGLE}" target="_blank" rel="noopener">Sumar a mi Google Calendar</a><a class="bt" href="webcal://{CAL.ICS.split('://')[1]}">Sumar a otro calendario (iPhone)</a></div>
<div id="cal" class="cal"></div><p class="b"><strong>Reciben todo el año:</strong> <span id="siempre"></span>.</p><p class="b"><strong>Todavía sin fecha nueva:</strong> <span id="sinf"></span>. Las avisamos cuando abran.</p></section>
<section class="f" id="faltan"><h2>Lo que más falta</h2><p class="b">Cada dato se escribe una sola vez y sirve para todos los fondos que lo piden. Empiecen por estos.</p><p class="b como"></p><div class="qn"><label for="qn1">¿Quién contesta? (opcional)</label><input id="qn1" class="quien" type="text" maxlength="60"></div><ul class="faltan" id="fl"></ul><p class="b"><strong>No escriban</strong> números de DNI, CUIT o CBU, ni diagnósticos o datos de salud.</p></section>
<section class="f"><h2>La guía, paso a paso</h2><div id="deck" role="region" aria-label="Guía con voz"><div class="dia"><div><h3 id="dt"></h3><p class="s" id="ds"></p><ul id="dp"></ul><a class="bt" id="irs" style="margin-top:1rem" href="#fondos"></a></div><img id="di" alt=""></div><div id="sub"><span id="subt"></span></div><div id="barra"><i id="bi"></i></div>
<div class="ctl"><button class="fu" id="play">Escuchar</button><button id="ant">Anterior</button><button id="sig">Siguiente</button><button id="cc">Ocultar subtítulos</button><select id="vel" aria-label="Velocidad de la voz" style="width:auto;min-height:44px"><option value=".8">Más lento</option><option value="1" selected>Velocidad normal</option><option value="1.25">Más rápido</option></select><span id="num"></span></div></div>
<audio id="au" preload="auto"></audio><p id="err" class="b" role="alert" hidden>No se pudo reproducir la voz. Pueden leer el texto completo acá abajo.</p>
<details class="tr"><summary>Leer la guía completa</summary><div id="tra"></div></details></section>
<section class="f"><div class="av"><strong>Estos textos son un comienzo. Ustedes los pueden hacer mucho mejor.</strong><p>Los escribió una inteligencia artificial a partir del PDF de la compañía. No estuvo en los ensayos ni conoce a las personas. Cambien todo lo que no suene a ustedes.</p></div></section>
</div></main><footer class="f"><a href="../">Ver la página de Anómala Escénica Sur</a></footer>
<script type="application/json" id="dib">{J({k:b64(k) for k in ('smile','together','glass','shapes')})}</script><script>{js}</script></body></html>'''
h=re.sub(r'\{\{([\w.\-]+woff2)\}\}',lambda x:"data:font/woff2;base64,"+base64.b64encode(open(d+'/src/'+x[1],'rb').read()).decode(),h)
import hashlib;V=hashlib.sha256(h.encode()).hexdigest()[:10];h=h.replace('@@VER@@',V);open(d+'/../fondos/version.txt','w').write(V);open(d+'/../fondos/calendario.ics','w',newline='').write(CAL.ics(CAL.eventos()))
open(d+'/../fondos/index.html','w').write(h);print('fondos',len(h)//1024,'KB')
