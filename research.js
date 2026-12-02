/* Progressive enhancement: every page and research interest works without JS. */
const themeButton = document.querySelector('.theme');
let theme;
try { theme = localStorage.getItem('portfolio-theme'); } catch {}
if (theme === 'light' || theme === 'dark') document.documentElement.dataset.theme = theme;
function themeLabel() {
  const light = document.documentElement.dataset.theme !== 'dark';
  themeButton?.setAttribute('aria-label', `Switch to ${light ? 'dark' : 'light'} theme`);
}
themeLabel();
themeButton?.addEventListener('click', () => {
  const next = document.documentElement.dataset.theme !== 'dark' ? 'dark' : 'light';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('portfolio-theme', next); } catch {}
  themeLabel();
});
document.querySelectorAll('[data-lens]').forEach(button => {
  button.addEventListener('click', () => {
    const selected = button.dataset.lens;
    document.querySelectorAll('[data-lens]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    document.querySelectorAll('[data-lens-card]').forEach(card => {
      card.hidden = selected !== 'all' && card.dataset.lensCard !== selected;
    });
    const status = document.getElementById('lens-status');
    if (status) status.textContent = `Showing ${button.textContent.toLowerCase()}.`;
  });
});
