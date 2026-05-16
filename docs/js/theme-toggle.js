const THEME_KEY = "mcp-enterprise-theme";

function applyStoredTheme() {
  const saved = localStorage.getItem(THEME_KEY);
  if (!saved) {
    return;
  }

  const body = document.body;
  if (saved === "slate") {
    body.setAttribute("data-md-color-scheme", "slate");
  } else {
    body.setAttribute("data-md-color-scheme", "default");
  }
}

function persistThemeChanges() {
  const observer = new MutationObserver(() => {
    const activeScheme = document.body.getAttribute("data-md-color-scheme") || "default";
    localStorage.setItem(THEME_KEY, activeScheme);
  });

  observer.observe(document.body, { attributes: true, attributeFilter: ["data-md-color-scheme"] });
}

document$.subscribe(() => {
  applyStoredTheme();
  persistThemeChanges();
});

