/* ====================================================================== */
/* Probereiten (Bereich Unterricht, auch Mitglieder lesen): Anmeldungen aus dem Kontaktformular (Anliegen Probestunde mit Termin) und die Einstellungen
   (Angebote mit Wochentagen und Uhrzeit, gesperrte Tage, Plätze). Termine berechnet der Server (trial_slots), die Webseite zeigt nur freie der nächsten 4 Wochen. */
const TRIAL_STATUS = ['Neu', 'Bestätigt', 'Erschienen', 'Nicht erschienen', 'Abgesagt'];
const TRIAL_ST_CLS = { Neu: 'warn', 'Bestätigt': 'ok', Erschienen: 'ok', 'Nicht erschienen': '', Abgesagt: '' };
const TRIAL_WD = ['Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag', 'Sonntag'];
const TRIAL_FIELDS = [
  { key: 'status', label: 'Status', type: 'select', options: TRIAL_STATUS },
  { key: 'notes', label: 'Notizen (intern)', type: 'textarea', full: true },
];

App.pages.trial = async (view, args = []) => {
  const tab = args[0] === 'einstellungen' ? 'einstellungen' : '';
  const w = can('unterricht', 2);
  const [list, d] = await Promise.all([load('trial_signups', true), api('trial')]);
  const head = `<div class="page-head"><h1>Probereiten<small>${list.filter(x => x.status === 'Neu').length} neue Anmeldungen</small></h1>
      <div class="btn-row"><a class="btn keep" href="/kontakt?anliegen=probestunde#formular" target="_blank" rel="noopener">Kontaktformular ansehen</a></div></div>
    <div class="toolbar"><a class="btn sm ${tab ? '' : 'dark'}" href="#/trial">Anmeldungen</a><a class="btn sm ${tab ? 'dark' : ''}" href="#/trial/einstellungen">Angebote und Zeiten</a></div>`;

  if (tab === 'einstellungen') {
    const cfg = d.config;
    const dayRow = (x = { wd: 0, time: '' }) => `<div class="row-inline trial-day">
      <select class="input" data-wd>${TRIAL_WD.map((n, i) => `<option value="${i}" ${x.wd === i ? 'selected' : ''}>${n}</option>`).join('')}</select>
      <input class="input" type="time" data-time value="${esc(x.time)}" style="max-width:130px">
      ${w ? '<button class="btn sm ghost danger" data-rmday>Entfernen</button>' : ''}</div>`;
    const offerCard = (o = { name: '', active: false, volti: false, days: [] }) => `<div class="card trial-offer">
      <div class="form"><div class="field full"><label>Angebot<input class="input" data-name maxlength="60" value="${esc(o.name)}" placeholder="z. B. Probestunde Reiten"></label></div></div>
      <label class="check"><input type="checkbox" data-active ${o.active ? 'checked' : ''}> Auf der Webseite anbieten</label>
      <label class="check"><input type="checkbox" data-volti ${o.volti ? 'checked' : ''}> Voltigieren (nur sichtbar, wenn Voltigieren auf der Webseite eingeschaltet ist${d.volti_on ? '' : ', zurzeit aus'})</label>
      <div class="list" data-days style="margin-top:10px">${o.days.map(x => dayRow(x)).join('')}</div>
      ${w ? '<div class="btn-row" style="margin-top:8px"><button class="btn sm" data-addday>+ Zeit</button><button class="btn sm ghost danger" data-rmoffer>Angebot entfernen</button></div>' : ''}</div>`;
    view.innerHTML = `${head}
      <div class="grid g2" id="tr_offers">${cfg.offers.map(o => offerCard(o)).join('')}</div>
      ${w ? '<div class="btn-row" style="margin-top:10px"><button class="btn" id="tr_addoffer">+ Angebot</button></div>' : ''}
      <div class="card" style="margin-top:16px"><h2>Gesperrte Tage und Plätze</h2>
        <div class="form"><div class="field full"><label for="tr_block">Gesperrte Tage (Ferien, Turniere), einer pro Zeile als TT.MM.JJJJ</label>
          <textarea class="input" id="tr_block" rows="5">${esc(cfg.blocked.map(b => `${b.slice(8, 10)}.${b.slice(5, 7)}.${b.slice(0, 4)}`).join('\n'))}</textarea></div>
          <div class="field"><label for="tr_max">Plätze pro Termin (0 = unbegrenzt)</label><input class="input" id="tr_max" type="number" min="0" max="50" value="${cfg.max}"></div></div>
        ${w ? '<div class="btn-row" style="margin-top:12px"><button class="btn primary" id="tr_save">Speichern</button></div>' : ''}</div>
      <div class="card" style="margin-top:16px"><h2>Wählbare Termine (nächste 4 Wochen)</h2>
        ${d.slots.length ? `<div class="list">${d.slots.map(s => `<div class="list-item"><div class="grow"><b>${esc(s.offer)}</b></div><span>${TRIAL_WD[(new Date(s.date + 'T12:00:00').getDay() + 6) % 7]}, ${fmtDate(s.date)}, ${esc(s.time)} Uhr</span></div>`).join('')}</div>`
          : '<p class="muted">Keine Termine. Angebot anschalten und Zeiten eintragen. Ohne Termine bleibt das Kontaktformular eine normale Anfrage.</p>'}
        <p class="muted small" style="margin-top:8px">Adresse der Anmeldung: <a href="${esc(d.url)}" target="_blank" rel="noopener">${esc(d.url)}</a>. Der Ort in der Bestätigung kommt aus Webseite > Texte (Anschrift).</p></div>`;
    const bind = () => {
      $$('[data-rmday]').forEach(b => b.onclick = () => b.closest('.trial-day').remove());
      $$('[data-addday]').forEach(b => b.onclick = () => { $('[data-days]', b.closest('.trial-offer')).insertAdjacentHTML('beforeend', dayRow()); bind(); });
      $$('[data-rmoffer]').forEach(b => b.onclick = () => { if (confirmBox('Dieses Angebot entfernen? Bestehende Anmeldungen bleiben.')) b.closest('.trial-offer').remove(); });
    };
    bind();
    if ($('#tr_addoffer')) $('#tr_addoffer').onclick = () => { $('#tr_offers').insertAdjacentHTML('beforeend', offerCard()); bind(); };
    if ($('#tr_save')) $('#tr_save').onclick = async () => {
      const offers = $$('.trial-offer').map(c => ({ name: $('[data-name]', c).value.trim(), active: $('[data-active]', c).checked, volti: $('[data-volti]', c).checked,
        days: $$('.trial-day', c).map(r => ({ wd: Number($('[data-wd]', r).value), time: $('[data-time]', r).value })).filter(x => /^\d\d:\d\d$/.test(x.time)) })).filter(o => o.name);
      const blocked = $('#tr_block').value.split(/\n/).map(x => x.trim()).filter(Boolean).map(x => {
        const m = x.match(/^(\d{1,2})\.(\d{1,2})\.(\d{4})$/); return m ? `${m[3]}-${m[2].padStart(2, '0')}-${m[1].padStart(2, '0')}` : x;
      });
      try { await api('trial', 'PUT', { offers, blocked, max: Number($('#tr_max').value) || 0 }); toast('Gespeichert'); route(); } catch (e) { alert(e.message); }
    };
    return;
  }

  const st = App._trialFilter || (App._trialFilter = { s: '' });
  const today = todayStr();
  const rows = list.filter(x => !st.s || x.status === st.s)
    .sort((a, b) => ((a.slot_date || '') < today) - ((b.slot_date || '') < today) || ((a.slot_date || '') < today ? (b.slot_date || '').localeCompare(a.slot_date || '') : (a.slot_date || '').localeCompare(b.slot_date || '')));
  view.innerHTML = `${head}
    <div class="toolbar"><select class="input" id="tr_f" style="max-width:220px"><option value="">Alle (${list.length})</option>
      ${TRIAL_STATUS.map(s => `<option ${st.s === s ? 'selected' : ''}>${s}</option>`).join('')}</select></div>
    <div class="table-wrap"><table><thead><tr><th>Termin</th><th>Name</th><th>Kontakt</th><th>Alter / Erfahrung</th><th>Status</th><th></th></tr></thead><tbody>
    ${rows.map(x => `<tr${(x.slot_date || '') < today ? ' style="opacity:.65"' : ''}><td style="white-space:nowrap"><b>${fmtDate(x.slot_date)}</b><div class="muted small">${esc(x.slot_time)} Uhr | ${esc(x.offer)}</div></td>
      <td><b>${esc(x.name)}</b>${x.parent_name ? `<div class="small">Eltern: ${esc(x.parent_name)}</div>` : ''}${x.message ? `<div class="muted small">${esc(x.message)}</div>` : ''}${x.notes ? `<div class="small">Notiz: ${esc(x.notes)}</div>` : ''}</td>
      <td class="small">${x.email ? `<a href="mailto:${esc(x.email)}">${esc(x.email)}</a>` : ''}${x.phone ? `<div>${esc(x.phone)}</div>` : ''}</td>
      <td class="small">${esc(x.age || '-')} | ${esc(x.experience || '-')}</td>
      <td>${w ? `<select class="input" data-trst="${x.id}" style="width:auto">${TRIAL_STATUS.map(s => `<option ${x.status === s ? 'selected' : ''}>${s}</option>`).join('')}</select>` : `<span class="badge ${TRIAL_ST_CLS[x.status] || ''}">${esc(x.status)}</span>`}</td>
      <td class="actions">${w ? `<button class="btn sm ghost" data-tred="${x.id}">Notiz</button><button class="btn sm ghost danger" data-trdel="${x.id}">Löschen</button>` : ''}</td></tr>`).join('')
      || '<tr><td colspan="6" class="empty">Noch keine Anmeldungen.</td></tr>'}
    </tbody></table></div>
    <p class="muted small">Anmeldungen werden 12 Monate nach dem Termin automatisch gelöscht (so steht es in der Datenschutzerklärung). Wer Mitglied wird, bitte unter Mitglieder anlegen.</p>`;
  $('#tr_f').onchange = e => { st.s = e.target.value; route(); };
  $$('[data-trst]').forEach(sel => sel.onchange = async () => { try { await api('trial_signups/' + sel.dataset.trst, 'PUT', { status: sel.value }); invalidate('trial_signups'); toast('Gespeichert'); } catch (e) { alert(e.message); } });
  $$('[data-tred]').forEach(b => b.onclick = async () => { const r = await editRecord('trial_signups', TRIAL_FIELDS, list.find(x => x.id == b.dataset.tred), { editTitle: 'Anmeldung bearbeiten' }); if (r) route(); });
  $$('[data-trdel]').forEach(b => b.onclick = async () => {
    if (!confirmBox('Diese Anmeldung löschen?')) return;
    await api('trial_signups/' + b.dataset.trdel, 'DELETE'); invalidate('trial_signups'); toast('Gelöscht'); route();
  });
};
