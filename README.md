# Anómala Escénica Sur

- `index.html`: página de la compañía. Se genera con `python3 fuente/pagina.py` desde `fuente/template.html`.
- `fondos/`: guía con voz, fechas, textos, lista y respuestas. Se genera con `python3 fuente/fondos.py`.
- `fuente/guia.py`: guion de la guía; vuelve a generar la voz y los subtítulos.

Lo que se contesta en la página va a una planilla privada, por un programa de Google (`fuente/planilla.py` lo arma). `fuente/compartido.json` tiene la dirección que recibe.

- `fuente/fondos_datos.py`: los fondos y los textos de Anómala. Lo privado solo dice «sí».
- `fuente/leer_planilla.py`: qué contestaron desde la última vez (pide `fuente/clave.txt`, que no está acá).
- `fuente/comprobar.py`: correr siempre antes de publicar.
