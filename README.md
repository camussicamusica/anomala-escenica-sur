# Anómala Escénica Sur

- `index.html`: página de la compañía. Se genera con `python3 fuente/pagina.py` desde `fuente/template.html`.
- `fondos/`: guía con voz, fechas, textos, lista y respuestas. Se genera con `python3 fuente/fondos.py`.
- `fuente/guia.py`: guion de la guía; vuelve a generar la voz y los subtítulos.

Las respuestas compartidas se conectan con `fuente/compartido.json`:
`{"form": "ID público del formulario", "hoja": "ID de la hoja", "e": ["entry.pregunta", "entry.respuesta", "entry.quien"]}`
