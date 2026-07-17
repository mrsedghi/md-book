document$.subscribe(() => {
  if (typeof mermaid !== "undefined") {
    mermaid.initialize({ startOnLoad: false, theme: "default", securityLevel: "strict" });
    mermaid.run({ querySelector: ".mermaid" });
  }
});
