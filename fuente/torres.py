# América invertida: redibujo en trazos a partir de la obra de Joaquín Torres García (1943)
def cur(t,k=.16):
    p=[tuple(map(float,a.split(','))) for a in t.split()];d=f'M{p[0][0]:g} {p[0][1]:g}'
    for i in range(len(p)-1):
        a,b,c,e=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
        d+=f'C{b[0]+(c[0]-a[0])*k:.0f} {b[1]+(c[1]-a[1])*k:.0f} {c[0]-(e[0]-b[0])*k:.0f} {c[1]-(e[1]-b[1])*k:.0f} {c[0]:g} {c[1]:g}'
    return d
oeste="358,122 377,117 405,135 422,165 428,200 424,235 432,275 440,315 434,355 440,400 452,440 456,480 470,490 520,505 562,528 580,562 592,600 614,625 604,660 606,695 592,716"
este="358,708 362,670 340,690 325,698 290,688 250,688 200,675 148,660 160,625 177,600 175,560 176,515 205,497 240,462 218,452 235,420 258,395 262,360 275,345 322,341 302,312 305,295 328,280 318,262 335,240 352,225 342,205 355,185 360,165 373,142 358,122"
masa=cur(este)+cur(oeste)[0:0]+'L'+cur(oeste)[1:]+'L358 708Z'
L=lambda *a:''.join(f'M{x} {y}L{u} {v}' for x,y,u,v in a)
X=[(515,196),(559,215),(516,238),(597,260),(618,304),(626,345)]
tr=lambda d,c='':f'<path class="tz {c}" pathLength="1" d="{d}"/>'
s=f'''<svg class="mapa torres anima" viewBox="0 60 690 760" aria-hidden="true">
<path class="masa" d="{masa}"/>
{tr(cur('22,366 120,360 262,358 440,357 550,357 622,366'),'h1')}{tr(cur('4,713 150,709 358,708 480,711 592,717 674,722'),'h2')}
{tr(cur(oeste),'co')}{tr(cur(este),'co')}
{tr(cur('358,708 390,722 425,729 440,722 460,738 487,750'),'ca')}{tr(cur('500,752 530,766 555,758 580,738 600,760 625,757 648,775 640,795'),'ca')}{tr(cur('592,716 606,735 635,740 658,750 652,768 662,790 657,806'),'ca')}
<circle class="pt" cx="406" cy="304" r="7"/>
<g class="sol ap"><circle class="rl" cx="143" cy="199" r="57"/><g class="rayos"><path d="{cur('30,124 65,138 92,162')}{L((126,94,134,141),(210,80,180,148),(206,184,277,173),(190,228,245,265),(100,244,67,297),(27,227,80,213))}"/><circle class="nada" cx="143" cy="199" r="130"/></g></g>
<g class="barco ap"><path d="M66 355L80 322M66 355H190L234 328L192 290M118 276V352M170 271V352M102 290H134L141 340H90ZM96 315H138M152 282H188L194 340H146ZM149 311H191M192 290L196 340L234 328"/></g>
<g class="luna ap"><path class="rl" d="M612 121C650 119 672 148 670 176C668 206 646 221 618 219L620 193L609 186L624 166L611 156L618 140Z"/></g>
{''.join(f'<path class="est ap" style="--i:{i}" d="M{x-9} {y-8}L{x+9} {y+8}M{x+8} {y-9}L{x-8} {y+9}"/>' for i,(x,y) in enumerate(X))}
<g class="pez ap"><path class="rl" d="M576 452C592 434 630 436 646 456C626 464 596 464 576 452L557 443L563 463Z"/><circle class="pt2" cx="627" cy="450" r="5"/></g>
<path class="olas ap" d="M520 482L530 473L543 484L556 474L569 485L582 474L595 485L608 474L622 485L635 475L649 485M556 498L568 508L580 494L593 508L606 495L619 510L632 496L644 511L656 500"/>
<path class="ese ap" d="M352 82C340 70 317 76 317 92C317 110 350 106 350 124C350 142 322 144 314 130"/>
<text class="ap" x="212" y="134" font-size="40">Polo</text><text class="ap" x="28" y="704" font-size="31">Ecuador</text>
</svg>'''
open('src/torres.svg','w').write(s.replace('\n',''));print(len(s))
