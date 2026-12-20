(function () {
  var root = document.documentElement;
  var preference;
  var systemTheme = window.matchMedia('(prefers-color-scheme: dark)');

  try {
    preference = localStorage.getItem('theme');
  } catch (error) {
    // The switch remains usable when browser storage is unavailable.
  }
  if (preference !== 'light' && preference !== 'dark') preference = null;

  function applyTheme() {
    var theme = preference || (systemTheme.matches ? 'dark' : 'light');
    root.dataset.theme = theme;
    var button = document.querySelector('.theme-toggle');
    if (!button) return;
    var next = theme === 'dark' ? 'light' : 'dark';
    button.setAttribute('aria-label', 'Switch to ' + next + ' theme');
    button.querySelector('.theme-label').textContent = next === 'dark' ? 'Dark' : 'Light';
    button.querySelector('.theme-icon').textContent = next === 'dark' ? '☾' : '☀';
    button.hidden = false;
  }

  applyTheme();
  document.addEventListener('DOMContentLoaded', function () {
    applyTheme();
    document.querySelector('.theme-toggle').addEventListener('click', function () {
      preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try {
        localStorage.setItem('theme', preference);
      } catch (error) {
        // The current page still switches even if the preference cannot be saved.
      }
      applyTheme();
    });
  });
  if (systemTheme.addEventListener) {
    systemTheme.addEventListener('change', function () {
      if (!preference) applyTheme();
    });
  }
}());
