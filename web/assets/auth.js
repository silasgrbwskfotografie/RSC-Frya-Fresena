/* Anmeldung, Passwort vergessen, neues Passwort, Einladung, Ersteinrichtung (AUTH_PAGE in server.py), als Datei wegen der Content-Security-Policy */
const form0 = document.getElementById('f');
let action = form0.dataset.action;
form0.addEventListener('submit', async (e) => {
  e.preventDefault();
  const form = form0;
  if (window.tmhPow && form.querySelector('[data-pow]') && !document.getElementById('s1')?.hidden && !(await tmhPow.ready(form))) return;
  const fd = Object.fromEntries(new FormData(form));
  if (fd.password2 !== undefined && fd.password !== fd.password2) { document.getElementById('err').textContent = 'Die Passwörter stimmen nicht überein.'; return false; }
  const r = await fetch(action, { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-TMH': '1' }, body: JSON.stringify(fd) });
  const d = await r.json().catch(() => ({}));
  if (r.ok && d.need_2fa && document.getElementById('s2')) {   // Anmeldung: Passwort stimmt, jetzt der Code aus der App
    action = '/auth/login2';
    document.querySelectorAll('#s1 input').forEach(i => { i.disabled = true; });
    document.getElementById('s1').hidden = true;
    document.getElementById('s2').hidden = false;
    document.querySelectorAll('#s2 input').forEach(i => { i.disabled = false; });
    document.getElementById('tk').value = d.ticket;
    document.getElementById('c').focus();
    document.getElementById('err').textContent = '';
    return;
  }
  if (!r.ok && window.tmhPow) tmhPow.reset(form);   // Lösung ist verbraucht
  if (r.ok) location.href = d.next || form0.dataset.next;
  else if (d.restart) { document.getElementById('err').textContent = d.error; setTimeout(() => location.reload(), 2500); }
  else document.getElementById('err').textContent = d.error || 'Fehler';
});
