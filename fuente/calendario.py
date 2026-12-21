# Fechas de los fondos: las usa la página (sección Fechas) y arma fondos/calendario.ics,
# el calendario que cada persona suma a su Google Calendar. Sale de F: no se edita a mano.
import datetime as dt,os,urllib.parse
from fondos_datos import F
WEB='https://camussicamusica.github.io/anomala-escenica-sur/fondos/'
ICS=WEB+'calendario.ics'
GOOGLE='https://calendar.google.com/calendar/r?cid='+urllib.parse.quote('webcal://'+ICS.split('://')[1],safe='')
MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
def corto(f):
    n=f['n'].split(',')[0].split(' (')[0]
    return ''.join(w[0] for w in n.split() if w[0].isupper()) if len(n)>16 else n
def largo(d): return f"{d.day} de {MESES[d.month-1]} de {d.year}"
def ev(f,k,d,t,hacer,**x):
    return dict(id=f['id'],k=k,d=d,t='Anómala · '+t,c=corto(f),hacer=hacer,que=f.get('que',''),m=f.get('m',''),quien=f.get('quien',''),u=f.get('u',''),**x)
def eventos(hoy=None):
    hoy=hoy or dt.date.today();E=[]
    for f in F:
        envio=f.get('ap') or f.get('u')
        if f.get('r')=='mensual':
            a=dt.date(hoy.year+(hoy.month==12),hoy.month%12+1,1) if hoy.day>10 else dt.date(hoy.year,hoy.month,1)
            E.append(ev(f,'abre',a.isoformat(),f"{f['n']}: se puede enviar el pedido",f"Del 1 al 10 de este mes se puede mandar el pedido a {f['n']}. Se envía acá: {envio}. Antes, completen en la página de fondos lo que falta y avísenle a Sofi para armar el texto final.",h=(a+dt.timedelta(9)).isoformat(),mes=1))
        if f.get('c'):
            c=dt.datetime.fromisoformat(f['c'].replace('Z','+00:00'));l=c-dt.timedelta(hours=3);hora=l.strftime('%H:%M')
            E.append(ev(f,'semana',(l.date()-dt.timedelta(7)).isoformat(),f"{f['n']}: cierra en una semana",f"{f['n']} recibe pedidos hasta el {largo(l.date())} a las {hora} de Argentina. Si quieren presentarse, esta semana revisen que esté todo y avísenle a Sofi. {f.get('f','')}"))
            E.append(ev(f,'cierre',l.date().isoformat(),f"{f['n']}: último día para enviar",f"Hoy es el último día para mandar el pedido a {f['n']}: hasta las {hora} de Argentina. Se envía acá: {envio}.",hora=hora,utc=c.strftime('%Y%m%dT%H%M%SZ')))
        if f.get('desde') in MESES:
            m=MESES.index(f['desde'])+1;y=hoy.year+(m<hoy.month)
            E.append(ev(f,'mirar',dt.date(y,m,1).isoformat(),f"{f['n']}: fijarse si abrió la convocatoria",f"Todavía no sabemos cuándo abre {f['n']} este año. Entren a su página oficial ({f['u']}) y fíjense si ya publicaron las fechas. Si abrió, avísenle a Sofi para cargarlas. Dato anterior: {f.get('f','')}"))
    return sorted(E,key=lambda e:(e['d'],e.get('hora','')))
def pagina(E):
    o=[]
    for e in E:
        if not e.get('mes'): o.append(e);continue
        d=dt.date.fromisoformat(e['d'])
        for i in range(12):
            y,m=d.year+(d.month-1+i)//12,(d.month-1+i)%12+1;o.append(dict(e,d=dt.date(y,m,1).isoformat(),h=dt.date(y,m,10).isoformat()))
    return sorted(o,key=lambda e:(e['d'],e.get('hora','')))
def desc(e):
    return f"QUÉ HACER\n{e['hacer']}\n\nQUÉ ES ESTE FONDO\n{e['que']}\nCuánto da: {e['m']}\nQuién puede pedirlo: {e['quien']}\n\nPágina oficial: {e['u']}\nQué pide y qué nos falta: {WEB}#{e['id']}"
def ics(E):
    q=lambda s:s.replace('\\','\\\\').replace(';','\\;').replace(',','\\,').replace('\n','\\n')
    def fold(l):
        b=l.encode();o=[]
        while len(b)>73:
            i=73
            while (b[i]&0xC0)==0x80: i-=1
            o.append(b[:i].decode());b=b[i:]
        return '\r\n '.join(o+[b.decode()])
    sello=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Anomala Escenica Sur//Fondos//ES','CALSCALE:GREGORIAN','METHOD:PUBLISH','X-WR-CALNAME:Anómala: fondos','X-WR-TIMEZONE:America/Argentina/Buenos_Aires','X-WR-CALDESC:Fechas de los fondos para Anómala Escénica Sur. '+WEB,'REFRESH-INTERVAL;VALUE=DURATION:PT12H','X-PUBLISHED-TTL:PT12H']
    for e in E:
        L+=['BEGIN:VEVENT','UID:'+e['id']+'-'+e['k']+'-'+e['d']+'@anomala-fondos','DTSTAMP:'+sello]
        if e.get('utc'):
            L+=['DTSTART:'+e['utc'],'DURATION:PT30M']
        else:
            fin=dt.date.fromisoformat(e.get('h',e['d']))+dt.timedelta(1)
            L+=['DTSTART;VALUE=DATE:'+e['d'].replace('-',''),'DTEND;VALUE=DATE:'+fin.strftime('%Y%m%d')]
            if e.get('mes'): L.append('RRULE:FREQ=MONTHLY;COUNT=12')
        L+=['SUMMARY:'+q(e['t']+(f" (hasta las {e['hora']})" if e.get('hora') else '')),'DESCRIPTION:'+q(desc(e)),'URL:'+WEB+'#'+e['id'],'TRANSP:TRANSPARENT','END:VEVENT']
    return '\r\n'.join(map(fold,L+['END:VCALENDAR']))+'\r\n'
if __name__=='__main__':
    for e in eventos(): print(e['d'],e.get('hora',''),e['t'])

# ---- Calendario de la página: un color por fondo y fechas estimadas ----
# Al sumar un fondo con fechas, darle color en COL. Si está cerrado pero tiene
# fecha del año pasado, sumarlo a EST: (inicio 'MM-DD' o None, cierre 'MM-DD', de dónde sale).
COL={'awesome':'#2f7d4f','claus':'#c2410c','mecenazgo':'#1d4ed8','int':'#7c3aed','iberescena':'#be185d',
     'cceba':'#0e7490','fnaescena':'#a16207','fnaviaje':'#b91c1c','goethe':'#475569'}
EST={'mecenazgo':((2,26),(3,31),'En 2026 fue del 26 de febrero al 31 de marzo.'),
     'int':((4,1),(11,30),'El reglamento prevé de abril a noviembre. En 2026 cerró el 30 de noviembre.'),
     'iberescena':((5,26),(7,23),'En 2026 fue del 26 de mayo al 23 de julio.'),
     'cceba':(None,(7,24),'En 2026 cerró el 24 de julio. No sabemos cuándo abrió ni si habrá otra.'),
     'fnaescena':(None,(9,10),'En 2026 cerró el 10 de septiembre.'),
     'fnaviaje':(None,(11,4),'En 2026 cerró el 4 de noviembre.'),
     'goethe':(None,(10,12),'En 2026 cerró el 12 de octubre, según una fuente no oficial.')}
def periodos(hoy=None):
    hoy=hoy or dt.date.today();P=[]
    for f in F:
        b=dict(id=f['id'],n=f['n'],col=COL.get(f['id'],'#555555'),m=f.get('m',''))
        if f.get('r')=='mensual':
            for i in range(13):
                y,m=hoy.year+(hoy.month-1+i)//12,(hoy.month-1+i)%12+1
                P.append(dict(b,d=dt.date(y,m,1).isoformat(),h=dt.date(y,m,10).isoformat(),t='mes',nota='Se puede mandar el pedido del 1 al 10 de cada mes.'))
        if f.get('c'):
            l=dt.datetime.fromisoformat(f['c'].replace('Z','+00:00'))-dt.timedelta(hours=3)
            P.append(dict(b,d=hoy.isoformat(),h=l.date().isoformat(),hora=l.strftime('%H:%M'),t='ok',nota='Está abierto ahora. '+f.get('f','')))
        if f['id'] in EST:
            a,c,ref=EST[f['id']];y=hoy.year
            if dt.date(y,*c)<hoy: y+=1
            P.append(dict(b,d=dt.date(y,*(a or c)).isoformat(),h=dt.date(y,*c).isoformat(),t='est',nota='Fecha estimada, todavía no confirmada. '+ref+' Cuando se acerque, fíjense en la página oficial.'))
    return P
