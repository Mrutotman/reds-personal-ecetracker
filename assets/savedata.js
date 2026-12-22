/* "Save & sync" button, top right on every page (hub and reviewers).
   Shows how progress is kept and gives one-file backup / restore for moving to another device.
   The backup holds every saved key of this site except the Gist token ("ecet-gh"), plus scratch paper and pen drawings. */
(function () {
  "use strict";
  if (window.top !== window.self) return;                       // a reviewer inside the hub: the hub's button covers it
  const inReviewer = /\/reviewers\//.test(location.pathname), HUB = inReviewer ? "../../" : "";
  const SKIP = new Set(["ecet-gh"]);                            // never put the token in a file
  const OURS = k => !SKIP.has(k) && (/^ecet/.test(k) || /-(tracker|progress)-v\d+$/.test(k) || /^(de1|edct)-v\d+$/.test(k));
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const synced = () => { try { const c = JSON.parse(localStorage.getItem("ecet-gh") || "{}"); return !!(c.token && c.gist); } catch (e) { return false; } };

  async function backup() {
    const local = {};
    for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (OURS(k)) local[k] = localStorage.getItem(k); }
    let ink = null; try { if (window.aliveInk) ink = await window.aliveInk.export(); } catch (e) {}
    const blob = new Blob([JSON.stringify({ kind: "ecet-backup", v: 1, made: new Date().toISOString(), local, ink })], { type: "application/json" });
    const a = document.createElement("a"); a.href = URL.createObjectURL(blob);
    a.download = "ece-tracker-backup-" + new Date().toISOString().slice(0, 10) + ".json"; document.body.appendChild(a); a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    say("Backup downloaded. Open the site on the other device and press Load backup.");
  }
  function restore(file) {
    const r = new FileReader();
    r.onload = async () => {
      let o; try { o = JSON.parse(r.result); } catch (e) { return say("That file isn't a backup."); }
      if (o.kind === "ecet-backup") {
        if (!confirm("Replace the progress in this browser with the backup?")) return;
        for (const [k, v] of Object.entries(o.local || {})) if (OURS(k)) localStorage.setItem(k, v);
        try { if (o.ink && window.aliveInk) await window.aliveInk.import(o.ink); } catch (e) {}
        say("Backup loaded. Reloading…"); setTimeout(() => location.reload(), 700);
      } else if (o.m && o.ui) {                                  // an older "Export progress" file
        if (!confirm("This is an older progress export (tracker + highlights). Load it?")) return;
        if (o.annot) { localStorage.setItem("ecet-annot", JSON.stringify(o.annot)); delete o.annot; }
        localStorage.setItem("ecet-v2", JSON.stringify(o)); say("Loaded. Reloading…"); setTimeout(() => location.reload(), 700);
      } else say("That file isn't a backup.");
    };
    r.readAsText(file);
  }

  let btn, pop;
  function say(t) { const m = pop && pop.querySelector(".sd-msg"); if (m) { m.textContent = t; m.hidden = false; } }
  function paint() {
    const on = synced();
    btn.innerHTML = `<span aria-hidden="true">${on ? "☁" : "💾"}</span> <span class="sd-t">${on ? "Synced" : "Save & sync"}</span>`;
    btn.classList.toggle("on", on);
    pop.innerHTML = `
      <b class="sd-h">Your progress</b>
      <p>Saves <b>automatically</b> in this browser as you answer — no save button needed. Clearing browser data or a private window will lose it.</p>
      <b class="sd-h">Move to another device</b>
      <ol><li>Here: <button type="button" data-sd="dl">Download backup</button></li>
        <li>Send the file to yourself (Messenger, email, Drive).</li>
        <li>There: open the site → <label class="sd-btn">Load backup…<input type="file" accept=".json" data-sd="up" hidden></label></li></ol>
      <p class="sd-small">One file holds everything: answers in every course, settings, highlights, scratch paper and drawings.</p>
      <b class="sd-h">Keep devices in sync ${on ? '<span class="sd-ok">on</span>' : ""}</b>
      ${on ? `<p>This browser syncs to your GitHub Gist automatically.</p>${window.Sync ? '<button type="button" data-sd="now">Sync now</button>' : ""} <a href="${inReviewer ? HUB + "index.html" : ""}#/settings" target="${inReviewer ? "_blank" : "_self"}">Sync settings</a>`
           : `<p>Optional: link your own GitHub Gist once per device and progress follows you. Your token stays in your browser only.</p><a class="sd-btn" href="${inReviewer ? HUB + "index.html" : ""}#/settings" target="${inReviewer ? "_blank" : "_self"}" data-sd="go">Set up sync</a>`}
      <p class="sd-msg" hidden></p>`;
  }
  function open(v) { pop.hidden = !v; btn.setAttribute("aria-expanded", v); if (v) paint(); }

  function boot() {
    if (document.querySelector(".sd-btn-top")) return;
    btn = document.createElement("button"); btn.type = "button"; btn.className = "sd-btn-top"; btn.setAttribute("aria-haspopup", "dialog");
    pop = document.createElement("div"); pop.className = "sd-pop"; pop.hidden = true; pop.setAttribute("role", "dialog"); pop.setAttribute("aria-label", "Save and sync");
    document.body.append(btn, pop); paint(); open(false);
    btn.addEventListener("click", e => { e.stopPropagation(); open(pop.hidden); });
    pop.addEventListener("click", e => {
      e.stopPropagation();
      const t = e.target.closest("[data-sd]"); if (!t) return;
      if (t.dataset.sd === "dl") backup();
      else if (t.dataset.sd === "now") { say("Syncing…"); window.Sync.pull().then(() => window.Sync.push()).then(() => say("Synced " + new Date().toLocaleTimeString() + ".")); }
      else if (t.dataset.sd === "go") open(false);
    });
    pop.addEventListener("change", e => { if (e.target.dataset.sd === "up" && e.target.files[0]) restore(e.target.files[0]); });
    document.addEventListener("click", () => { if (!pop.hidden) open(false); });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && !pop.hidden) open(false); });
    addEventListener("storage", e => { if (e.key === "ecet-gh") paint(); });
    addEventListener("hashchange", () => setTimeout(() => btn && paint(), 300));
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
