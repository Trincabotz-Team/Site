(function () {
  var THEME_BAR_COLORS = {
    light: '#F6F8FA',
    dark: '#0E1221',
    midnight: '#000000'
  };
  try {
    var saved = localStorage.getItem('trincabotz_theme') || localStorage.getItem('app_theme') || 'dark';
    var root = document.documentElement;
    root.classList.remove('theme-light', 'theme-dark', 'theme-midnight');
    if (saved === 'light') {
      root.classList.add('theme-light');
    } else if (saved === 'midnight') {
      root.classList.add('theme-dark', 'theme-midnight');
    } else {
      root.classList.add('theme-dark');
    }
    var meta = document.getElementById('meta-theme-color') || document.querySelector('meta[name="theme-color"]');
    if (meta && THEME_BAR_COLORS[saved]) {
      meta.setAttribute('content', THEME_BAR_COLORS[saved]);
    }
  } catch (e) {}
})();
