# Fechas de los fondos: las usa la página (sección Fechas) y arma fondos/calendario.ics,
# el calendario que cada persona suma a su Google Calendar. Sale de F: no se edita a mano.
import datetime as dt,os,urllib.parse
from fondos_datos import F
WEB='https://camussicamusica.github.io/anomala-escenica-sur/fondos/'
ICS=WEB+'calendario.ics'
GOOGLE='https://calendar.google.com/calendar/r?cid='+urllib.parse.quote('webcal://'+ICS.split('://')[1],safe='')
MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
def eventos(hoy=None):
    hoy=hoy or dt.date.today();E=[]
    for f in F:
        if f.get('r')=='mensual':
            a=dt.date(hoy.year+(hoy.month==12),hoy.month%12+1,1) if hoy.day>10 else dt.date(hoy.year,hoy.month,1)
            E.append(dict(id=f['id'],d=a.isoformat(),h=(a+dt.timedelta(9)).isoformat(),t=f"{f['n']}: recibe pedidos",x='Del 1 al 10 de cada mes.',mes=1))
        if f.get('c'):
            c=dt.datetime.fromisoformat(f['c'].replace('Z','+00:00'));l=(c-dt.timedelta(hours=3))
            E.append(dict(id=f['id'],d=(l.date()-dt.timedelta(7)).isoformat(),t=f"{f['n']}: falta una semana",x=f.get('f','')))
            E.append(dict(id=f['id'],d=l.date().isoformat(),hora=l.strftime('%H:%M'),utc=c.strftime('%Y%m%dT%H%M%SZ'),t=f"{f['n']}: último día",x=f.get('f','')))
        if f.get('desde') in MESES:
            m=MESES.index(f['desde'])+1;y=hoy.year+(m<hoy.month)
            E.append(dict(id=f['id'],d=dt.date(y,m,1).isoformat(),t=f"{f['n']}: empezar a mirar si abrió",x=f.get('f','')+' La fecha nueva no está confirmada.'))
    return sorted(E,key=lambda e:(e['d'],e.get('hora','')))
def pagina(E):
    o=[]
    for e in E:
        if not e.get('mes'): o.append(e);continue
        d=dt.date.fromisoformat(e['d'])
        for i in range(12):
            y,m=d.year+(d.month-1+i)//12,(d.month-1+i)%12+1;o.append(dict(e,d=dt.date(y,m,1).isoformat(),h=dt.date(y,m,10).isoformat()))
    return sorted(o,key=lambda e:(e['d'],e.get('hora','')))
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
        L+=['BEGIN:VEVENT','UID:'+e['id']+'-'+e['t'].split(': ')[1].replace(' ','-')+'-'+e['d']+'@anomala-fondos','DTSTAMP:'+sello]
        if e.get('utc'):
            L+=['DTSTART:'+e['utc'],'DURATION:PT30M']
        else:
            fin=dt.date.fromisoformat(e.get('h',e['d']))+dt.timedelta(1)
            L+=['DTSTART;VALUE=DATE:'+e['d'].replace('-',''),'DTEND;VALUE=DATE:'+fin.strftime('%Y%m%d')]
            if e.get('mes'): L.append('RRULE:FREQ=MONTHLY;COUNT=12')
        L+=['SUMMARY:'+q(e['t']+(f" ({e['hora']} de Argentina)" if e.get('hora') else '')),'DESCRIPTION:'+q(e['x']+'\nQué pide y qué falta: '+WEB+'#'+e['id']),'URL:'+WEB+'#'+e['id'],'TRANSP:TRANSPARENT','END:VEVENT']
    return '\r\n'.join(map(fold,L+['END:VCALENDAR']))+'\r\n'
if __name__=='__main__':
    for e in eventos(): print(e['d'],e.get('hora',''),e['t'])
