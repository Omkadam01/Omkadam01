/* V5 — Project Showcase: Compact Exhibition & Interactive Video Preview Engine */

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
let activeSlot = null;
// Sound is preferred by default; respect an explicit mute choice across teasers.
let preferSound = true;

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

/* Inline crisp SVG icons for video player controls (zero text buttons) */
const ICONS = {
  play: '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><polygon points="6,4 20,12 6,20"/></svg>',
  pause: '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg>',
  replay: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="1 4 1 10 7 10"/><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"/></svg>',
  muted: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="23" y1="9" x2="17" y2="15"/><line x1="17" y1="9" x2="23" y2="15"/></svg>',
  unmuted: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>',
  expand: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg>',
  collapse: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="4 14 10 14 10 20"/><polyline points="20 10 14 10 14 4"/><line x1="14" y1="10" x2="21" y2="3"/><line x1="3" y1="21" x2="10" y2="14"/></svg>',
};

function setIcon(btn, name, label) {
  btn.innerHTML = ICONS[name];
  btn.setAttribute("aria-label", label);
  btn.setAttribute("title", label);
}

function pauseActive(except) {
  if (activeSlot && activeSlot !== except) {
    const v = activeSlot.querySelector("video");
    if (v) v.pause();
    activeSlot.classList.remove("is-playing", "is-manual", "show-controls");
    const playBtn = activeSlot.querySelector("[data-act='play']");
    if (playBtn) setIcon(playBtn, "play", "Play preview");
    activeSlot = null;
  }
}

function buildMediaSlot(p) {
  const poster = p.posterUrl || p.imageUrl;
  const img = el("img", {
    class: "poster-img",
    src: poster,
    alt: `${p.name} flagship preview`,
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
    playsinline: "",
    preload: "none",
    poster,
    "aria-label": `${p.name} narrated cinematic teaser`,
  });
  if (p.captionsUrl) {
    video.append(el("track", {
      kind: "captions",
      src: p.captionsUrl,
      srclang: "en",
      label: "English",
    }));
  }
  let sourceAttached = false;
  function ensureSource() {
    if (!sourceAttached) {
      video.src = p.previewVideoUrl;
      sourceAttached = true;
    }
  }

  const playBtn = el("button", { type: "button", class: "v-btn", "data-act": "play" });
  const muteBtn = el("button", { type: "button", class: "v-btn", "data-act": "mute" });
  const timeLbl = el("span", { class: "v-time", text: "0:00 / 0:00" });
  const seek = el("input", { type: "range", class: "v-seek", min: "0", max: "100", value: "0", "aria-label": `Seek ${p.name} teaser`, title: "Seek preview" });
  const fsBtn = el("button", { type: "button", class: "v-btn", "data-act": "fs" });
  const fullLink = p.videoUrl ? el("a", { href: p.videoUrl, target: "_blank", rel: "noopener noreferrer", class: "v-full", text: "Full Demo ↗", title: "Watch full demonstration" }) : null;

  setIcon(playBtn, "play", "Play preview");
  video.muted = !preferSound;
  setIcon(muteBtn, video.muted ? "muted" : "unmuted", video.muted ? "Unmute preview" : "Mute preview");
  setIcon(fsBtn, "expand", "Enter fullscreen");

  const controls = el("div", { class: "v-controls" }, [playBtn, muteBtn, seek, timeLbl, fsBtn, fullLink]);
  const hint = el("span", { class: "preview-hint", text: "▶ Hover / tap teaser" });
  const slot = el("div", { class: "media-slot", tabindex: "0", role: "region", "aria-label": `${p.name} teaser player` }, [img, video, hint, controls]);

  let manualMode = false;
  let endedState = false;
  let playAttempt = 0;

  function syncMuteIcon() {
    setIcon(muteBtn, video.muted ? "muted" : "unmuted", video.muted ? "Unmute preview" : "Mute preview");
  }

  async function startPreview(manual = false) {
    const attempt = ++playAttempt;
    pauseActive(slot);
    ensureSource();
    if (endedState || video.ended) {
      video.currentTime = 0;
      endedState = false;
      hint.textContent = "▶ Hover / tap teaser";
    }
    activeSlot = slot;
    video.muted = !preferSound;
    syncMuteIcon();
    manualMode = manual;
    slot.classList.add(manual ? "is-manual" : "is-playing", "show-controls");
    const isCurrent = () => activeSlot === slot && playAttempt === attempt;
    try {
      try {
        await video.play();
      } catch (err) {
        if (!isCurrent()) return;
        // Audible autoplay may require a prior click/tap. Keep previews usable.
        if (err.name !== "NotAllowedError" || video.muted) throw err;
        video.muted = true;
        syncMuteIcon();
        await video.play();
      }
      if (isCurrent()) setIcon(playBtn, "pause", "Pause preview");
    } catch (err) {
      if (!isCurrent()) return;
      slot.classList.remove("is-playing", "is-manual", "show-controls");
      manualMode = false;
      activeSlot = null;
      setIcon(playBtn, "play", "Play preview");
    }
  }

  function stopPreview() {
    if (document.fullscreenElement === slot || document.fullscreenElement === video || manualMode) return;
    video.pause();
    slot.classList.remove("is-playing", "show-controls");
    setIcon(playBtn, endedState ? "replay" : "play", endedState ? "Replay preview" : "Play preview");
    if (activeSlot === slot) activeSlot = null;
  }

  slot.addEventListener("pointerenter", (e) => {
    if (e.pointerType === "mouse" && !reducedMotion.matches && !endedState) startPreview(false);
  });
  slot.addEventListener("pointerleave", (e) => {
    if (e.pointerType === "mouse") stopPreview();
  });

  slot.addEventListener("click", (e) => {
    if (e.target.closest(".v-controls")) return;
    if (video.paused || endedState) startPreview(true);
    else if (video.muted && preferSound) {
      // An explicit click can enable sound after a browser-blocked hover attempt.
      video.muted = false;
      syncMuteIcon();
      video.play().catch(() => {
        video.muted = true;
        syncMuteIcon();
      });
    } else {
      video.pause();
      manualMode = false;
      setIcon(playBtn, "play", "Play preview");
      slot.classList.remove("is-playing", "is-manual");
    }
  });

  slot.addEventListener("keydown", (e) => {
    if (e.target.closest("input, button, a")) return;
    if (e.key === " " || e.key === "Enter") {
      e.preventDefault();
      if (video.paused || endedState) startPreview(true);
      else {
        video.pause();
        manualMode = true;
        setIcon(playBtn, "play", "Play preview");
      }
    } else if (e.key === "ArrowRight" && Number.isFinite(video.duration)) {
      e.preventDefault();
      video.currentTime = Math.min(video.duration, video.currentTime + 5);
    } else if (e.key === "ArrowLeft" && Number.isFinite(video.duration)) {
      e.preventDefault();
      video.currentTime = Math.max(0, video.currentTime - 5);
    }
  });

  playBtn.addEventListener("click", () => {
    if (video.paused || endedState) startPreview(true);
    else {
      video.pause();
      setIcon(playBtn, "play", "Play preview");
      manualMode = true;
    }
  });

  video.addEventListener("ended", () => {
    endedState = true;
    manualMode = false;
    slot.classList.remove("is-playing", "is-manual", "show-controls");
    hint.textContent = "↻ Replay teaser";
    setIcon(playBtn, "replay", "Replay preview");
    if (activeSlot === slot) activeSlot = null;
  });

  muteBtn.addEventListener("click", () => {
    preferSound = video.muted;
    video.muted = !preferSound;
    syncMuteIcon();
  });

  video.addEventListener("volumechange", syncMuteIcon);

  fsBtn.addEventListener("click", () => {
    if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    else (slot.requestFullscreen ? slot.requestFullscreen() : video.requestFullscreen?.());
  });

  document.addEventListener("fullscreenchange", () => {
    const isFs = document.fullscreenElement === slot || document.fullscreenElement === video;
    setIcon(fsBtn, isFs ? "collapse" : "expand", isFs ? "Exit fullscreen" : "Enter fullscreen");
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
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) pauseActive(null);
  });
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
