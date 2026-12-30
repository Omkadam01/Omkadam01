/* V5 — Dedicated Repository Archive Controller */

const state = {
  profile: null,
  catalog: null,
  domain: "all",
  language: "all",
  kind: "all",
  query: "",
  constellation: false,
};

const qs = (s) => document.querySelector(s);
const el = (tag, attrs = {}, children = []) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") n.className = v;
    else if (k === "text") n.textContent = v;
    else if (k.startsWith("on") && typeof v === "function") n.addEventListener(k.slice(2), v);
    else if (v !== null && v !== undefined) n.setAttribute(k, String(v));
  }
  for (const c of children) if (c !== null && c !== undefined) n.append(c);
  return n;
};

function filtered() {
  const words = state.query.toLowerCase().trim().split(/\s+/).filter(Boolean);
  return state.catalog.projects.filter((p) => {
    if (state.domain !== "all" && p.domain !== state.domain && !(p.secondaryDomains || []).includes(state.domain)) return false;
    if (state.language !== "all" && p.language !== state.language) return false;
    if (state.kind === "original" && p.isFork) return false;
    if (state.kind === "fork" && !p.isFork) return false;
    if (words.length) {
      const hay = [p.name, p.repoName, p.description, p.domain, p.language, ...(p.tech || [])].join(" ").toLowerCase();
      if (!words.every((w) => hay.includes(w))) return false;
    }
    return true;
  });
}

function renderPills() {
  const pills = [
    el("button", {
      type: "button",
      class: `pill ${state.domain === "all" ? "is-active" : ""}`,
      text: `All (${state.catalog.totalProjectRepos})`,
      onclick: () => { state.domain = "all"; renderPills(); renderGrid(); },
    }),
    ...state.profile.domains.map((d) =>
      el("button", {
        type: "button",
        class: `pill ${state.domain === d.id ? "is-active" : ""}`,
        text: `${d.short} (${state.catalog.domainCounts[d.id] || 0})`,
        onclick: () => { state.domain = d.id; renderPills(); renderGrid(); },
      })
    ),
  ];
  qs("#domain-pills").replaceChildren(...pills);

  const sel = qs("#archive-lang");
  if (sel.options.length === 1) {
    Object.keys(state.catalog.languageCounts).forEach((l) => sel.append(el("option", { value: l, text: l })));
  }
}

function renderGrid() {
  const list = filtered();
  qs("#archive-status").textContent = `Showing ${list.length} of ${state.catalog.totalProjectRepos} repositories`;
  qs("#archive-grid").replaceChildren(
    ...list.map((p) => {
      const links = [el("a", { href: p.url, target: "_blank", rel: "noopener noreferrer", text: "GitHub ↗" })];
      if (p.caseStudyUrl) links.unshift(el("a", { href: p.caseStudyUrl, text: "Case Study" }));
      if (p.liveUrl) links.push(el("a", { href: p.liveUrl, target: "_blank", rel: "noopener noreferrer", text: "Live" }));
      if (p.videoUrl) links.push(el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", text: "Demo" }));

      return el("article", { class: "arch-card" }, [
        el("div", { class: "arch-card-top" }, [
          p.logoUrl ? el("img", { src: p.logoUrl, alt: `${p.name} logo`, class: `arch-card-logo ${p.logoDarkBg ? "needs-dark" : ""}` }) : el("span", { class: "arch-card-kind", text: p.language }),
          el("span", { class: "arch-card-kind", text: p.isFork ? "Collab" : "Original" }),
        ]),
        el("h3", { text: p.name }),
        el("p", { text: p.description }),
        el("div", { class: "tech-row" }, (p.tech || []).slice(0, 4).map((t) => el("span", { class: "tech-tag", text: t }))),
        el("div", { class: "arch-card-links" }, links),
      ]);
    })
  );
  if (state.constellation) drawConstellation();
}

function drawConstellation() {
  const box = qs("#constellation-box");
  const canvas = qs("#constellation-canvas");
  if (!canvas || box.hidden) return;
  const r = box.getBoundingClientRect();
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(r.width * dpr);
  canvas.height = Math.round(r.height * dpr);
  const ctx = canvas.getContext("2d");
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const w = r.width, h = r.height, cx = w / 2, cy = h / 2;
  const dark = document.documentElement.getAttribute("data-theme") === "dark";
  const vis = new Set(filtered().map((p) => p.id));

  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = dark ? "rgba(255,255,255,0.1)" : "rgba(17,19,24,0.1)";
  ctx.beginPath(); ctx.ellipse(cx, cy, w * 0.36, h * 0.34, 0, 0, Math.PI * 2); ctx.stroke();

  const hubs = state.profile.domains.map((d, i, arr) => {
    const a = (i / arr.length) * Math.PI * 2 - Math.PI / 2;
    return { ...d, x: cx + Math.cos(a) * w * 0.36, y: cy + Math.sin(a) * h * 0.34, a };
  });
  hubs.forEach((hub) => {
    const ms = state.catalog.projects.filter((p) => p.domain === hub.id);
    ms.forEach((p, idx) => {
      const sa = (idx / Math.max(ms.length, 1)) * Math.PI * 2 + hub.a;
      const dist = ms.length === 1 ? 0 : 28 + (idx % 2) * 14;
      ctx.globalAlpha = vis.has(p.id) ? 0.95 : 0.16;
      ctx.fillStyle = p.accent || (dark ? "#94a3b8" : "#334155");
      ctx.beginPath(); ctx.arc(hub.x + Math.cos(sa) * dist, hub.y + Math.sin(sa) * dist, p.tier === "flagship" ? 7 : 4.5, 0, Math.PI * 2); ctx.fill();
    });
    ctx.globalAlpha = 0.85;
    ctx.fillStyle = dark ? "#98A2B3" : "#565E6B";
    ctx.font = "600 10px JetBrains Mono, monospace";
    ctx.textAlign = "center";
    ctx.fillText(hub.short.toUpperCase(), hub.x, hub.y + (Math.sin(hub.a) < 0 ? -42 : 48));
  });
  ctx.globalAlpha = 1;
}

function initTheme() {
  const btn = qs("#btn-theme");
  const sync = () => { btn.textContent = document.documentElement.getAttribute("data-theme") === "dark" ? "Light" : "Dark"; };
  sync();
  btn.addEventListener("click", () => {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    try { localStorage.setItem("showcase_theme", next); } catch (e) {}
    sync();
    if (state.constellation) drawConstellation();
  });
}

async function init() {
  initTheme();
  const [profile, catalog] = await Promise.all([
    fetch("./data/profile.json").then((r) => r.json()),
    fetch("./data/projects.json").then((r) => r.json()),
  ]);
  state.profile = profile;
  state.catalog = catalog;
  renderPills();
  renderGrid();

  qs("#archive-search").addEventListener("input", (e) => { state.query = e.target.value; renderGrid(); });
  qs("#archive-lang").addEventListener("change", (e) => { state.language = e.target.value; renderGrid(); });
  qs("#archive-kind").addEventListener("change", (e) => { state.kind = e.target.value; renderGrid(); });
  qs("#archive-reset").addEventListener("click", () => {
    state.domain = "all"; state.language = "all"; state.kind = "all"; state.query = "";
    qs("#archive-search").value = ""; qs("#archive-lang").value = "all"; qs("#archive-kind").value = "all";
    renderPills(); renderGrid();
  });
  qs("#toggle-constellation").addEventListener("click", () => {
    state.constellation = !state.constellation;
    qs("#constellation-box").hidden = !state.constellation;
    qs("#toggle-constellation").textContent = state.constellation ? "Hide Constellation Map" : "Open Constellation Map";
    if (state.constellation) drawConstellation();
  });
  window.addEventListener("resize", () => { if (state.constellation) drawConstellation(); });
}

init().catch((err) => console.error("Archive init failed:", err));
