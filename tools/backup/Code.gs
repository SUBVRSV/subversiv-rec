// SUBVRSV Backup: holt jede Woche das ZIP aller Webseiten von GitHub in dieses Google Drive.
// Das Skript darf nur Dateien sehen, die es selbst angelegt hat. Es behaelt die letzten 4 Backups.
const QUELLE = 'https://github.com/SUBVRSV/subversiv-rec/releases/download/backup/';
const ORDNER = 'SUBVRSV Webseiten Backup';
const BEHALTEN = 4;

function einrichten() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('backup').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(6).create();
  backup();
}

function backup() {
  const P = PropertiesService.getScriptProperties(), start = Date.now();
  const info = JSON.parse(UrlFetchApp.fetch(QUELLE + 'info.json').getContentText());
  let s = JSON.parse(P.getProperty('stand') || 'null');
  if (!s || s.md5 !== info.md5) {
    if (P.getProperty('fertig') === info.md5) { console.log('Schon gesichert: ' + info.datum); return; }
    const name = 'SUBVRSV Backup ' + info.datum + '.zip';
    const r = api('https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable', 'post',
      { name: name, parents: [ordner()], mimeType: 'application/zip' }, { 'X-Upload-Content-Length': String(info.groesse), 'X-Upload-Content-Type': 'application/zip' });
    const h = r.getHeaders();
    s = { md5: info.md5, url: h.Location || h.location, teil: 0, pos: 0 };
    P.setProperty('stand', JSON.stringify(s));
  }
  let id = null;
  while (s.teil < info.teile.length) {
    if (Date.now() - start > 240000) {   // Google erlaubt 6 Minuten am Stueck, der Rest folgt gleich
      ScriptApp.newTrigger('weiter').timeBased().after(60000).create();
      console.log('Pause bei Teil ' + s.teil + ', geht in einer Minute weiter'); return;
    }
    const b = UrlFetchApp.fetch(QUELLE + info.teile[s.teil]).getBlob();
    const n = Math.min(25165824, info.groesse - s.pos);
    const r = UrlFetchApp.fetch(s.url, { method: 'put', contentType: 'application/zip', payload: b, followRedirects: false, muteHttpExceptions: true,
      headers: { 'Content-Range': 'bytes ' + s.pos + '-' + (s.pos + n - 1) + '/' + info.groesse } });
    const c = r.getResponseCode();
    if (c !== 308 && c !== 200 && c !== 201) { P.deleteProperty('stand'); throw new Error('Teil ' + s.teil + ': ' + c + ' ' + r.getContentText().slice(0, 300)); }
    if (c !== 308) id = JSON.parse(r.getContentText()).id;
    s.teil++; s.pos += n; P.setProperty('stand', JSON.stringify(s)); console.log('Teil ' + s.teil + ' von ' + info.teile.length);
  }
  P.deleteProperty('stand');
  const f = JSON.parse(api('https://www.googleapis.com/drive/v3/files/' + id + '?fields=name,size,md5Checksum', 'get').getContentText());
  if (f.md5Checksum !== info.md5) { api('https://www.googleapis.com/drive/v3/files/' + id, 'delete'); throw new Error('Pruefsumme falsch, Datei verworfen'); }
  P.setProperty('fertig', info.md5);
  console.log('Fertig und geprueft: ' + f.name + ', ' + Math.round(f.size / 1e6) + ' MB');
  aufraeumen();
}

function weiter() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'weiter').forEach(t => ScriptApp.deleteTrigger(t));
  backup();
}

function aufraeumen() {
  const q = encodeURIComponent("'" + ordner() + "' in parents and trashed=false and name contains 'SUBVRSV Backup'");
  const L = JSON.parse(api('https://www.googleapis.com/drive/v3/files?orderBy=createdTime%20desc&fields=files(id,name)&q=' + q, 'get').getContentText()).files;
  L.slice(BEHALTEN).forEach(f => { api('https://www.googleapis.com/drive/v3/files/' + f.id, 'patch', { trashed: true }); console.log('Altes Backup im Papierkorb: ' + f.name); });
}

function ordner() {
  const P = PropertiesService.getScriptProperties(); let id = P.getProperty('ordner');
  if (id) { const r = api('https://www.googleapis.com/drive/v3/files/' + id + '?fields=trashed', 'get', null, null, true); if (r.getResponseCode() === 200 && !JSON.parse(r.getContentText()).trashed) return id; }
  id = JSON.parse(api('https://www.googleapis.com/drive/v3/files', 'post', { name: ORDNER, mimeType: 'application/vnd.google-apps.folder' }).getContentText()).id;
  P.setProperty('ordner', id); return id;
}

function api(url, method, body, headers, still) {
  const o = { method: method, headers: Object.assign({ Authorization: 'Bearer ' + ScriptApp.getOAuthToken() }, headers || {}), muteHttpExceptions: !!still };
  if (body) { o.contentType = 'application/json'; o.payload = JSON.stringify(body); }
  return UrlFetchApp.fetch(url, o);
}
