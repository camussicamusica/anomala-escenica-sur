# Arma el documento compartido (docx, se abre como Google Doc). uv run --with python-docx python doc.py salida.docx
import sys
from docx import Document
from docx.shared import Pt,RGBColor
from docx.enum.text import WD_COLOR_INDEX
from fondos_datos import D,F
HUECO='Escriban acá'
def arma(sal):
    w=Document();w.styles['Normal'].font.name='Arial';w.styles['Normal'].font.size=Pt(12)
    for n in ('Title','Heading 1','Heading 2'): w.styles[n].font.name='Arial';w.styles[n].font.color.rgb=RGBColor(0x21,0x1b,0x34)
    w.add_heading('Anómala: todo lo que sabemos',0)
    for x in ('Busquen una pregunta marcada en amarillo, borren «Escriban acá» y contesten. Una frase alcanza. Se guarda solo.','Lo que ya está escrito también se puede cambiar: ustedes conocen este trabajo mejor que nadie.','No cambien los títulos de las preguntas. No escriban números de DNI, CUIT o CBU, ni diagnósticos o datos de salud.'): w.add_paragraph(x,style='List Bullet')
    n=lambda k:sum(any(k in i[2] for i in f['i']) for f in F)
    tema=None
    for t in dict.fromkeys(v[0] for v in D.values()):
        w.add_heading(t,1)
        for k,v in D.items():
            if v[0]!=t: continue
            w.add_heading(v[1],2)
            p=w.add_paragraph();g=p.add_run(((v[2]+' ') if v[2] else '')+(f'Lo piden {n(k)} fondos.' if n(k)>1 else 'Lo pide 1 fondo.'));g.italic=True;g.font.size=Pt(10);g.font.color.rgb=RGBColor(0x4a,0x45,0x58)
            if v[4] and not v[3]:
                for q in v[4].split('\n\n'): w.add_paragraph(q)
            else: w.add_paragraph().add_run(HUECO).font.highlight_color=WD_COLOR_INDEX.YELLOW
    w.save(sal)
if __name__=='__main__': arma(sys.argv[1]);print('listo',sys.argv[1])
