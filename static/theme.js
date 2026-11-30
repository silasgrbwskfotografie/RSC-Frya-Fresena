/* Helles oder dunkles Design vor dem ersten Zeichnen setzen (eigene Datei wegen der Content-Security-Policy, keine Inline-Skripte) */
try { var t = localStorage.getItem('tmh_theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; } catch (e) { /* ohne Speicher: Systemeinstellung */ }
