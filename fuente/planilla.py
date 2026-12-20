# Arma el programa de Google (Apps Script) que recibe las respuestas de la página y las guarda en una planilla del Drive de Sofi.
# python3 planilla.py  -> planilla.gs (no se sube: lleva la clave de lectura)
import json,os,secrets
from fondos_datos import D
d=os.path.dirname(os.path.abspath(__file__));c=d+'/clave.txt'
if not os.path.exists(c): open(c,'w').write(secrets.token_urlsafe(24));os.chmod(c,0o600)
Q=[[k,v[0],v[1],'' if v[3] else v[4],'Solo en la planilla' if v[3] else 'Puede ir a la página'] for k,v in D.items()]
open(d+'/planilla.gs','w').write('''// Anómala: recibe las respuestas de la página de fondos y las guarda en una planilla.
const CLAVE = %s;
const PREGUNTAS = %s;
// Se ejecuta la primera vez y cada vez que se agrega una pregunta (siempre al final de la lista).
function preparar() { const l = libro(); l.getSheetByName('Anómala').getRange(2, 1, PREGUNTAS.length, 5).setValues(PREGUNTAS); Logger.log('Planilla lista: ' + l.getUrl()); }
function libro() {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('id');
  if (id) return SpreadsheetApp.openById(id);
  const l = SpreadsheetApp.create('Anómala: respuestas para los fondos');
  const a = l.getSheets()[0].setName('Anómala'), r = l.insertSheet('Todas las respuestas');
  a.getRange(1, 1, 1, 8).setValues([['Código', 'Tema', 'Pregunta', 'Lo que ya teníamos', 'Dónde se ve', 'Última respuesta', 'Quién', 'Cuándo']]).setFontWeight('bold');
  a.getRange(2, 1, PREGUNTAS.length, 5).setValues(PREGUNTAS);
  r.getRange(1, 1, 1, 5).setValues([['Cuándo', 'Código', 'Pregunta', 'Respuesta', 'Quién']]).setFontWeight('bold');
  [a, r].forEach(h => { h.setFrozenRows(1); h.getDataRange().setWrap(true).setVerticalAlignment('top'); });
  a.getRange('F:G').setNumberFormat('@'); r.getRange('D:E').setNumberFormat('@');
  a.hideColumns(1); a.setColumnWidths(3, 2, 320); a.setColumnWidth(6, 380); r.setColumnWidth(3, 320); r.setColumnWidth(4, 420);
  p.setProperty('id', l.getId());
  return l;
}
const texto = (v, n) => { const s = String(v == null ? '' : v).slice(0, n).trim(); return /^[=+@-]/.test(s) ? "'" + s : s; };
const sale = o => ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
function doPost(e) {
  const t = LockService.getScriptLock();
  try {
    t.waitLock(20000);
    const x = JSON.parse(e.postData.contents), i = PREGUNTAS.findIndex(q => q[0] === x.id), v = texto(x.r, 8000), w = texto(x.q, 60);
    if (i < 0 || !v) return sale({ ok: false });
    const l = libro(), r = l.getSheetByName('Todas las respuestas');
    if (r.getLastRow() > 3000) return sale({ ok: false });
    const f = new Date();
    r.appendRow([f, x.id, PREGUNTAS[i][2], v, w]);
    l.getSheetByName('Anómala').getRange(i + 2, 6, 1, 3).setValues([[v, w, f]]);
    SpreadsheetApp.flush();
    return sale({ ok: true });
  } catch (err) { return sale({ ok: false }); } finally { t.releaseLock(); }
}
// Sin clave, solo dice qué preguntas ya tienen respuesta, nunca el contenido. Con la clave, las devuelve para actualizar la página.
function doGet(e) {
  const f = libro().getSheetByName('Todas las respuestas').getDataRange().getValues().slice(1);
  if (e.parameter.clave === CLAVE) return sale({ url: libro().getUrl(), filas: f });
  return sale({ hay: [...new Set(f.map(x => x[1]))] });
}
''' % (json.dumps(open(c).read().strip()),json.dumps(Q,ensure_ascii=False,indent=0)));print('planilla.gs lista')
