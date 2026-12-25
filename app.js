// Gemeinsame Hilfsfunktionen für alle Rechner
const FR = {
  // "1.234,5" oder "1234.5" -> Zahl; leer/ungültig -> NaN
  num(v) {
    if (v == null) return NaN;
    let s = String(v).trim().replace(/\s/g, '');
    if (!s) return NaN;
    if (s.includes(',')) s = s.replace(/\./g, '').replace(',', '.');
    const n = Number(s);
    return Number.isFinite(n) ? n : NaN;
  },
  fmt(n, d = 2) {
    return n.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d });
  },
  eur(n) {
    return n.toLocaleString('de-DE', { style: 'currency', currency: 'EUR' });
  },
  // "1:23:45", "23:45" oder "45" (Minuten) -> Sekunden
  time(v) {
    const s = String(v || '').trim();
    if (!s) return NaN;
    const p = s.split(':').map(x => FR.num(x));
    if (p.some(x => !Number.isFinite(x) || x < 0)) return NaN;
    if (p.length === 1) return p[0] * 60;
    if (p.length === 2) return p[0] * 60 + p[1];
    if (p.length === 3) return p[0] * 3600 + p[1] * 60 + p[2];
    return NaN;
  },
  // Sekunden -> "h:mm:ss" oder "m:ss"
  hms(sec) {
    sec = Math.round(sec);
    const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
    const pad = x => String(x).padStart(2, '0');
    return h > 0 ? `${h}:${pad(m)}:${pad(s)}` : `${m}:${pad(s)}`;
  },
  $(id) { return document.getElementById(id); },
  live(ids, fn) {
    ids.forEach(id => {
      const el = FR.$(id);
      if (el) { el.addEventListener('input', fn); el.addEventListener('change', fn); }
    });
    fn();
  }
};
