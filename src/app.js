/* V5 — Project Showcase: Compact Exhibition & Interactive Video Preview Engine */

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
let activeSlot = null;

const state = {
  catalog: null,
  profile: null,
  category: "all",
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
  for (const c of children) {
    if (c !== null && c !== undefined) n.append(c);
  }
  return n;
};

function fmtTime(sec) {
  if (!Number.isFinite(sec) || sec < 0) return "0:00";
  const s = Math.floor(sec);
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
}

function pauseActive(except) {
  if (activeSlot && activeSlot !== except) {
    const v = activeSlot.querySelector("video");
    if (v) v.pause();
    activeSlot.classList.remove("is-playing", "is-manual", "show-controls");
    const playBtn = activeSlot.querySelector("[data-act='play']");
    if (playBtn) playBtn.textContent = "Play";
    activeSlot = null;
  }
}

function buildMediaSlot(p) {
  const poster = p.posterUrl || p.imageUrl;
  const isContain = poster && (poster.includes("diagnostics.png") || poster.includes("triplet.png"));
  const img = el("img", {
    class: `poster-img ${isContain ? "is-contain" : ""}`,
    src: poster,
    alt: `${p.name} application interface`,
    loading: "lazy",
  });

  if (!p.previewVideoUrl) {
    return el("a", {
      href: p.caseStudyUrl || p.url,
      class: "media-slot",
      "aria-label": `Open ${p.name} case study`,
    }, [img]);
  }

  const video = el("video", {
    muted: "",
    loop: "",
    playsinline: "",
    preload: "none",
    poster,
    "aria-label": `${p.name} interactive demo preview`,
  });
  let sourceAttached = false;
  function ensureSource() {
    if (!sourceAttached) {
      video.src = p.previewVideoUrl;
      sourceAttached = true;
    }
  }

  const playBtn = el("button", { type: "button", class: "v-btn", "data-act": "play", "aria-label": `Play or pause ${p.name} preview`, text: "Pause" });
  const muteBtn = el("button", { type: "button", class: "v-btn", "data-act": "mute", "aria-label": "Toggle mute", text: "Unmute" });
  const timeLbl = el("span", { class: "v-time", text: "0:00 / 0:00" });
  const seek = el("input", { type: "range", class: "v-seek", min: "0", max: "100", value: "0", "aria-label": `Seek ${p.name} preview` });
  const fsBtn = el("button", { type: "button", class: "v-btn", "data-act": "fs", "aria-label": "Fullscreen preview", text: "⛶" });
  const fullLink = p.videoUrl ? el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", class: "v-full", text: "Full Demo ↗" }) : null;

  const controls = el("div", { class: "v-controls" }, [playBtn, muteBtn, seek, timeLbl, fsBtn, fullLink]);
  const hint = el("span", { class: "preview-hint", text: "▶ Hover / tap preview" });
  const slot = el("div", { class: "media-slot" }, [img, video, hint, controls]);

  let manualMode = false;

  function startPreview(manual = false) {
    pauseActive(slot);
    ensureSource();
    activeSlot = slot;
    video.muted = manual ? video.muted : true;
    muteBtn.textContent = video.muted ? "Unmute" : "Mute";
    manualMode = manual;
    slot.classList.add(manual ? "is-manual" : "is-playing", "show-controls");
    video.play().then(() => {
      playBtn.textContent = "Pause";
    }).catch(() => {
      // Fallback cleanly to static poster if video cannot stream
      slot.classList.remove("is-playing", "is-manual", "show-controls");
    });
  }

  function stopPreview() {
    if (document.fullscreenElement === slot || document.fullscreenElement === video || manualMode) return;
    video.pause();
    slot.classList.remove("is-playing", "show-controls");
    if (activeSlot === slot) activeSlot = null;
  }

  slot.addEventListener("pointerenter", (e) => {
    if (e.pointerType === "mouse" && !reducedMotion.matches) startPreview(false);
  });
  slot.addEventListener("pointerleave", (e) => {
    if (e.pointerType === "mouse") stopPreview();
  });

  // Tap-to-play on touch / click on poster
  slot.addEventListener("click", (e) => {
    if (e.target.closest(".v-controls")) return;
    if (video.paused) startPreview(true);
    else {
      video.pause();
      manualMode = false;
      playBtn.textContent = "Play";
      slot.classList.remove("is-playing", "is-manual");
    }
  });

  playBtn.addEventListener("click", () => {
    if (video.paused) startPreview(true);
    else {
      video.pause();
      playBtn.textContent = "Play";
      manualMode = true;
    }
  });

  muteBtn.addEventListener("click", () => {
    video.muted = !video.muted;
    muteBtn.textContent = video.muted ? "Unmute" : "Mute";
  });

  fsBtn.addEventListener("click", () => {
    if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    else (slot.requestFullscreen ? slot.requestFullscreen() : video.requestFullscreen?.());
  });

  video.addEventListener("timeupdate", () => {
    if (!Number.isFinite(video.duration) || video.duration <= 0) return;
    seek.value = String(Math.round((video.currentTime / video.duration) * 100));
    timeLbl.textContent = `${fmtTime(video.currentTime)} / ${fmtTime(video.duration)}`;
  });

  seek.addEventListener("input", () => {
    ensureSource();
    if (Number.isFinite(video.duration) && video.duration > 0) {
      video.currentTime = (Number(seek.value) / 100) * video.duration;
    }
  });

  return slot;
}

function getOrderedFlagships() {
  const byId = Object.fromEntries(state.catalog.projects.map((p) => [p.id, p]));
  const order = state.catalog.flagshipOrder || state.catalog.projects.filter((p) => p.tier === "flagship").map((p) => p.id);
  return order.map((id) => byId[id]).filter(Boolean);
}

function renderFilters() {
  const flagships = getOrderedFlagships();
  const domainIds = [...new Set(flagships.map((p) => p.domain))];
  const pills = [
    el("button", {
      type: "button",
      class: `pill ${state.category === "all" ? "is-active" : ""}`,
      text: `All (${flagships.length})`,
      onclick: () => { state.category = "all"; renderFilters(); renderShowcase(); },
    }),
    ...domainIds.map((id) => {
      const d = state.profile.domains.find((x) => x.id === id) || { short: id };
      return el("button", {
        type: "button",
        class: `pill ${state.category === id ? "is-active" : ""}`,
        text: d.short,
        onclick: () => { state.category = id; renderFilters(); renderShowcase(); },
      });
    }),
  ];
  qs("#category-filters").replaceChildren(...pills);
}

function renderShowcase() {
  pauseActive(null);
  const flagships = getOrderedFlagships().filter((p) => state.category === "all" || p.domain === state.category);
  const host = qs("#showcase-list");
  host.replaceChildren(
    ...flagships.map((p, idx) => {
      const accent = p.accent || "#2563EB";
      const media = buildMediaSlot(p);

      const brandRow = el("div", { class: "info-brand" }, [
        p.logoUrl ? el("img", { src: p.logoUrl, alt: `${p.name} logo`, class: `app-logo ${p.logoDarkBg ? "needs-dark" : ""}` }) : null,
        el("h2", { text: p.name }),
      ]);

      const actions = [];
      if (p.liveUrl) actions.push(el("a", { href: p.liveUrl, target: "_blank", rel: "noopener noreferrer", class: "act-btn is-primary", text: "Live Application" }));
      if (p.videoUrl) actions.push(el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", class: "act-btn", text: "Full Demo" }));
      actions.push(el("a", { href: p.url, target: "_blank", rel: "noopener noreferrer", class: "act-btn", text: "GitHub" }));
      if (p.caseStudyUrl) actions.push(el("a", { href: p.caseStudyUrl, class: "act-btn", text: "Case Study" }));

      const info = el("div", { class: "info-slot", style: `--accent:${accent}` }, [
        brandRow,
        el("div", { class: "info-spec", text: p.specialization || p.type }),
        el("p", { class: "info-desc", text: p.description }),
        p.metricBadge ? el("div", { class: "metric-line", text: p.metricBadge }) : null,
        p.factualNote ? el("p", { class: "info-fact", text: p.factualNote }) : null,
        el("div", { class: "tech-row" }, (p.tech || []).slice(0, 6).map((t) => el("span", { class: "tech-tag", text: t }))),
        el("div", { class: "action-row" }, actions),
      ]);

      return el("article", { class: `project-row ${idx % 2 === 1 ? "is-flipped" : ""}`, style: `--accent:${accent}` }, [media, info]);
    })
  );
}

function initTheme() {
  const btn = qs("#btn-theme");
  const syncLabel = () => { btn.textContent = document.documentElement.getAttribute("data-theme") === "dark" ? "Light" : "Dark"; };
  syncLabel();
  btn.addEventListener("click", () => {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    try { localStorage.setItem("showcase_theme", next); } catch (e) {}
    syncLabel();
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
  renderFilters();
  renderShowcase();
}

init().catch((err) => {
  console.error("Showcase init failed:", err);
});
