/* OM KADAM — V4: The Architecture of Curiosity */

const state = {
  profile: null,
  catalog: null,
  activity: null,
  domain: "all",
  language: "all",
  query: "",
  constellationOpen: false,
};

const qs = (s) => document.querySelector(s);
const el = (tag, attrs = {}, children = []) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") node.className = v;
    else if (k === "text") node.textContent = v;
    else if (k.startsWith("on") && typeof v === "function") node.addEventListener(k.slice(2), v);
    else if (v !== null && v !== undefined) node.setAttribute(k, String(v));
  }
  for (const c of children) {
    if (c !== null && c !== undefined) node.append(c);
  }
  return node;
};

function renderFlagships() {
  const byId = Object.fromEntries(state.catalog.projects.map((p) => [p.id, p]));
  const order = state.catalog.flagshipOrder || state.catalog.projects.filter((p) => p.tier === "flagship").map((p) => p.id);
  const items = order.map((id) => byId[id]).filter(Boolean);
  const host = qs("#showcase-list");
  host.replaceChildren(
    ...items.map((p, idx) => {
      const accent = p.accent || "#E7C99B";
      const num = String(idx + 1).padStart(2, "0");
      const media = el("a", {
        href: p.caseStudyUrl || p.url,
        class: "showcase-media",
        style: `--accent:${accent}`,
        "aria-label": `Open ${p.name} case study`,
      }, [
        el("img", { src: p.imageUrl, alt: `${p.name} application screenshot`, loading: idx < 2 ? "eager" : "lazy" }),
      ]);

      const actions = [];
      if (p.liveUrl) actions.push(el("a", { href: p.liveUrl, target: "_blank", rel: "noopener noreferrer", class: "case-btn is-primary", text: "Live Application" }));
      if (p.videoUrl) actions.push(el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", class: "case-btn", text: "Watch Demo" }));
      actions.push(el("a", { href: p.url, target: "_blank", rel: "noopener noreferrer", class: "case-btn", text: "GitHub" }));
      actions.push(el("a", { href: p.caseStudyUrl || p.url, class: "case-btn", text: "Case Study" }));

      const collab = p.isFork ? " · SMART Lab Collaboration" : "";
      const head = el("div", { class: "showcase-head" }, [
        p.logoUrl ? el("img", { src: p.logoUrl, alt: `${p.name} official logo`, class: "project-logo", loading: idx < 2 ? "eager" : "lazy" }) : null,
        el("h3", { text: p.name }),
      ]);

      const copy = el("div", { class: "showcase-copy", style: `--accent:${accent}` }, [
        el("div", { class: "showcase-index", text: `${num} — ${p.type.toUpperCase()}${collab}` }),
        head,
        el("p", { text: p.description }),
        p.metricBadge ? el("div", { class: "showcase-metric", text: p.metricBadge }) : null,
        p.limitation ? el("p", { class: "showcase-note", text: p.limitation }) : null,
        el("div", { class: "showcase-actions" }, actions),
      ]);

      return el("article", { class: `showcase-item ${idx % 2 === 1 ? "is-flipped" : ""}`, style: `--accent:${accent}` }, [media, copy]);
    })
  );
}

function renderMilestones() {
  qs("#milestones-list").replaceChildren(
    ...state.profile.achievements.map((a) =>
      el("div", { class: "arc-row" }, [
        el("div", { class: "arc-date", text: a.date }),
        el("div", {}, [
          el("h3", { text: a.title }),
          el("p", { text: a.organization }),
        ]),
      ])
    )
  );
}

function renderBeyond() {
  qs("#beyond-strip").replaceChildren(
    ...state.profile.beyondCode.map((b) =>
      el("article", { class: "beyond-col" }, [
        el("h3", { text: b.title }),
        el("p", { text: b.note }),
      ])
    )
  );
}

function filteredRepos() {
  const words = state.query.toLowerCase().trim().split(/\s+/).filter(Boolean);
  return state.catalog.projects.filter((p) => {
    if (state.domain !== "all" && p.domain !== state.domain && !(p.secondaryDomains || []).includes(state.domain)) return false;
    if (state.language !== "all" && p.language !== state.language) return false;
    if (words.length) {
      const hay = [p.name, p.repoName, p.description, p.domain, p.language, ...(p.tech || [])].join(" ").toLowerCase();
      if (!words.every((w) => hay.includes(w))) return false;
    }
    return true;
  });
}

function renderArchiveControls() {
  const chipHost = qs("#domain-chips");
  const allBtn = el("button", {
    type: "button",
    class: `chip ${state.domain === "all" ? "is-active" : ""}`,
    text: `All (${state.catalog.totalProjectRepos})`,
    onclick: () => { state.domain = "all"; renderArchiveControls(); renderArchive(); },
  });
  const btns = state.profile.domains.map((d) =>
    el("button", {
      type: "button",
      class: `chip ${state.domain === d.id ? "is-active" : ""}`,
      text: `${d.short} (${state.catalog.domainCounts[d.id] || 0})`,
      onclick: () => { state.domain = d.id; renderArchiveControls(); renderArchive(); },
    })
  );
  chipHost.replaceChildren(allBtn, ...btns);

  const langSel = qs("#archive-lang");
  if (langSel.options.length === 1) {
    Object.keys(state.catalog.languageCounts).forEach((l) => langSel.append(el("option", { value: l, text: l })));
  }
}

function renderArchive() {
  const list = filteredRepos();
  qs("#archive-status").textContent = `${list.length} of ${state.catalog.totalProjectRepos} public project repositories`;
  qs("#archive-list").replaceChildren(
    ...list.map((p) =>
      el("div", { class: "archive-row" }, [
        el("div", { class: "archive-name" }, [
          el("a", { href: p.caseStudyUrl || p.url, target: p.caseStudyUrl ? null : "_blank", rel: p.caseStudyUrl ? null : "noopener noreferrer", text: p.name }),
          el("small", { text: `${p.isFork ? "COLLAB FORK" : "ORIGINAL"} · ${p.pushedAt}` }),
        ]),
        el("div", { class: "archive-desc", text: p.description }),
        el("div", { class: "archive-lang", text: p.language }),
        el("a", {
          href: p.caseStudyUrl || p.url,
          target: p.caseStudyUrl ? null : "_blank",
          rel: p.caseStudyUrl ? null : "noopener noreferrer",
          class: "archive-link",
          text: p.caseStudyUrl ? "Case study →" : "GitHub ↗",
        }),
      ])
    )
  );
  if (state.constellationOpen) drawConstellation();
}

/* Optional lightweight constellation map */
function drawConstellation() {
  const box = qs("#constellation-box");
  const canvas = qs("#constellation-canvas");
  if (!canvas || box.hidden) return;
  const rect = box.getBoundingClientRect();
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(rect.width * dpr);
  canvas.height = Math.round(rect.height * dpr);
  const ctx = canvas.getContext("2d");
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const w = rect.width, h = rect.height, cx = w / 2, cy = h / 2;
  const light = document.documentElement.getAttribute("data-theme") === "light";
  const vis = new Set(filteredRepos().map((p) => p.id));

  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = light ? "rgba(18,20,24,0.1)" : "rgba(243,239,231,0.1)";
  ctx.beginPath(); ctx.ellipse(cx, cy, w * 0.36, h * 0.34, 0, 0, Math.PI * 2); ctx.stroke();

  const hubs = state.profile.domains.map((d, i, arr) => {
    const a = (i / arr.length) * Math.PI * 2 - Math.PI / 2;
    return { ...d, x: cx + Math.cos(a) * w * 0.36, y: cy + Math.sin(a) * h * 0.34, a };
  });

  const nodes = [];
  hubs.forEach((hub) => {
    const ms = state.catalog.projects.filter((p) => p.domain === hub.id);
    ms.forEach((p, idx) => {
      const sa = (idx / Math.max(ms.length, 1)) * Math.PI * 2 + hub.a;
      const d = ms.length === 1 ? 0 : 28 + (idx % 2) * 16;
      nodes.push({ p, x: hub.x + Math.cos(sa) * d, y: hub.y + Math.sin(sa) * d, r: p.tier === "flagship" ? 7 : 4.5, col: p.accent || "#E7C99B" });
    });
    ctx.fillStyle = light ? "#5A5750" : "#9A958B";
    ctx.font = "500 10px JetBrains Mono, monospace";
    ctx.textAlign = "center";
    ctx.fillText(hub.short.toUpperCase(), hub.x, hub.y + (Math.sin(hub.a) < 0 ? -44 : 50));
  });

  nodes.forEach((n) => {
    ctx.globalAlpha = vis.has(n.p.id) ? 0.95 : 0.16;
    ctx.fillStyle = n.col;
    ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2); ctx.fill();
  });
  ctx.globalAlpha = 1;
}

function setTheme(next) {
  document.documentElement.setAttribute("data-theme", next);
  try { localStorage.setItem("om_theme", next); } catch (e) {}
  qs("#btn-theme").textContent = next === "dark" ? "Light" : "Dark";
  if (state.constellationOpen) drawConstellation();
}

async function init() {
  const [profile, catalog, activity] = await Promise.all([
    fetch("./data/profile.json").then((r) => r.json()),
    fetch("./data/projects.json").then((r) => r.json()),
    fetch("./data/activity.json").then((r) => r.json()),
  ]);
  state.profile = profile;
  state.catalog = catalog;
  state.activity = activity;

  qs("#footer-telemetry").textContent = `${catalog.totalProjectRepos} public project repos · ${activity.totalContributions} contributions · ${activity.totalStars} stars`;
  qs("#btn-theme").textContent = document.documentElement.getAttribute("data-theme") === "dark" ? "Light" : "Dark";

  renderFlagships();
  renderMilestones();
  renderBeyond();
  renderArchiveControls();
  renderArchive();

  window.addEventListener("scroll", () => {
    qs("#site-nav").classList.toggle("is-scrolled", window.scrollY > 36);
  }, { passive: true });

  qs("#btn-theme").addEventListener("click", () => {
    setTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
  });
  qs("#archive-search").addEventListener("input", (e) => { state.query = e.target.value; renderArchive(); });
  qs("#archive-lang").addEventListener("change", (e) => { state.language = e.target.value; renderArchive(); });
  qs("#archive-reset").addEventListener("click", () => {
    state.domain = "all"; state.language = "all"; state.query = "";
    qs("#archive-search").value = ""; qs("#archive-lang").value = "all";
    renderArchiveControls(); renderArchive();
  });
  qs("#toggle-constellation").addEventListener("click", () => {
    state.constellationOpen = !state.constellationOpen;
    qs("#constellation-box").hidden = !state.constellationOpen;
    qs("#toggle-constellation").textContent = state.constellationOpen ? "Hide Constellation Map" : "Open Constellation Map";
    if (state.constellationOpen) drawConstellation();
  });
  window.addEventListener("resize", () => { if (state.constellationOpen) drawConstellation(); });
}

init().catch((err) => {
  console.error("Failed to initialize portfolio:", err);
});
