function preferredMermaidTheme() {
  const colorScheme = document.body.getAttribute("data-md-color-scheme");
  return colorScheme === "slate" ? "dark" : "default";
}

function renderMermaid() {
  if (!window.mermaid) {
    return;
  }

  window.mermaid.initialize({
    startOnLoad: false,
    theme: preferredMermaidTheme(),
    securityLevel: "loose"
  });


  window.mermaid.run({ querySelector: ".mermaid" });
}

document$.subscribe(renderMermaid);

