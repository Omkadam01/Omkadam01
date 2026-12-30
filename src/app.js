/* OM — Research Universe: Interactive Portfolio & Project Constellation */

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

const state = {
  profile: null,
  catalog: null,
  activity: null,
  domain: "all",
  language: "all",
  type: "all",
  query: "",
  view: "graph",
  mode: "explorer",
  hoveredId: null,
  paletteIndex: 0,
  paletteItems: [],
};

const qs = (sel) => document.querySelector(sel);
const el = (tag, attrs = {}, children = []) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") node.className = v;
    else if (k === "text") node.textContent = v;
    else if (k.startsWith("on") && typeof v === "function") node.addEventListener(k.slice(2), v);
    else if (v !== null && v !== undefined) node.setAttribute(k, String(v));
  }
  for (const child of children) {
    if (child !== null && child !== undefined) node.append(child);
  }
  return node;
};

function domainById(id) {
  return state.profile.domains.find((d) => d.id === id) || { name: id, short: id, color: "#00D9FF" };
}

function getFilteredProjects() {
  const words = state.query.toLowerCase().trim().split(/\s+/).filter(Boolean);
  return state.catalog.projects.filter((p) => {
    if (state.domain !== "all" && p.domain !== state.domain && !(p.secondaryDomains || []).includes(state.domain)) {
      return false;
    }
    if (state.language !== "all" && p.language !== state.language) return false;
    if (state.type === "original" && p.isFork) return false;
    if (state.type === "fork" && !p.isFork) return false;
    if (state.type === "flagship" && p.tier !== "flagship") return false;
    if (words.length) {
      const hay = [p.name, p.repoName, p.description, p.domain, p.language, ...(p.tech || [])].join(" ").toLowerCase();
      if (!words.every((w) => hay.includes(w))) return false;
    }
    return true;
  });
}

/* ---------- Ambient Signal Background ---------- */
function initSignalBackground() {
  const canvas = qs("#signal-bg");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  let w = 0, h = 0, mx = 0.5, my = 0.35, raf = 0;

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = window.innerWidth;
    h = window.innerHeight;
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resize();
  window.addEventListener("resize", resize);
  window.addEventListener("pointermove", (e) => {
    mx = e.clientX / Math.max(w, 1);
    my = e.clientY / Math.max(h, 1);
  }, { passive: true });

  const waves = [
    { color: "#00D9FF", freq: 0.0042, amp: 24, speed: 0.0005, offset: 0.30 },
    { color: "#7955F5", freq: 0.0034, amp: 32, speed: 0.00038, offset: 0.52 },
    { color: "#D9FF83", freq: 0.0052, amp: 16, speed: 0.00062, offset: 0.72 },
  ];

  function draw(t) {
    ctx.clearRect(0, 0, w, h);
    waves.forEach((wv, idx) => {
      ctx.beginPath();
      const baseY = h * (wv.offset + (my - 0.5) * 0.08);
      for (let x = 0; x <= w; x += 28) {
        const y = baseY + Math.sin(x * wv.freq + t * wv.speed + idx * 1.4 + mx * 2.2) * wv.amp;
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = wv.color;
      ctx.globalAlpha = 0.12;
      ctx.lineWidth = 1.4;
      ctx.stroke();
    });
    ctx.globalAlpha = 1;
  }

  function loop(t) {
    draw(t);
    raf = requestAnimationFrame(loop);
  }
  function sync() {
    cancelAnimationFrame(raf);
    if (reducedMotion.matches) draw(0);
    else raf = requestAnimationFrame(loop);
  }
  reducedMotion.addEventListener("change", sync);
  sync();
}

/* ---------- Constellation Canvas ---------- */
const constellation = {
  canvas: null,
  ctx: null,
  tooltip: null,
  nodes: [],
  hubs: [],
  w: 0,
  h: 0,
  raf: 0,
};

function layoutConstellation() {
  const { w, h } = constellation;
  if (!w || !h || !state.profile) return;
  const cx = w / 2, cy = h / 2;
  const rx = Math.min(w * 0.36, 360);
  const ry = Math.min(h * 0.35, 195);
  const domains = state.profile.domains;

  constellation.hubs = domains.map((d, i) => {
    const angle = (i / domains.length) * Math.PI * 2 - Math.PI / 2;
    return {
      ...d,
      x: cx + Math.cos(angle) * rx,
      y: cy + Math.sin(angle) * ry,
      angle,
    };
  });

  const nodes = [];
  constellation.hubs.forEach((hub) => {
    const members = state.catalog.projects.filter((p) => p.domain === hub.id);
    members.forEach((p, idx) => {
      const spread = (idx / Math.max(members.length, 1)) * Math.PI * 2 + hub.angle;
      const dist = members.length === 1 ? 0 : 40 + (idx % 2) * 20;
      nodes.push({
        project: p,
        color: hub.color,
        bx: hub.x + Math.cos(spread) * dist,
        by: hub.y + Math.sin(spread) * dist,
        x: hub.x,
        y: hub.y,
        r: p.tier === "flagship" ? 9.5 : p.tier === "featured" ? 7 : 5.5,
        phase: idx * 0.9 + hub.angle,
      });
    });
  });
  constellation.nodes = nodes;
}

function initConstellation() {
  constellation.canvas = qs("#constellation-canvas");
  constellation.ctx = constellation.canvas.getContext("2d");
  constellation.tooltip = qs("#constellation-tooltip");

  function resize() {
    const rect = constellation.canvas.parentElement.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    constellation.w = Math.max(300, rect.width);
    constellation.h = Math.max(300, rect.height);
    constellation.canvas.width = Math.round(constellation.w * dpr);
    constellation.canvas.height = Math.round(constellation.h * dpr);
    constellation.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    layoutConstellation();
    drawConstellation(0);
  }
  new ResizeObserver(resize).observe(constellation.canvas.parentElement);

  constellation.canvas.addEventListener("pointermove", (e) => {
    const rect = constellation.canvas.getBoundingClientRect();
    const px = e.clientX - rect.left;
    const py = e.clientY - rect.top;
    const hit = findNodeAt(px, py);
    state.hoveredId = hit ? hit.project.id : null;
    constellation.canvas.classList.toggle("is-hover", Boolean(hit));
    if (hit) {
      const p = hit.project;
      const d = domainById(p.domain);
      constellation.tooltip.replaceChildren(
        el("strong", { text: p.name }),
        el("span", { text: `${d.short} · ${p.metricBadge || p.language}` })
      );
      constellation.tooltip.hidden = false;
      const tx = Math.min(px + 14, constellation.w - 270);
      const ty = Math.max(12, py - 58);
      constellation.tooltip.style.left = `${tx}px`;
      constellation.tooltip.style.top = `${ty}px`;
    } else {
      constellation.tooltip.hidden = true;
    }
    if (reducedMotion.matches) drawConstellation(0);
  });

  constellation.canvas.addEventListener("pointerleave", () => {
    state.hoveredId = null;
    constellation.tooltip.hidden = true;
    constellation.canvas.classList.remove("is-hover");
  });

  constellation.canvas.addEventListener("click", (e) => {
    const rect = constellation.canvas.getBoundingClientRect();
    const hit = findNodeAt(e.clientX - rect.left, e.clientY - rect.top);
    if (hit) openProjectModal(hit.project);
  });

  function tick(t) {
    drawConstellation(t);
    constellation.raf = requestAnimationFrame(tick);
  }
  function sync() {
    cancelAnimationFrame(constellation.raf);
    if (reducedMotion.matches) drawConstellation(0);
    else constellation.raf = requestAnimationFrame(tick);
  }
  reducedMotion.addEventListener("change", sync);
  resize();
  sync();
}

function findNodeAt(px, py) {
  let best = null, bestD = 22;
  for (const n of constellation.nodes) {
    const d = Math.hypot(n.x - px, n.y - py);
    if (d < bestD) { bestD = d; best = n; }
  }
  return best;
}

function drawConstellation(t) {
  const { ctx, w, h, hubs, nodes } = constellation;
  if (!ctx || !w || !h) return;
  const cx = w / 2, cy = h / 2;
  ctx.clearRect(0, 0, w, h);

  const visibleIds = new Set(getFilteredProjects().map((p) => p.id));
  const light = document.documentElement.getAttribute("data-theme") === "light";

  // Subtle orbital ellipses
  ctx.save();
  ctx.strokeStyle = light ? "rgba(12,22,38,0.09)" : "rgba(143,163,191,0.12)";
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.ellipse(cx, cy, Math.min(w * 0.36, 360), Math.min(h * 0.35, 195), 0, 0, Math.PI * 2);
  ctx.stroke();
  ctx.beginPath();
  ctx.ellipse(cx, cy, Math.min(w * 0.18, 170), Math.min(h * 0.17, 92), 0, 0, Math.PI * 2);
  ctx.stroke();
  ctx.restore();

  // Update node positions with gentle breathing
  nodes.forEach((n) => {
    const drift = reducedMotion.matches ? 0 : 4.5;
    n.x = n.bx + Math.cos(t * 0.0007 + n.phase) * drift;
    n.y = n.by + Math.sin(t * 0.0006 + n.phase) * drift;
  });

  // Hub spokes & labels
  hubs.forEach((hub) => {
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(hub.x, hub.y);
    ctx.strokeStyle = hub.color;
    ctx.globalAlpha = 0.18;
    ctx.lineWidth = 1;
    ctx.stroke();

    ctx.globalAlpha = 0.88;
    ctx.font = "600 11px ui-monospace, SFMono-Regular, Menlo, monospace";
    ctx.textAlign = "center";
    ctx.fillStyle = light ? "#0C1626" : "#EDF4FF";
    const ly = hub.y + (Math.sin(hub.angle) < -0.2 ? -64 : 74);
    ctx.fillText(hub.short.toUpperCase(), hub.x, Math.max(20, Math.min(h - 18, ly)));
  });

  // Cross-project relationships
  const byId = Object.fromEntries(nodes.map((n) => [n.project.id, n]));
  nodes.forEach((n) => {
    const rels = n.project.related || [];
    rels.forEach((rid) => {
      const target = byId[rid];
      if (!target || rid < n.project.id) return;
      const isFocused = state.hoveredId === n.project.id || state.hoveredId === rid;
      const bothVisible = visibleIds.has(n.project.id) && visibleIds.has(rid);
      ctx.beginPath();
      ctx.moveTo(n.x, n.y);
      ctx.lineTo(target.x, target.y);
      ctx.strokeStyle = isFocused ? "#D9FF83" : n.color;
      ctx.globalAlpha = isFocused ? 0.85 : bothVisible ? 0.14 : 0.04;
      ctx.lineWidth = isFocused ? 1.8 : 0.9;
      ctx.stroke();
    });
  });

  // Central observatory core
  ctx.globalAlpha = 1;
  ctx.beginPath();
  ctx.arc(cx, cy, 16, 0, Math.PI * 2);
  ctx.fillStyle = light ? "#0C1626" : "#0D1628";
  ctx.fill();
  ctx.strokeStyle = "#00D9FF";
  ctx.lineWidth = 2;
  ctx.stroke();
  ctx.fillStyle = "#EDF4FF";
  ctx.font = "800 10px ui-monospace, Menlo, monospace";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("OK", cx, cy + 0.5);

  // Nodes
  nodes.forEach((n) => {
    const vis = visibleIds.has(n.project.id);
    const hovered = state.hoveredId === n.project.id;
    const rad = hovered ? n.r + 3.5 : n.r;
    ctx.globalAlpha = vis ? 1 : 0.16;
    if (hovered || (n.project.tier === "flagship" && vis)) {
      ctx.beginPath();
      ctx.arc(n.x, n.y, rad + 6, 0, Math.PI * 2);
      ctx.fillStyle = n.color;
      ctx.globalAlpha = hovered ? 0.28 : 0.11;
      ctx.fill();
      ctx.globalAlpha = vis ? 1 : 0.16;
    }
    ctx.beginPath();
    ctx.arc(n.x, n.y, rad, 0, Math.PI * 2);
    ctx.fillStyle = n.color;
    ctx.fill();
    if (n.project.tier === "flagship") {
      ctx.strokeStyle = light ? "#FFFFFF" : "#080E19";
      ctx.lineWidth = 2;
      ctx.stroke();
    }
    if (hovered || (n.project.tier === "flagship" && vis && w > 540)) {
      ctx.font = "650 11px system-ui, sans-serif";
      ctx.fillStyle = light ? "#0C1626" : "#EDF4FF";
      ctx.textAlign = "center";
      ctx.textBaseline = "top";
      ctx.fillText(n.project.name, n.x, n.y + rad + 5);
    }
  });
  ctx.globalAlpha = 1;
}

/* ---------- Rendering Sections ---------- */
function renderFlagships() {
  const grid = qs("#flagship-grid");
  const flagships = state.catalog.projects.filter((p) => p.tier === "flagship");
  grid.replaceChildren(...flagships.map((p) => {
    const d = domainById(p.domain);
    const media = p.imageUrl
      ? el("div", { class: "flagship-media" }, [el("img", { src: p.imageUrl, alt: `${p.name} screenshot`, loading: "lazy" })])
      : el("div", { class: "flagship-media" }, [el("div", { class: "flagship-placeholder", text: d.short.toUpperCase() })]);
    const actions = [
      el("button", { type: "button", class: "link-btn", text: "Deep dive →", onclick: () => openProjectModal(p) }),
      el("a", { href: p.url, target: "_blank", rel: "noopener noreferrer", text: "Code" }),
    ];
    if (p.liveUrl) actions.push(el("a", { href: p.liveUrl, target: "_blank", rel: "noopener noreferrer", text: "Live Demo" }));
    if (p.videoUrl) actions.push(el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", text: "Video" }));

    return el("article", { class: "flagship-card", style: `--accent:${d.color}` }, [
      media,
      el("div", { class: "flagship-body" }, [
        el("div", { class: "tag-row" }, [
          el("span", { class: "domain-dot", style: `background:${d.color}` }),
          p.metricBadge ? el("span", { class: "metric-pill", text: p.metricBadge }) : null,
        ]),
        el("h3", { text: p.name }),
        el("p", { text: p.description }),
        el("div", { class: "card-actions" }, actions),
      ]),
    ]);
  }));
}

function renderRecruiterBrief() {
  const grid = qs("#brief-grid");
  const edu = state.profile.education.map((e) => el("li", { text: `${e.degree} — ${e.institution} (${e.period})` }));
  const highlights = state.profile.achievements.slice(0, 4).map((a) => el("li", { text: `${a.title} (${a.date})` }));
  const pinned = state.profile.pinnedRecommendations.map((id) => {
    const p = state.catalog.projects.find((x) => x.id === id);
    return el("li", {}, [p ? el("button", { type: "button", class: "link-btn", text: p.name, onclick: () => openProjectModal(p) }) : id]);
  });
  grid.replaceChildren(
    el("div", { class: "brief-card" }, [el("h3", { text: "Education & Lab" }), el("ul", {}, edu)]),
    el("div", { class: "brief-card" }, [el("h3", { text: "Key Verified Honors" }), el("ul", {}, highlights)]),
    el("div", { class: "brief-card" }, [el("h3", { text: "Recommended Flagships" }), el("ul", {}, pinned)])
  );
}

function renderControls() {
  const chips = qs("#domain-chips");
  const allBtn = el("button", {
    type: "button",
    class: `chip ${state.domain === "all" ? "is-active" : ""}`,
    style: "--chip-color:#00D9FF",
    text: `All (${state.catalog.totalProjectRepos})`,
    onclick: () => { state.domain = "all"; renderControls(); renderProjects(); },
  });
  const domainBtns = state.profile.domains.map((d) => {
    const count = state.catalog.domainCounts[d.id] || 0;
    return el("button", {
      type: "button",
      class: `chip ${state.domain === d.id ? "is-active" : ""}`,
      style: `--chip-color:${d.color}`,
      onclick: () => { state.domain = d.id; renderControls(); renderProjects(); },
    }, [
      el("span", { class: "domain-dot", style: `background:${d.color}` }),
      `${d.short} (${count})`,
    ]);
  });
  chips.replaceChildren(allBtn, ...domainBtns);

  const langSel = qs("#filter-lang");
  if (langSel.options.length === 1) {
    Object.keys(state.catalog.languageCounts).forEach((lang) => {
      langSel.append(el("option", { value: lang, text: lang }));
    });
  }
}

function renderProjects() {
  const list = getFilteredProjects();
  qs("#results-status").textContent = `Showing ${list.length} of ${state.catalog.totalProjectRepos} public project repositories`;

  const grid = qs("#project-grid");
  grid.replaceChildren(...list.map((p) => {
    const d = domainById(p.domain);
    return el("article", { class: "proj-card", style: `--accent:${d.color}` }, [
      el("div", { class: "proj-meta" }, [
        el("span", { text: d.short }),
        el("span", { text: p.isFork ? "Collab fork" : p.language }),
      ]),
      el("h3", {}, [el("button", { type: "button", class: "link-btn", text: p.name, onclick: () => openProjectModal(p) })]),
      el("p", { text: p.description }),
      el("div", { class: "card-actions" }, [
        el("a", { href: p.url, target: "_blank", rel: "noopener noreferrer", text: "GitHub ↗" }),
        p.liveUrl ? el("a", { href: p.liveUrl, target: "_blank", rel: "noopener noreferrer", text: "Live Demo" }) : null,
      ]),
    ]);
  }));

  if (reducedMotion.matches) drawConstellation(0);
}

function renderAtlas() {
  const grid = qs("#atlas-grid");
  grid.replaceChildren(...state.profile.domains.map((d) => {
    const items = state.catalog.projects.filter((p) => p.domain === d.id);
    return el("article", { class: "atlas-card" }, [
      el("div", { class: "atlas-head" }, [
        el("h3", { text: d.name }),
        el("span", { class: "atlas-count", style: `color:${d.color}`, text: `${items.length} repos` }),
      ]),
      el("p", { text: d.description }),
      el("div", { class: "atlas-repos" }, items.map((p) =>
        el("button", { type: "button", class: "repo-chip", text: p.name, onclick: () => openProjectModal(p) })
      )),
    ]);
  }));
}

function renderObservatory() {
  const act = state.activity;
  qs("#obs-total").textContent = `${act.totalContributions} contributions`;
  qs("#obs-sub").textContent = `across ${act.activeDays} active days · peak: ${act.peakDay.count} on ${act.peakDay.date}`;

  const hm = qs("#heatmap-grid");
  hm.replaceChildren(...act.days.map((day) => {
    const lvl = day.count === 0 ? "" : day.count <= 2 ? "hm-l1" : day.count <= 5 ? "hm-l2" : day.count <= 10 ? "hm-l3" : "hm-l4";
    return el("span", { class: `hm-cell ${lvl}`, title: `${day.date}: ${day.count} contributions` });
  }));

  const monthly = act.monthly.slice(-12);
  const maxM = Math.max(...monthly.map((m) => m.count), 1);
  qs("#monthly-bars").replaceChildren(...monthly.map((m, i) => {
    const pct = m.count > 0 ? Math.max(8, (m.count / maxM) * 100) : 3;
    const col = i % 3 === 0 ? "var(--cyan)" : i % 3 === 1 ? "var(--violet)" : "var(--lime)";
    return el("div", { class: "m-bar-wrap", title: `${m.month}: ${m.count} contributions` }, [
      el("span", { class: "m-bar-val", text: m.count > 0 ? String(m.count) : "" }),
      el("div", { class: "m-bar", style: `height:${pct}%;background:${col}` }),
      el("span", { class: "m-bar-label", text: m.month.slice(5) }),
    ]);
  }));
}

function renderTimeline() {
  const list = qs("#timeline-list");
  list.replaceChildren(...state.profile.achievements.map((a) =>
    el("li", { class: "timeline-item", style: `--accent:${a.accent}` }, [
      el("span", { class: "tl-date", text: `${a.date} · ${a.category}` }),
      el("h3", { text: a.title }),
      el("p", { text: a.organization }),
    ])
  ));
}

function renderBeyond() {
  qs("#beyond-grid").replaceChildren(...state.profile.beyondCode.map((b) =>
    el("article", { class: "beyond-card" }, [
      el("h3", { text: b.title }),
      el("p", { text: b.note }),
    ])
  ));
}

/* ---------- Project Modal ---------- */
function openProjectModal(p) {
  const d = domainById(p.domain);
  const body = qs("#modal-body");
  const links = [el("a", { href: p.url, target: "_blank", rel: "noopener noreferrer", class: "btn btn-primary btn-sm", text: "Open Repository ↗" })];
  if (p.liveUrl) links.push(el("a", { href: p.liveUrl, target: "_blank", rel: "noopener noreferrer", class: "btn btn-secondary btn-sm", text: "Live Demo" }));
  if (p.videoUrl) links.push(el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", class: "btn btn-secondary btn-sm", text: "Demo Video" }));
  if (p.reportUrl) links.push(el("a", { href: p.reportUrl, target: "_blank", rel: "noopener noreferrer", class: "btn btn-ghost btn-sm", text: "Report / Docs" }));

  const relChips = (p.related || [])
    .map((id) => state.catalog.projects.find((x) => x.id === id))
    .filter(Boolean)
    .map((rp) => el("button", { type: "button", class: "repo-chip", text: rp.name, onclick: () => openProjectModal(rp) }));

  body.replaceChildren(
    el("p", { class: "section-eyebrow", style: `color:${d.color}`, text: `${d.name} · ${p.type}${p.isFork ? " · Collab Fork" : ""}` }),
    el("h2", { id: "modal-title", text: p.name }),
    p.metricBadge ? el("p", { style: "margin-top:0.5rem" }, [el("span", { class: "metric-pill", text: p.metricBadge })]) : null,
    p.imageUrl ? el("img", { src: p.imageUrl, alt: `${p.name} screenshot`, class: "modal-media" }) : null,
    el("p", { style: "margin-top:0.85rem;color:var(--muted)", text: p.description }),
    p.highlights?.length ? el("ul", { style: "margin:0.85rem 0 0;padding-left:1.2rem" }, p.highlights.map((h) => el("li", { text: h }))) : null,
    el("div", { class: "tag-row", style: "margin-top:1rem" }, (p.tech || []).map((t) => el("span", { class: "metric-pill", text: t }))),
    p.limitation ? el("div", { class: "modal-limits" }, [el("strong", { text: "Scientific Scope & Limitations: " }), p.limitation]) : null,
    relChips.length ? el("div", { style: "margin-top:1rem" }, [el("small", { style: "color:var(--muted);display:block;margin-bottom:0.4rem", text: "Related work:" }), el("div", { class: "atlas-repos" }, relChips)]) : null,
    el("div", { class: "modal-links" }, links)
  );
  qs("#project-modal").hidden = false;
}

/* ---------- Command Palette ---------- */
function openPalette() {
  qs("#palette-modal").hidden = false;
  const input = qs("#palette-input");
  input.value = "";
  renderPalette("");
  input.focus();
}

function renderPalette(q) {
  const query = q.toLowerCase().trim();
  const baseActions = [
    { label: "Go to Constellation", kind: "Section", run: () => { location.hash = "#constellation"; } },
    { label: "Go to Research Atlas", kind: "Section", run: () => { location.hash = "#atlas"; } },
    { label: "Toggle Theme (Light / Dark)", kind: "Action", run: toggleTheme },
    { label: "Switch Explorer / Recruiter Mode", kind: "Action", run: () => setMode(state.mode === "explorer" ? "recruiter" : "explorer") },
    { label: "Open Terminal Interface", kind: "Action", run: openTerminal },
  ];
  const projActions = state.catalog.projects.map((p) => ({
    label: p.name,
    kind: domainById(p.domain).short,
    run: () => openProjectModal(p),
  }));
  state.paletteItems = [...baseActions, ...projActions].filter((item) =>
    !query || item.label.toLowerCase().includes(query) || item.kind.toLowerCase().includes(query)
  ).slice(0, 12);
  state.paletteIndex = 0;
  const list = qs("#palette-results");
  list.replaceChildren(...state.paletteItems.map((item, i) =>
    el("li", {}, [
      el("button", {
        type: "button",
        class: `palette-item ${i === 0 ? "is-selected" : ""}`,
        onclick: () => { closeAllModals(); item.run(); },
      }, [el("span", { text: item.label }), el("small", { text: item.kind })]),
    ])
  ));
}

/* ---------- Terminal ---------- */
function openTerminal() {
  qs("#terminal-modal").hidden = false;
  const out = qs("#terminal-output");
  if (!out.textContent) {
    out.textContent = "OM — Research Universe Terminal v3.0\nType 'help' to see available commands.\n";
  }
  qs("#terminal-input").focus();
}

function runTerminalCommand(raw) {
  const out = qs("#terminal-output");
  const cmd = raw.trim();
  const low = cmd.toLowerCase();
  out.textContent += `\n$ ${cmd}\n`;
  if (low === "help") {
    out.textContent += "Commands: help, about, projects, research, achievements, stats, contact, theme, mode, open <name>, clear\n";
  } else if (low === "about") {
    out.textContent += `${state.profile.name} — ${state.profile.location}\n${state.profile.intro}\n`;
  } else if (low === "projects") {
    out.textContent += state.catalog.projects.filter((p) => p.tier === "flagship").map((p) => `• ${p.name} — ${p.metricBadge || p.language}`).join("\n") + `\n(${state.catalog.totalProjectRepos} total public project repos)\n`;
  } else if (low === "research") {
    out.textContent += state.profile.domains.map((d) => `• ${d.name} (${state.catalog.domainCounts[d.id] || 0})`).join("\n") + "\n";
  } else if (low === "achievements") {
    out.textContent += state.profile.achievements.map((a) => `• [${a.date}] ${a.title} — ${a.organization}`).join("\n") + "\n";
  } else if (low === "stats") {
    out.textContent += `Contributions: ${state.activity.totalContributions}\nActive days: ${state.activity.activeDays}\nPublic project repos: ${state.catalog.totalProjectRepos}\nPublic stars: ${state.activity.totalStars}\n`;
  } else if (low === "contact") {
    out.textContent += `GitHub: ${state.profile.links.github}\nPortfolio: ${state.profile.links.portfolio}\nSecondary: ${state.profile.links.secondaryGithub}\n`;
  } else if (low === "theme") {
    toggleTheme();
    out.textContent += `Theme switched to ${document.documentElement.getAttribute("data-theme")}.\n`;
  } else if (low === "mode") {
    const next = state.mode === "explorer" ? "recruiter" : "explorer";
    setMode(next);
    out.textContent += `Mode switched to ${next}.\n`;
  } else if (low.startsWith("open ")) {
    const target = low.slice(5).trim();
    const match = state.catalog.projects.find((p) => p.name.toLowerCase().includes(target) || p.id.toLowerCase().includes(target));
    if (match) { closeAllModals(); openProjectModal(match); }
    else out.textContent += `No project found matching '${target}'.\n`;
  } else if (low === "clear") {
    out.textContent = "";
  } else {
    out.textContent += `Unknown command: '${cmd}'. Type 'help'.\n`;
  }
  out.scrollTop = out.scrollHeight;
}

/* ---------- Theme, Mode, Modals ---------- */
function toggleTheme() {
  const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  try { localStorage.setItem("om_theme", next); } catch (e) {}
  qs("#theme-icon").textContent = next === "dark" ? "☀" : "☾";
  drawConstellation(0);
}

function setMode(mode) {
  state.mode = mode;
  document.documentElement.setAttribute("data-mode", mode);
  qs("#mode-explorer").classList.toggle("is-active", mode === "explorer");
  qs("#mode-explorer").setAttribute("aria-pressed", String(mode === "explorer"));
  qs("#mode-recruiter").classList.toggle("is-active", mode === "recruiter");
  qs("#mode-recruiter").setAttribute("aria-pressed", String(mode === "recruiter"));
  if (mode === "recruiter") setView("grid");
  else setView("graph");
}

function setView(view) {
  state.view = view;
  const isGraph = view === "graph";
  qs("#constellation-stage").hidden = !isGraph;
  qs("#project-grid").hidden = isGraph;
  qs("#view-graph").classList.toggle("is-active", isGraph);
  qs("#view-graph").setAttribute("aria-pressed", String(isGraph));
  qs("#view-grid").classList.toggle("is-active", !isGraph);
  qs("#view-grid").setAttribute("aria-pressed", String(!isGraph));
}

function closeAllModals() {
  ["project-modal", "palette-modal", "terminal-modal"].forEach((id) => {
    const m = qs(`#${id}`);
    if (m) m.hidden = true;
  });
}

/* ---------- Boot ---------- */
async function init() {
  const [profile, catalog, activity] = await Promise.all([
    fetch("./data/profile.json").then((r) => r.json()),
    fetch("./data/projects.json").then((r) => r.json()),
    fetch("./data/activity.json").then((r) => r.json()),
  ]);
  state.profile = profile;
  state.catalog = catalog;
  state.activity = activity;

  qs("#hero-intro").textContent = profile.intro;
  qs("#m-repos").textContent = catalog.totalProjectRepos;
  qs("#m-domains").textContent = profile.domains.length;
  qs("#m-contribs").textContent = activity.totalContributions;
  qs("#m-stars").textContent = activity.totalStars;
  qs("#theme-icon").textContent = document.documentElement.getAttribute("data-theme") === "dark" ? "☀" : "☾";

  renderFlagships();
  renderRecruiterBrief();
  renderControls();
  renderProjects();
  renderAtlas();
  renderObservatory();
  renderTimeline();
  renderBeyond();
  initSignalBackground();
  initConstellation();

  qs("#btn-theme").addEventListener("click", toggleTheme);
  qs("#btn-palette").addEventListener("click", openPalette);
  qs("#btn-hero-palette").addEventListener("click", openPalette);
  qs("#btn-terminal").addEventListener("click", openTerminal);
  qs("#mode-explorer").addEventListener("click", () => setMode("explorer"));
  qs("#mode-recruiter").addEventListener("click", () => setMode("recruiter"));
  qs("#btn-back-explorer").addEventListener("click", () => { setMode("explorer"); setView("graph"); });
  qs("#view-graph").addEventListener("click", () => setView("graph"));
  qs("#view-grid").addEventListener("click", () => setView("grid"));

  qs("#project-search").addEventListener("input", (e) => { state.query = e.target.value; renderProjects(); });
  qs("#filter-lang").addEventListener("change", (e) => { state.language = e.target.value; renderProjects(); });
  qs("#filter-type").addEventListener("change", (e) => { state.type = e.target.value; renderProjects(); });
  qs("#filter-reset").addEventListener("click", () => {
    state.domain = "all"; state.language = "all"; state.type = "all"; state.query = "";
    qs("#project-search").value = ""; qs("#filter-lang").value = "all"; qs("#filter-type").value = "all";
    renderControls(); renderProjects();
  });

  qs("#palette-input").addEventListener("input", (e) => renderPalette(e.target.value));
  qs("#terminal-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const inp = qs("#terminal-input");
    if (inp.value.trim()) runTerminalCommand(inp.value);
    inp.value = "";
  });

  document.addEventListener("click", (e) => {
    if (e.target.dataset && e.target.dataset.close) qs(`#${e.target.dataset.close}`).hidden = true;
  });

  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openPalette();
    } else if (e.key === "Escape") {
      closeAllModals();
    } else if (!qs("#palette-modal").hidden) {
      const items = qs("#palette-results").querySelectorAll(".palette-item");
      if (e.key === "ArrowDown") {
        e.preventDefault();
        state.paletteIndex = (state.paletteIndex + 1) % Math.max(items.length, 1);
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        state.paletteIndex = (state.paletteIndex - 1 + items.length) % Math.max(items.length, 1);
      } else if (e.key === "Enter" && state.paletteItems[state.paletteIndex]) {
        e.preventDefault();
        closeAllModals();
        state.paletteItems[state.paletteIndex].run();
      }
      items.forEach((btn, i) => btn.classList.toggle("is-selected", i === state.paletteIndex));
    }
  });
}

init().catch((err) => {
  console.error("Failed to initialize Research Universe:", err);
  qs("#results-status").textContent = "Unable to load catalog JSON. Ensure files are served over HTTP.";
});
