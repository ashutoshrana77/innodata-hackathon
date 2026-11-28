const DATA_URL = 'factory/out/results.json';
const $ = (selector) => document.querySelector(selector);
let dataset;
const fmt = (n, total) => total ? `${Math.round(n / total * 100)}%` : '—';
const nice = (value) => value.replaceAll('_', ' ');

async function loadData() {
  try {
    const response = await fetch(DATA_URL);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    dataset = await response.json();
  } catch (error) {
    console.error('Could not load the supplied run data:', error);
    $('#model-chart').innerHTML = '<p class="model-empty">Run data could not be loaded. Serve the repository root over HTTP to see the interactive report.</p>';
    return;
  }
  initializeFilters();
  render();
}
function initializeFilters() {
  const families = [...new Set(dataset.results.map((row) => row.family))].sort();
  $('#family-filter').innerHTML = '<option value="all">All families</option>' + families.map((name) => `<option value="${name}">${nice(name)}</option>`).join('');
  const models = [...new Set(dataset.results.map((row) => row.model))];
  $('#model-filter').innerHTML = models.map((name) => `<option value="${name}">${name}</option>`).join('');
  if (models.includes('sim-mid@v2')) $('#model-filter').value = 'sim-mid@v2';
  document.querySelectorAll('#type-filter, #difficulty-filter, #family-filter, #model-filter').forEach((el) => el.addEventListener('change', render));
}
function getFiltered() {
  const type = $('#type-filter').value;
  const difficulty = $('#difficulty-filter').value;
  const family = $('#family-filter').value;
  return dataset.results.filter((row) => (type === 'all' || row.type === type) && (difficulty === 'all' || row.difficulty === difficulty) && (family === 'all' || row.family === family));
}
function modelStats(rows) {
  const grouped = new Map();
  rows.forEach((row) => {
    if (!grouped.has(row.model)) grouped.set(row.model, {passed: 0, total: 0});
    const entry = grouped.get(row.model);
    entry.total += 1;
    if (row.passed) entry.passed += 1;
  });
  return grouped;
}
function render() {
  const rows = getFiltered();
  const tasks = new Set(rows.map((row) => row.task_id));
  $('#task-count').textContent = tasks.size;
  const selectedModel = $('#model-filter').value;
  const stats = modelStats(rows);
  const max = Math.max(1, ...[...stats.values()].map((item) => item.total ? item.passed / item.total * 100 : 0));
  const chart = $('#model-chart');
  if (!stats.size) chart.innerHTML = '<p class="model-empty">No tasks match this selection.</p>';
  else chart.innerHTML = [...stats.entries()].map(([name, item]) => {
    const pct = item.total ? item.passed / item.total * 100 : 0;
    const isSelected = name === selectedModel;
    const width = max < 1 ? 0 : pct / Math.max(100, max) * 100;
    return `<div class="model-row"><span class="model-name ${isSelected ? 'selected' : ''}">${name}</span><div class="bar-track" title="${item.passed} of ${item.total} passed"><div class="bar-fill ${isSelected ? 'highlight' : ''}" style="width:${width}%"></div></div><span class="bar-pct">${fmt(item.passed, item.total)}</span></div>`;
  }).join('');
  renderDifficulty(rows);
  renderFamilies(rows, selectedModel);
  renderFailures(rows, selectedModel);
}
function renderDifficulty(rows) {
  const levels = ['easy', 'medium', 'hard'];
  const container = $('#difficulty-chart');
  container.innerHTML = levels.map((level) => {
    const levelRows = rows.filter((row) => row.difficulty === level);
    const coding = levelRows.filter((row) => row.type === 'coding').length;
    const vision = levelRows.filter((row) => row.type === 'multimodal').length;
    const total = coding + vision;
    const codingWidth = total ? coding / total * 100 : 0;
    const visionWidth = total ? vision / total * 100 : 0;
    return `<div class="difficulty-row"><span class="difficulty-name">${level}</span><div class="difficulty-track" aria-label="${coding} coding and ${vision} multimodal tasks"><div class="difficulty-coding" style="width:${codingWidth}%"></div><div class="difficulty-vision" style="width:${visionWidth}%"></div></div><span class="difficulty-label">${total} TASKS</span></div>`;
  }).join('');
}
function renderFamilies(rows, selectedModel) {
  const modelRows = rows.filter((row) => row.model === selectedModel);
  const families = [...new Set(rows.map((row) => row.family))].sort();
  const container = $('#family-chart');
  if (!families.length) { container.innerHTML = '<span class="family-empty">No family data for this selection.</span>'; return; }
  container.innerHTML = families.map((family) => {
    const familyRows = modelRows.filter((row) => row.family === family);
    const pct = familyRows.length ? familyRows.filter((row) => row.passed).length / familyRows.length * 100 : 0;
    return `<div class="family-row"><span class="family-name">${nice(family)}</span><div class="family-mini-track" title="${fmt(familyRows.filter((row) => row.passed).length, familyRows.length)}"><i style="width:${pct}%"></i></div><span class="family-score">${fmt(familyRows.filter((row) => row.passed).length, familyRows.length)}</span></div>`;
  }).join('');
}
function renderFailures(rows, selectedModel) {
  const failures = rows.filter((row) => row.model === selectedModel && !row.passed);
  const counts = new Map();
  failures.forEach((row) => counts.set(row.failure || 'uncategorized', (counts.get(row.failure || 'uncategorized') || 0) + 1));
  const sorted = [...counts.entries()].sort((a, b) => b[1] - a[1]);
  const max = Math.max(1, ...sorted.map((item) => item[1]));
  $('#failure-list').innerHTML = sorted.length ? sorted.map(([label, count]) => `<div class="failure-row"><span class="failure-label">${nice(label)}</span><div class="failure-track"><i style="width:${count / max * 100}%"></i></div><span class="failure-count">${count}</span></div>`).join('') : '<div class="failure-none">✓ NO FAILURES IN THIS SLICE</div>';
}

$('#copy-command').addEventListener('click', async () => {
  const text = 'pip install -r factory/requirements.txt\ncd factory && python cli.py run';
  const feedback = $('#copy-feedback');
  try {
    await navigator.clipboard.writeText(text);
    feedback.textContent = 'Copied to clipboard';
  } catch {
    feedback.textContent = 'Select the commands above to copy';
  }
  window.setTimeout(() => { feedback.textContent = ''; }, 2200);
});
const menuButton = $('.menu-toggle');
menuButton.addEventListener('click', () => {
  const sidebar = $('.sidebar');
  const isOpen = sidebar.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', String(isOpen));
});
document.querySelectorAll('.nav-link').forEach((link) => link.addEventListener('click', () => {
  $('.sidebar').classList.remove('open');
  menuButton.setAttribute('aria-expanded', 'false');
}));

loadData();
