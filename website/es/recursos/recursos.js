/* Only the two public facets persist in the URL. Search is local and transient. */
const controls = document.getElementById('filters');
if (controls) {
  const sheets = [...document.querySelectorAll('.sheet')];
  const query = document.getElementById('query');
  const topic = document.getElementById('topic');
  const level = document.getElementById('level');
  const count = document.getElementById('materials');
  const empty = document.getElementById('empty');
  const clean = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const labels = sheets.map((sheet) => clean(sheet.textContent + " " + sheet.dataset.search));
  const refresh = () => {
    const words = clean(query.value.trim()).split(/\s+/);
    let visible = 0;
    sheets.forEach((sheet, i) => {
      sheet.hidden = (topic.value && topic.value !== sheet.dataset.topic)
        || (level.value && level.value !== sheet.dataset.level)
        || !words.every((word) => labels[i].includes(word));
      if (!sheet.hidden) visible++;
    });
    count.textContent = visible === 1 ? '1 ficha' : visible + ' fichas';
    empty.hidden = visible !== 0;
    const url = new URL(location.href);
    for (const [field, key] of [[topic, 'tema'], [level, 'nivel']]) {
      if (field.value) url.searchParams.set(key, field.value);
      else url.searchParams.delete(key);
    }
    if (url.href !== location.href) history.replaceState(null, '', url);
  };
  const initial = new URLSearchParams(location.search);
  topic.value = initial.get('tema') || '';
  level.value = initial.get('nivel') || '';
  if (!topic.value) topic.selectedIndex = 0;
  if (!level.value) level.selectedIndex = 0;
  controls.hidden = false;
  controls.addEventListener('input', refresh);
  document.getElementById('clear').addEventListener('click', () => {
    query.value = topic.value = level.value = '';
    refresh();
    query.focus();
  });
  window.addEventListener('pageshow', refresh);
  refresh();
}
