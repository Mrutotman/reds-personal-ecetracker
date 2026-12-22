// stdin: JSON {key: html}; stdout: same with \( \) and \[ \] rendered by KaTeX (as make_reviewer.js does).
const katex = require("../node_modules/katex");
const MACROS = { "\\U": "\\,\\mathrm{#1}", "\\pll": "\\mathbin{\\|}", "\\ans": "{\\color{#2f6fd0}{#1}}", "\\ok": "\\checkmark" };
const r = (src, display) => { try { return katex.renderToString(src.replace(/\\lt\b/g, "<").replace(/\\gt\b/g, ">"), { displayMode: display, throwOnError: true, macros: Object.assign({}, MACROS) }); }
  catch (e) { console.error("KATEX:", e.message.slice(0, 160)); return src; } };
const tex = s => String(s).replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => r(t, true)).replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => r(t, false));
let buf = ""; process.stdin.on("data", d => buf += d).on("end", () => {
  const o = JSON.parse(buf); for (const k in o) o[k] = tex(o[k]); process.stdout.write(JSON.stringify(o));
});
