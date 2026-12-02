/* ====================================================================== */
/* Stall: Pferde mit Gesundheit */

/* Jüngster Eintrag je Pferd und Art (ältere sind durch einen neuen ersetzt), wie in notify_tick im Server */
function latestHealth(health) {
  const last = {};
  [...health].sort((a, b) => (a.date || '').localeCompare(b.date || '') || a.id - b.id).forEach(h => { last[h.horse_id + '|' + h.kind] = h; });
  return Object.values(last);
}

App.pages.horses = async (view, args) => {
  await loadAll('horses', 'members');
  const health = await load('horse_health', true);
  if (args[0]) return horseDetail(view, Number(args[0]), health);
  let kind = App._hKind || 'Alle', showInactive = false;
  const draw = () => {
    App._hKind = kind;
    const due = latestHealth(health).filter(h => h.next_due && daysUntil(h.next_due) <= 14);
    let list = App.cache.horses.filter(h => showInactive || Number(h.active) !== 0);
    if (kind !== 'Alle') list = list.filter(h => h.kind === kind);
    list.sort((a, b) => (a.name || '').localeCompare(b.name || ''));
    view.innerHTML = `
      <div class="page-head"><h1>Pferde<small>${App.cache.horses.filter(h => Number(h.active) !== 0).length} im Stall</small></h1>
        <div class="btn-row"><button class="btn" id="h_health">+ Gesundheit eintragen</button><button class="btn primary" id="h_new">+ Pferd</button></div></div>
      ${due.length ? `<div class="card" style="margin-bottom:16px"><h2>Fällig in den nächsten 14 Tagen</h2>
        ${due.sort((a, b) => a.next_due.localeCompare(b.next_due)).map(h => `<div class="sum-row"><span><a href="#/horses/${h.horse_id}"><b>${esc(byId(App.cache.horses, h.horse_id)?.name || '?')}</b></a>: ${esc(h.kind)}${h.details ? ` <span class="muted small">${esc(h.details)}</span>` : ''}</span>${dueBadge(h.next_due)}</div>`).join('')}</div>` : ''}
      <div class="toolbar">${['Alle', ...HORSE_KINDS].map(k => `<button class="btn sm ${k === kind ? 'dark' : ''}" data-k="${k}">${k}</button>`).join('')}
        <label class="check"><input type="checkbox" id="h_inact" ${showInactive ? 'checked' : ''}> inaktive zeigen</label></div>
      <div class="grid g3">${list.map(h => {
        const next = latestHealth(health.filter(x => x.horse_id == h.id)).filter(x => x.next_due).sort((a, b) => a.next_due.localeCompare(b.next_due))[0];
        return `<a class="card horse-tile" href="#/horses/${h.id}" style="text-decoration:none;color:inherit;${Number(h.active) === 0 ? 'opacity:.55' : ''}">
          <div class="ht-img">${h.photo ? `<img src="${esc(h.photo)}" alt="" loading="lazy">` : tabIcon('horse')}</div>
          <div><b>${esc(h.name || '?')}</b> ${Number(h.public) ? '<span class="badge ok" title="auf der Webseite">Web</span>' : ''}
            <div class="muted small">${esc([h.kind, h.breed, h.birth_year].filter(Boolean).join(', '))}</div>
            ${next ? `<div class="small" style="margin-top:4px">${esc(next.kind)}: ${dueBadge(next.next_due)}</div>` : ''}</div></a>`; }).join('') || '<div class="card empty">Noch keine Pferde eingetragen.</div>'}</div>`;
    $$('[data-k]').forEach(b => b.onclick = () => { kind = b.dataset.k; draw(); });
    $('#h_inact').onchange = e => { showInactive = e.target.checked; draw(); };
    $('#h_new').onclick = async () => { const r = await editRecord('horses', F.horses, { kind: 'Schulpferd', active: 1 }, { newTitle: 'Neues Pferd' }); if (r) { await load('horses', true); draw(); } };
    $('#h_health').onclick = async () => { if (await editRecord('horse_health', F.horse_health, { date: todayStr(), kind: 'Impfung' }, { newTitle: 'Gesundheit eintragen' })) App.pages.horses(view, []); };
  };
  draw();
};

async function horseDetail(view, id, health) {
  const h = byId(App.cache.horses, id);
  if (!h) { view.innerHTML = '<div class="card empty">Pferd nicht gefunden. <a href="#/horses">Zurück</a></div>'; return; }
  const owner = byId(App.cache.members, h.owner_member_id);
  const mine = health.filter(x => x.horse_id == id).sort((a, b) => (b.date || '').localeCompare(a.date || ''));
  const current = latestHealth(mine);
  view.innerHTML = `
    <div class="page-head"><h1><a href="#/horses" class="muted" style="text-decoration:none">Pferde</a> / ${esc(h.name)}<small>${esc([h.kind, h.breed, h.sex, h.birth_year].filter(Boolean).join(', '))}</small></h1>
      <div class="btn-row"><button class="btn" id="hd_edit">${App.readOnly ? 'Details' : 'Bearbeiten'}</button><button class="btn primary" id="hd_add">+ Gesundheit</button></div></div>
    <div class="grid g2">
      <div class="card">${h.photo ? `<img src="${esc(h.photo)}" alt="" style="width:100%;border-radius:10px;margin-bottom:12px">` : ''}
        ${[['Besitzer', owner ? fullName(owner) : h.owner], ['Stockmaß', h.height], ['Farbe', h.color], ['Lebensnummer', h.ueln],
          ['Geeignet für', h.suited_for], ['Einheiten pro Tag', h.lessons_max], ['Webseite', Number(h.public) ? 'ja, unter Schulpferde' : 'nein']]
          .filter(x => x[1] !== undefined && x[1] !== null && x[1] !== '').map(([k, v]) => `<div class="sum-row"><span>${k}</span><b>${esc(v)}</b></div>`).join('')}
        ${h.feeding ? `<h3 style="margin-top:14px">Fütterung und Besonderheiten</h3><p style="white-space:pre-line">${esc(h.feeding)}</p>` : ''}
        ${h.notes ? `<h3>Notizen</h3><p style="white-space:pre-line">${esc(h.notes)}</p>` : ''}</div>
      <div class="card"><h2>Nächste Termine</h2>
        ${current.filter(x => x.next_due).sort((a, b) => a.next_due.localeCompare(b.next_due)).map(x => `<div class="sum-row"><span>${esc(x.kind)}</span>${dueBadge(x.next_due)}</div>`).join('') || '<p class="muted">Keine Termine eingetragen.</p>'}</div>
    </div>
    <h2 style="margin-top:20px">Gesundheit</h2>
    ${simpleTable(['Datum', 'Art', 'Details', 'Von', 'Nächster Termin'], mine.map(x => ({ id: x.id, cells: [fmtDate(x.date), esc(x.kind || ''), esc(x.details || ''), esc(x.by || ''),
      x.next_due ? (current.includes(x) ? dueBadge(x.next_due) : `<span class="muted small">${fmtDate(x.next_due)} (ersetzt)</span>`) : ''] })), 'Noch keine Einträge.', 'data-hh')}`;
  const again = () => App.pages.horses(view, [String(id)]);
  $('#hd_edit').onclick = async () => { const r = await editRecord('horses', F.horses, h, { editTitle: h.name }); if (r) { await load('horses', true); r.deleted ? go('#/horses') : again(); } };
  $('#hd_add').onclick = async () => { if (await editRecord('horse_health', F.horse_health, { horse_id: id, date: todayStr(), kind: 'Impfung' }, { newTitle: `Gesundheit: ${h.name}` })) again(); };
  $$('[data-hh]').forEach(b => b.onclick = async () => { if (await editRecord('horse_health', F.horse_health, byId(mine, b.dataset.hh), { editTitle: 'Eintrag' })) again(); });
}
