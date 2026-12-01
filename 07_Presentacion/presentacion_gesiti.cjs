// Rebuild with Node.js, pptxgenjs and the OpenAI slides skill installed.
// Optional: set SLIDES_HELPERS to the path of its pptxgenjs_helpers directory.
const path = require('node:path');
const PPTX = require('pptxgenjs');
const helpers = process.env.SLIDES_HELPERS || path.join(
  require('node:os').homedir(), '.codex', 'skills', 'slides', 'assets', 'pptxgenjs_helpers',
);
const { warnIfSlideHasOverlaps, warnIfSlideElementsOutOfBounds } = require(path.join(helpers, 'layout.js'));

const deck = new PPTX();
deck.layout = 'LAYOUT_WIDE';
deck.author = 'Equipo GESITI 2026B';
deck.title = 'Arquitectura multiagente con MCP para asistencia social';
deck.lang = 'es-PE';
// Set both variables to the installed UNSA faces when Arcon Light/Bold are available.
const bodyFace = process.env.GESITI_FONT_LIGHT || 'Arial';
const headingFace = process.env.GESITI_FONT_BOLD || 'Arial';
deck.theme = { headFontFace: headingFace, bodyFontFace: bodyFace, lang: 'es-PE' };

const C = {
  bg: 'FAF9F8', ink: '141E42', muted: '525252', line: '999999',
  accent: '5E151D', light: 'F0C4C9', white: 'FFFFFF', soft: 'F4E9EA', dark: '141E42',
};
const W = 13.333333;
const H = 7.5;
const M = 0.76;

function text(slide, s, x, y, w, h, opt = {}) {
  slide.addText(s, {
    x, y, w, h, margin: 0, breakLine: false, valign: 'mid',
    fontSize: 20, color: C.ink, ...opt,
    fontFace: opt.bold ? headingFace : bodyFace,
    bold: Boolean(opt.bold && headingFace === bodyFace),
  });
}
function line(slide, x1, y1, x2, y2, color = C.line, width = 1) {
  slide.addShape(deck.ShapeType.line, {
    x: x1, y: y1, w: x2 - x1, h: y2 - y1, line: { color, width },
  });
}
function base(title, sub) {
  const s = deck.addSlide();
  s.background = { color: C.bg };
  text(s, title, M, 0.64, W - 2 * M, 0.65, { fontSize: 32, bold: true });
  text(s, sub, M, 1.45, W - 2 * M, 0.48, { fontSize: 17, color: C.muted });
  line(s, M, 2.08, W - M, 2.08);
  return s;
}
function foot(s, label) {
  line(s, M, 6.82, W - M, 6.82);
  text(s, label, M, 6.93, W - 2 * M, 0.2, { fontSize: 9.5, color: C.muted });
}
function notes(s, content) {
  s.addNotes(content);
}

{
  const s = deck.addSlide();
  s.background = { color: C.dark };
  text(s, 'GESITI 2026B  /  UNIVERSIDAD NACIONAL DE SAN AGUSTÍN', M, 0.65, 11.8, 0.3,
    { fontSize: 12, bold: true, color: C.light, charSpacing: 1.05 });
  text(s, 'Arquitectura multiagente con MCP\npara asistencia social', M, 1.3, 11.5, 1.75,
    { fontSize: 44, color: C.white, bold: true });
  text(s, 'Validación funcional de la focalización y la reserva de recursos', M, 3.28, 11.7, 0.48,
    { fontSize: 20, color: C.white });
  line(s, M, 4.32, W - M, 4.32);
  text(s, '¿Cómo verificar un expediente y autorizar la reserva con trazabilidad?', M, 4.67, 11.7, 0.64,
    { fontSize: 23, bold: true, color: C.light });
  text(s, 'Joe Flores · Santiago Callocondo · Piero Mejía · Gabriel Llerena · Paolo Ramírez',
    M, 6.53, 11.7, 0.28, { fontSize: 13.5, color: C.white });
  notes(s, 'Presentar el problema: verificar lo declarado, detectar subsidios previos y controlar la reserva. Describir los modos de falla como escenarios de prueba; no afirmar prevalencia externa.');
}

{
  const s = base('Del problema a la prueba del prototipo', 'Investigación en ciencias del diseño (DSR)');
  const etapas = [
    ['Diseñar', 'Definir agentes, reglas de decisión y separación de privilegios.'],
    ['Implementar', 'Conectar LangGraph con un servidor MCP y un padrón local.'],
    ['Verificar', 'Probar los controles y comparar ambas rutas con la referencia.'],
  ];
  etapas.forEach(([titulo, desc], i) => {
    const x = M + i * 4.05;
    text(s, titulo, x, 2.62, 3.68, 0.48, { fontSize: 26, bold: true, color: C.accent });
    text(s, desc, x, 3.29, 3.62, 1.15, { fontSize: 21, valign: 'top' });
  });
  text(s, 'Configuración evaluada: modelo simulado, ejecución local y casos controlados.',
    M, 5.43, 11.4, 0.6, { fontSize: 17, color: C.muted });
  foot(s, 'Informe IEEE · Introducción y metodología');
  notes(s, 'El objetivo es validar funcionalmente el flujo y caracterizar el cotejo exacto. Vía A, evaluación con operadores y un modelo real quedan como trabajo futuro.');
}

{
  const s = base('Dos fuentes, evaluadas por separado', 'Cada lote contiene expedientes con una decisión de referencia.');
  const grupos = [
    ['S', '1.000 expedientes', 'Perfiles, identidades, sectores e historiales completamente sintéticos.'],
    ['C', '1.000 expedientes', 'Perfiles de hogares de ENAHO 2025. Identidades, sectores e historiales sintéticos.'],
  ];
  grupos.forEach(([fuente, n, detalle], i) => {
    const x = M + i * 6.0;
    text(s, fuente, x, 2.38, 0.98, 0.86, { fontSize: 50, bold: true, color: C.accent });
    text(s, n, x + 1.13, 2.51, 4.32, 0.46, { fontSize: 25, bold: true });
    text(s, detalle, x, 3.53, 5.43, 1.15, { fontSize: 20, valign: 'top' });
  });
  line(s, 6.62, 2.46, 6.62, 4.88);
  text(s, 'En cada lote: 100 duplicados, 150 casos límite y 50 inconsistencias.',
    M, 5.53, 11.8, 0.46, { fontSize: 17.5, color: C.accent, bold: true });
  foot(s, 'DATOS.md · Evidencia I1-4');
  notes(s, 'En C los perfiles se seleccionaron con FACTOR07 y sin reemplazo. Los historiales y las inyecciones son sintéticos. La referencia comparte el baremo del prototipo.');
}

{
  const s = base('El Supervisor controla la decisión y la reserva', 'Arquitectura implementada y verificada con MCP por stdio.');
  text(s, 'Expediente anonimizado', M, 2.46, 4.18, 0.40, { bold: true, fontSize: 20 });
  text(s, 'LangGraph', M, 3.17, 4.18, 0.40, { bold: true, color: C.accent, fontSize: 25 });
  text(s, 'Clasificador · Auditor · Asignador\nSupervisor determinista', M, 3.78, 5.02, 0.89,
    { fontSize: 20, valign: 'top' });
  text(s, 'MockLLM propone y justifica', M, 5.10, 5.0, 0.43, { fontSize: 17, color: C.muted });
  text(s, '→', 5.82, 3.52, 0.68, 0.45, { fontSize: 26, bold: true, color: C.accent, align: 'center' });
  text(s, 'Servidor MCP', 6.85, 2.48, 5.65, 0.46, { bold: true, fontSize: 24 });
  line(s, 6.85, 3.09, 12.53, 3.09);
  text(s, 'Zona A', 6.85, 3.43, 2.55, 0.33, { bold: true, color: C.accent });
  text(s, 'Padrón, subsidios y stock\nSolo lectura', 6.85, 3.99, 2.53, 0.8, { fontSize: 17, valign: 'top' });
  text(s, 'Zona B', 9.83, 3.43, 2.55, 0.33, { bold: true, color: C.accent });
  text(s, 'Reserva revalidada e idempotente', 9.83, 3.99, 2.53, 0.8, { fontSize: 17, valign: 'top' });
  text(s, 'Persistencia en SQLite local', 6.85, 5.10, 5.65, 0.43, { fontSize: 17, color: C.muted });
  foot(s, 'Informe IEEE · Figura 1 · Evidencia I2-5');
  notes(s, 'Explicar la precedencia: inconsistencia, duplicidad, elegibilidad y asignación. Hay salidas tempranas hacia el Supervisor. El servidor revalida la autorización antes de escribir.');
}

{
  const s = base('La misma referencia para ambas rutas', 'Comparación descriptiva sobre los mismos expedientes dentro de cada fuente.');
  const filas = [
    ['Línea base', 'Baremo sobre el perfil declarado.\nCotejo del identificador exacto.'],
    ['Prototipo', 'Contraste con el padrón y cotejo con clave alternativa.\nDictamen determinista y reserva controlada.'],
    ['Indicadores', 'Coincidencia global, detección de duplicidad,\nexclusión errónea y error en casos límite.'],
  ];
  filas.forEach(([r, d], i) => {
    const y = 2.41 + 1.18 * i;
    text(s, r, M, y, 3.0, 0.52, { fontSize: 22, bold: true, color: C.accent });
    text(s, d, 4.0, y, 8.4, 0.81, { fontSize: 19, valign: 'top' });
    if (i < 2) line(s, M, y + 0.97, W - M, y + 0.97);
  });
  foot(s, 'Evidencia I3-2 · Tablas de I4-3');
  notes(s, 'Los tiempos corresponden a máquina. Los intervalos exactos y las matrices describen cada lote. Medir coincidencia es comprobar fidelidad a la referencia compartida.');
}

{
  const s = base('El prototipo detectó más duplicados inyectados', 'Conteos observados en cada lote de evaluación.');
  const widths = [1.42, 2.63, 2.63, 2.45, 2.65];
  const rows = [
    ['Fuente', 'Coincidencia\nLínea base', 'Coincidencia\nPrototipo', 'Duplicados\nLínea base', 'Duplicados\nPrototipo'],
    ['S', '900/1.000', '984/1.000', '50/100', '84/100'],
    ['C', '900/1.000', '986/1.000', '50/100', '86/100'],
  ];
  s.addTable(rows.map((r, i) => r.map((v, j) => ({
    text: v,
    options: {
      fontFace: i === 0 || j === 0 || j === 2 || j === 4 ? headingFace : bodyFace,
      bold: headingFace === bodyFace && (i === 0 || j === 0 || j === 2 || j === 4),
      color: i === 0 ? C.white : j === 2 || j === 4 ? C.accent : C.ink,
      fill: { color: i === 0 ? C.dark : i === 2 ? C.soft : C.white },
      fontSize: i ? 22 : 14,
    },
  }))), {
    x: M, y: 2.51, w: widths.reduce((a, b) => a + b, 0), colW: widths, rowH: 0.7,
    fontFace: bodyFace, margin: [0.13, 0.1, 0.13, 0.1], valign: 'mid', align: 'center',
    border: { type: 'none' }, autoPage: false,
  });
  text(s, 'Inconsistencias señaladas por el prototipo: 50/50 en cada fuente.',
    M, 5.77, 11.7, 0.42, { fontSize: 18, bold: true, color: C.accent });
  foot(s, 'Evidencia I4-3 · Tablas y matrices de S y C');
  notes(s, 'Las omisiones del prototipo se concentran en casos con DNI y apellido alterados. Los resultados corresponden a los lotes controlados; no son estimaciones institucionales.');
}

{
  const s = base('El guardarraíl y la auditoría pasaron sus controles', 'Las pruebas se ejecutaron sobre la configuración local evaluada.');
  const datos = [
    ['4 de 4', 'Expedientes discrepantes', 'Ante desacuerdo deliberado, el Supervisor conservó los cuatro dictámenes.'],
    ['0 / 31.684', 'Coincidencias en S', 'Búsqueda de canarios conocidos en las entradas registradas.'],
    ['0 / 26.662', 'Coincidencias en C', 'Un control separado detectó el canario inyectado.'],
  ];
  datos.forEach(([n, r, d], i) => {
    const x = M + i * 4.0;
    text(s, n, x, 2.52, 3.77, 0.72, { fontSize: 34, bold: true, color: C.accent });
    text(s, r, x, 3.54, 3.75, 0.37, { fontSize: 18, bold: true });
    text(s, d, x, 4.14, 3.6, 1.23, { fontSize: 17, valign: 'top' });
  });
  text(s, 'También se verificaron permisos, idempotencia e integridad de inventario.',
    M, 6.0, 11.7, 0.33, { fontSize: 15, color: C.muted });
  foot(s, 'Evidencias I2-4, I3-1, I4-1 e I4-2');
  notes(s, 'Aclara que los denominadores de privacidad son tokens léxicos auditados. La prueba de concurrencia se hizo con hilos sobre SQLite local.');
}

{
  const s = deck.addSlide();
  s.background = { color: C.dark };
  text(s, 'Conclusión y demostración', M, 0.70, 11.75, 0.65,
    { fontSize: 34, bold: true, color: C.white });
  text(s, 'El Supervisor mantuvo las decisiones del flujo local y los dos lotes mostraron los límites del cotejo exacto.',
    M, 1.63, 11.7, 1.35, { fontSize: 29, bold: true, color: C.white });
  line(s, M, 3.42, W - M, 3.42);
  text(s, 'Demostración', M, 3.84, 5.4, 0.36, { fontSize: 21, bold: true, color: C.light });
  text(s, 'Expediente sintético → consultas MCP → dictamen → reserva cuando corresponde.',
    M, 4.44, 5.45, 1.13, { fontSize: 19, color: C.white, valign: 'top' });
  text(s, 'Alcance', 7.02, 3.84, 5.4, 0.36, { fontSize: 21, bold: true, color: C.light });
  text(s, 'Modelo simulado y referencia compartida. El piloto con una entidad queda como trabajo futuro.',
    7.02, 4.44, 5.45, 1.13, { fontSize: 19, color: C.white, valign: 'top' });
  text(s, 'Preguntas', M, 6.54, 5.0, 0.36, { fontSize: 20, bold: true, color: C.light });
  notes(s, 'Reservar hasta cuatro minutos para cierre y demo. Usar S, cliente stdio y un subconjunto breve. Tener como respaldo la corrida completa archivada. Reservar cinco minutos del bloque para preguntas.');
}

for (const slide of deck._slides) {
  // PptxGenJS stores native table positions in EMU; their bounds are
  // checked in the exported OOXML and the rendered slide.
  const audit = { ...slide, _slideObjects: slide._slideObjects.filter((obj) => obj._type !== 'table') };
  warnIfSlideHasOverlaps(audit, deck);
  warnIfSlideElementsOutOfBounds(audit, deck);
}
deck.writeFile({ fileName: process.argv[2] || path.join(__dirname, 'presentacion_gesiti.pptx') });
