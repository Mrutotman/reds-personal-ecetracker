// Theme presets. Every theme sets the same CSS variables; the editor can override any of them.
window.THEME_VARS = [
  ["bg", "Page background"], ["card", "Card background"], ["line", "Borders"],
  ["ink", "Main text"], ["mute", "Muted text"], ["acc", "Accent"],
  ["ok", "Good / pass"], ["warn", "Warning"], ["bad", "Behind / fail"], ["lock", "Locked"],
  ["s0", "Status 0 (not started)"], ["s1", "Status 1"], ["s2", "Status 2"], ["s3", "Status 3"]
];
window.THEMES = {
  latex:   { name: "LaTeX paper", bg: "#f3f1ea", card: "#fffef9", line: "#d9d6cf", ink: "#1b1b1b", mute: "#666666", acc: "#19468c", ok: "#1e6e3c", warn: "#c86e00", bad: "#aa1e1e", lock: "#a09c94", s0: "#e3dfd6", s1: "#c86e00", s2: "#19468c", s3: "#1e6e3c" },
  light:   { name: "Light",   bg: "#f6f7f9", card: "#ffffff", line: "#e3e6ec", ink: "#1b1f29", mute: "#5d6577", acc: "#3d6fe0", ok: "#1f9d63", warn: "#b7860f", bad: "#d14b3c", lock: "#98a0b0", s0: "#dfe3ea", s1: "#e5b54a", s2: "#5b8cff", s3: "#2fb57a" },
  dark:    { name: "Dark",    bg: "#0f1115", card: "#171a21", line: "#262b36", ink: "#e7e9ee", mute: "#949cb0", acc: "#7aa2ff", ok: "#4cc38a", warn: "#e5b54a", bad: "#e5675a", lock: "#596074", s0: "#2a2f3b", s1: "#e5b54a", s2: "#7aa2ff", s3: "#4cc38a" },
  maroon:  { name: "Maroon & gold", bg: "#faf6f3", card: "#ffffff", line: "#ecdcd5", ink: "#2a1414", mute: "#6e5450", acc: "#800000", ok: "#2d8a55", warn: "#b88a00", bad: "#c0392b", lock: "#a99a96", s0: "#eadfdb", s1: "#e0b236", s2: "#a83a3a", s3: "#2d8a55" },
  ocean:   { name: "Ocean",   bg: "#0b1620", card: "#10202d", line: "#1e3446", ink: "#e3eef7", mute: "#8fa9bd", acc: "#38bdf8", ok: "#34d399", warn: "#fbbf24", bad: "#f87171", lock: "#4b6476", s0: "#1f3547", s1: "#fbbf24", s2: "#38bdf8", s3: "#34d399" },
  forest:  { name: "Forest",  bg: "#f3f6f1", card: "#ffffff", line: "#dbe4d5", ink: "#18241a", mute: "#556556", acc: "#2f7d4a", ok: "#2f7d4a", warn: "#b58a1b", bad: "#b9472f", lock: "#9aa79b", s0: "#dde6d8", s1: "#d9a92c", s2: "#4f9bb0", s3: "#2f7d4a" },
  sepia:   { name: "Sepia",   bg: "#f4ecdf", card: "#fbf6ee", line: "#e3d6c1", ink: "#2e261b", mute: "#6b5d4a", acc: "#9a5b13", ok: "#4f7d3a", warn: "#b07a12", bad: "#a8432c", lock: "#a89a85", s0: "#e6dac6", s1: "#d6a23a", s2: "#7d8fb0", s3: "#4f7d3a" },
  contrast:{ name: "High contrast", bg: "#000000", card: "#0a0a0a", line: "#777777", ink: "#ffffff", mute: "#d0d0d0", acc: "#ffd400", ok: "#3cff8f", warn: "#ffd400", bad: "#ff5c5c", lock: "#9a9a9a", s0: "#444444", s1: "#ffd400", s2: "#5cc8ff", s3: "#3cff8f" }
};

// WCAG contrast ratio between two #rrggbb colors.
window.contrast = function (a, b) {
  const L = h => {
    const n = parseInt(h.replace("#", "").padEnd(6, "0").slice(0, 6), 16);
    return [n >> 16, (n >> 8) & 255, n & 255].map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); })
      .reduce((s, v, i) => s + v * [.2126, .7152, .0722][i], 0);
  };
  const x = L(a), y = L(b);
  return (Math.max(x, y) + .05) / (Math.min(x, y) + .05);
};

// Reading fonts (Settings → Reading). scale evens out fonts that run small or large; lh sets a roomier line height for fonts that need it. Extra fonts live in assets/fonts.css.
window.FONT_LIST = [
  { id: "sans", name: "Sans-serif (default)", group: "Classic", stack: 'system-ui,-apple-system,"Segoe UI",Roboto,sans-serif' },
  { id: "serif", name: "Serif", group: "Classic", stack: '"Latin Modern Roman","CMU Serif",Cambria,Georgia,serif' },
  { id: "latex", name: "LaTeX (Computer Modern)", group: "Classic", stack: 'KaTeX_Main,"Latin Modern Roman","CMU Serif","Computer Modern Serif",Georgia,serif' },
  { id: "inter", name: "Inter", group: "Modern", stack: 'Inter,system-ui,sans-serif' },
  { id: "poppins", name: "Poppins", group: "Modern", stack: 'Poppins,system-ui,sans-serif', scale: .96 },
  { id: "grotesk", name: "Space Grotesk", group: "Modern", stack: '"Space Grotesk",system-ui,sans-serif' },
  { id: "comic", name: "Comic Neue", group: "Fun", stack: '"Comic Neue","Comic Sans MS",cursive', scale: 1.04 },
  { id: "fredoka", name: "Fredoka (rounded)", group: "Fun", stack: 'Fredoka,system-ui,sans-serif' },
  { id: "hand", name: "Patrick Hand (handwritten)", group: "Fun", stack: '"Patrick Hand",cursive', scale: 1.1, lh: 1.5 },
  { id: "typewriter", name: "Special Elite (typewriter)", group: "Retro", stack: '"Special Elite","Courier New",monospace', lh: 1.6 },
  { id: "plexmono", name: "IBM Plex Mono (terminal)", group: "Retro", stack: '"IBM Plex Mono",ui-monospace,monospace', scale: .92 },
  { id: "vt323", name: "VT323 (old CRT)", group: "Retro", stack: 'VT323,ui-monospace,monospace', scale: 1.25, lh: 1.35 },
  { id: "pixel", name: "Minecraft (blocky)", group: "Retro", stack: 'Minecraft,ui-monospace,monospace', scale: .82, lh: 1.75 }
];
window.fontOf = id => window.FONT_LIST.find(f => f.id === id) || window.FONT_LIST[0];
