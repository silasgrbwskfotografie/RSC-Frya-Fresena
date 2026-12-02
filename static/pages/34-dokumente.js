/* ====================================================================== */
/* Dokumente: öffentlich (Webseite /downloads, Kategorie Mitgliedschaft auch unter /mitgliedschaft) oder intern (nur im Hub, lesbar für alle mit einem Leserecht).
   Pflegen dürfen Verein und Medien (Schreibrecht). Dateien liegen unter /media, öffentlich nur über signierte Links (public_file im Server). */
App.pages.documents = async (view) => {
  const w = can('verein|medien', 2);
  const list = await load('documents', true);
  let flt = App._docFlt || 'alle';
  const draw = () => {
    App._docFlt = flt;
    const rows = list.filter(d => flt === 'alle' || (flt === 'public' ? Number(d.public) : !Number(d.public)))
      .sort((a, b) => (a.category || '').localeCompare(b.category || '', 'de') || (a.sort || 0) - (b.sort || 0) || (a.title || '').localeCompare(b.title || '', 'de'));
    view.innerHTML = `
      <div class="page-head"><h1>Dokumente<small>${list.filter(d => Number(d.public)).length} öffentlich, ${list.filter(d => !Number(d.public)).length} intern</small></h1>
        <div class="btn-row"><a class="btn keep" href="/downloads" target="_blank" rel="noopener">Webseite ansehen</a>${w ? '<button class="btn primary" id="doc_new">+ Dokument</button>' : ''}</div></div>
      <div class="toolbar">${[['alle', 'Alle'], ['public', 'Öffentlich'], ['intern', 'Intern']].map(([k, l]) => `<button class="btn sm ${k === flt ? 'dark' : ''}" data-f="${k}">${l}</button>`).join('')}</div>
      ${simpleTable(['Titel', 'Kategorie', 'Sichtbar', 'Datei'], rows.map(d => ({ id: d.id, cells: [
        `<b>${esc(d.title || '?')}</b>${d.description ? `<div class="muted small">${esc(d.description)}</div>` : ''}`, esc(d.category || ''),
        Number(d.public) ? badge('Webseite', 'ok') : badge('intern'),
        d.file ? `<a class="btn sm" href="${esc(d.file)}" target="_blank" rel="noopener" data-stop>Öffnen</a>` : badge('keine Datei', 'warn')] })),
        'Noch keine Dokumente.', 'data-doc')}`;
    $$('[data-f]').forEach(b => b.onclick = () => { flt = b.dataset.f; draw(); });
    $$('[data-stop]').forEach(a => a.addEventListener('click', ev => ev.stopPropagation()));
    const edit = async rec => { if (await editRecord('documents', F.documents, rec, { newTitle: 'Neues Dokument', editTitle: 'Dokument' })) App.pages.documents(view); };
    if ($('#doc_new')) $('#doc_new').onclick = () => edit({ category: 'Sonstiges', sort: 0, public: 0 });
    $$('[data-doc]').forEach(b => b.onclick = () => edit(byId(list, b.dataset.doc)));
  };
  draw();
};
