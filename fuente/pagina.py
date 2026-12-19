import re,base64,os
d=os.path.dirname(os.path.abspath(__file__));m={'jpg':'image/jpeg','png':'image/png','woff2':'font/woff2'}
h=open(d+'/template.html').read()
h=re.sub(r'\{\{([\w.\-]+)\}\}',lambda x:open(d+'/src/'+x[1]).read() if x[1].endswith('.svg') else f"data:{m[x[1].rsplit('.',1)[1]]};base64,"+base64.b64encode(open(d+'/src/'+x[1],'rb').read()).decode(),h)
if 'name="robots"' not in h: h=h.replace('<meta name="viewport"','<meta name="robots" content="noindex">\n<meta name="viewport"',1)
open(d+'/../index.html','w').write(h);print('pagina',len(h)//1024,'KB')
