"""Generate V5.1 richly storied, product-grade case-study HTML pages."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "projects"
OUT.mkdir(parents=True, exist_ok=True)


def flow_html(steps: list[str]) -> str:
    parts = []
    for i, s in enumerate(steps):
        parts.append(f'<div style="padding:0.75rem 0.9rem;border:1px solid var(--line-strong);border-radius:8px;background:var(--surface);font-size:0.84rem;font-weight:500"><span style="font-family:var(--font-mono);font-size:0.68rem;color:var(--accent);display:block;margin-bottom:2px">0{i+1}</span>{s}</div>')
    return f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:0.65rem;margin-top:0.85rem">{"".join(parts)}</div>'


def page(slug, title, accent, spec, version, lead, overview, problem, solution, capabilities, workflow, results_html, tech, repo_url, live_url, demo_url, logo_file, logo_dark_bg, gallery, extra_section="", extra_js="", extra_links=None):
    logo_cls = "cs-logo needs-dark" if logo_dark_bg else "cs-logo"
    logo_img = f'<img src="../assets/projects/{slug}/{logo_file}" alt="{title} logo" class="{logo_cls}" />' if logo_file else ""
    wm_img = f'<img src="../assets/projects/{slug}/{logo_file}" alt="" class="cs-watermark" aria-hidden="true" />' if logo_file else ""

    btns = []
    if live_url:
        btns.append(f'<a href="{live_url}" class="act-btn is-primary" target="_blank" rel="noopener noreferrer">Live Application</a>')
    if demo_url:
        btns.append(f'<a href="{demo_url}" class="act-btn" target="_blank" rel="noopener noreferrer">Full Demo</a>')
    btns.append(f'<a href="{repo_url}" class="act-btn" target="_blank" rel="noopener noreferrer">GitHub</a>')
    for lbl, href in (extra_links or []):
        btns.append(f'<a href="{href}" class="act-btn" target="_blank" rel="noopener noreferrer">{lbl}</a>')

    tech_html = "".join(f'<span class="tech-tag">{t}</span>' for t in tech)
    cap_html = "".join(f"<li><strong>{k}:</strong> {v}</li>" for k, v in capabilities)
    gal_html = "".join(
        f'<figure><img src="../assets/projects/{slug}/{fn}" alt="{cap}" loading="lazy"/><figcaption>{cap}</figcaption></figure>'
        for fn, cap in gallery
    )

    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="description" content="{title} — {spec}." />
  <title>{title} — Case Study | Flagship Projects</title>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23111318'/%3E%3Crect x='7' y='7' width='18' height='18' rx='3' fill='{accent.replace('#','%23')}'/%3E%3C/svg%3E" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../src/styles.css" />
  <script>(function(){{try{{var t=localStorage.getItem('showcase_theme');if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
</head>
<body style="--accent:{accent}">
  <header class="site-header">
    <div class="wrap nav-inner">
      <a class="nav-brand" href="../index.html"><span class="brand-mark" aria-hidden="true">PS</span><span>Project Showcase</span></a>
      <nav class="nav-links" aria-label="Primary navigation">
        <a href="../index.html#work">Flagship Projects</a>
        <a href="../archive.html">All Projects</a>
        <a href="{repo_url}" class="hide-sm" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
      </nav>
      <div class="nav-actions">
        <button type="button" id="btn-theme" class="icon-btn" aria-label="Toggle light and dark theme">Dark</button>
      </div>
    </div>
  </header>

  <section class="cs-hero">
    {wm_img}
    <div class="wrap" style="position:relative;z-index:2">
      <a href="../index.html#work" class="cs-back">← Flagship Projects</a>
      <div class="cs-title-row">
        {logo_img}
        <div>
          <h1>{title}</h1>
          <div class="cs-spec">{spec} · {version}</div>
        </div>
      </div>
      <p class="cs-lead">{lead}</p>
      <div class="action-row" style="margin-top:1.15rem">{''.join(btns)}</div>
      <div class="tech-row" style="margin-top:1rem">{tech_html}</div>
    </div>
  </section>

  <main class="wrap">
    <section class="cs-section cs-two">
      <div><h2>Product Overview</h2><p>{overview}</p></div>
      <div><h2>The Problem</h2><p>{problem}</p></div>
    </section>

    <section class="cs-section cs-two">
      <div><h2>The Solution</h2><p>{solution}</p></div>
      <div><h2>Core Capabilities</h2><ul>{cap_html}</ul></div>
    </section>

    <section class="cs-section">
      <h2>How It Works</h2>
      {flow_html(workflow)}
    </section>

    {extra_section}

    <section class="cs-section cs-two">
      <div><h2>Engineering &amp; Research Results</h2>{results_html}</div>
      <div><h2>Technology Stack &amp; Links</h2><div class="tech-row" style="margin-bottom:1rem">{tech_html}</div><div class="action-row">{''.join(btns)}</div></div>
    </section>

    <section class="cs-section" style="border-bottom:0">
      <h2>Application Visuals &amp; Evidence</h2>
      <div class="cs-gallery">{gal_html}</div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <a href="../index.html#work">← Back to Flagship Projects</a>
      <div class="footer-links">
        <a href="../archive.html">All Projects</a>
        <a href="{repo_url}" target="_blank" rel="noopener noreferrer">Upstream Docs &amp; Source</a>
      </div>
    </div>
  </footer>

  <script>
    const btn=document.getElementById('btn-theme');
    const sync=()=>{{btn.textContent=document.documentElement.getAttribute('data-theme')==='dark'?'Light':'Dark';}};
    sync();
    btn.addEventListener('click',()=>{{
      const n=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';
      document.documentElement.setAttribute('data-theme',n);
      try{{localStorage.setItem('showcase_theme',n);}}catch(e){{}}
      sync();
    }});
    {extra_js}
  </script>
</body>
</html>
"""


PAGES = [
    ("maintenx-ai", page(
        "maintenx-ai", "MaintenX AI", "#E0A85C", "Industrial Predictive Maintenance & MLOps", "v2.1.0",
        "An end-to-end industrial AI platform predicting equipment remaining useful life, failure risks, and model drift using explainable ML on simulated NASA C-MAPSS FD001 turbofan data.",
        "MaintenX AI turns multi-sensor degradation streams into transparent maintenance decisions, combining vectorized feature engineering with served XGBoost inference, conformal prediction intervals, and a 12-workflow React + TypeScript interface.",
        "Most predictive maintenance demos leak future information across cycles, omit uncertainty bounds, and ignore model drift once deployed.",
        "MaintenX AI enforces strict chronology checks, engine-grouped 3-way splits (70/15/15, zero overlap), split-conformal intervals, SHAP explanations, and automated MLflow/DVC lifecycle tracking.",
        [
            ("RUL Forecasting", "Served XGBoost v2.0.0 alongside offline GRU/CNN1D Kaggle T4 benchmarks."),
            ("Uncertainty & Risk", "90% split-conformal intervals (±31.53 cyc) and separate XGBClassifier risk model (≤30 cyc)."),
            ("Drift Monitoring", "Bonferroni-calibrated KS/PSI drift checks with zero natural critical false alerts."),
            ("Fast Inference", "Shift-centered vectorized NumPy pipeline delivering 18.52× local speedup."),
        ],
        ["NASA C-MAPSS FD001 (SHA-256)", "Chronology & Schema Check", "153 Causal NumPy Features", "XGBoost + Risk Classifier", "Conformal + SHAP + Drift", "FastAPI + React UI"],
        "<ul><li><strong>XGBoost v2.0.0 (served, simulated FD001):</strong> 15.83 historical test RMSE (cap 125) / 17.07 uncapped · 15.09 Sel-Val.</li><li><strong>GRU (offline GPU benchmark):</strong> 14.08 test RMSE (cap 125) / 15.23 uncapped.</li><li><strong>Risk classifier (≤30 cyc):</strong> 0.988 test ROC-AUC, 0.870 F1.</li><li><strong>Local latency:</strong> 31.70 ms median / 44.55 ms P95 HTTP inference.</li></ul>",
        ["Python", "XGBoost", "FastAPI", "React", "TypeScript", "MLflow", "DVC", "SHAP", "Docker"],
        "https://github.com/Omkadam01/MaintenX-AI", "https://maintenx-ai.onrender.com/",
        "https://drive.google.com/file/d/1tL-c51d3oU3cQYjIGvxCTMBoGKHMHoK4/view",
        "logo.svg", True,
        [("preview-frame.png", "MaintenX AI live dashboard frame"), ("diagnostics.png", "FD001 conformal interval diagnostics"), ("trajectories.png", "Sensor degradation trajectories"), ("comparison.png", "Model comparison across baselines and sequence models")],
        extra_section="""<section class="cs-section"><h2>Interactive FD001 Benchmark Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-mode="cap">Capped (125 cyc)</button><button type="button" class="lang-tab" data-mode="uncap">Uncapped</button></div><div class="bench-list" id="mx-bench"></div></section>""",
        extra_js="""const mxData=[{name:'GRU (offline GPU)',sub:'Kaggle T4 benchmark',cap:14.08,uncap:15.23,muted:false},{name:'XGBoost v2.0.0',sub:'Served champion',cap:15.83,uncap:17.07,muted:false},{name:'Ridge Regression',sub:'Linear baseline',cap:17.41,uncap:18.65,muted:true},{name:'Median Baseline',sub:'Reference',cap:49.20,uncap:49.82,muted:true}];function renderMx(m){document.getElementById('mx-bench').innerHTML=mxData.map(d=>{const v=d[m],pct=Math.max(4,(v/52)*100).toFixed(1);return `<div class="bench-row"><div class="bench-label">${d.name}<small>${d.sub}</small></div><div class="bench-track"><div class="bench-fill ${d.muted?'is-muted':''}" style="width:${pct}%"></div></div><div class="bench-val">${v.toFixed(2)}</div></div>`;}).join('');}renderMx('cap');document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');renderMx(t.dataset.mode);}));""",
        extra_links=[("Technical Report (PDF)", "https://github.com/Omkadam01/MaintenX-AI/blob/main/docs/MaintenX-AI-Technical-Report.pdf")],
    )),
    ("documind-ai", page(
        "documind-ai", "DocuMind AI", "#0F766E", "The Knowledge Atelier · Hybrid RAG Workspace", "v3.0.0",
        "An evidence-grounded document workspace with multi-format uploads, hybrid BM25 and TF-IDF retrieval, live GPT-OSS answers, interactive page citations, Research and Study Studios, and artifact exports. The public frontend runs on Vercel, with a Render Free backend and temporary demo storage.",
        "DocuMind AI v3.0 evolves a multi-PDF chatbot into a complete research and learning atelier with Light, Dark, and System themes, verifiable citations, and multi-format artifact exports.",
        "Standard PDF chat interfaces hallucinate facts, mix up documents, hide retrieval evidence, and offer no structured study or research synthesis workflows.",
        "DocuMind AI fuses lexical BM25 and semantic cosine ranking via Reciprocal Rank Fusion (RRF), streams grounded tokens over SSE, and exposes every cited passage inside a resizable Evidence Inspector.",
        [
            ("Evidence Inspector", "Resizable drawer displaying exact filename, page number, highlighted passage, and PDF preview toggle."),
            ("Research Studio", "Budget-aware cross-document summaries, findings, contradictions, methodology, and tables."),
            ("Study Studio", "Flashcards, graded MCQ quizzes with explanations, definitions, and structured study notes."),
            ("Document Library", "PDF, DOCX, TXT & Markdown uploads with SHA-256 dedup, tags, search, and reindex."),
            ("Real Exports", "Export saved artifacts to Markdown, TXT, CSV, PDF, and OpenXML DOCX with citations."),
            ("Security & Storage", "PBKDF2-HMAC-SHA256 auth, ownership enforcement, prompt-injection guards, SQLite WAL."),
        ],
        ["Upload (PDF/DOCX/TXT/MD)", "Page-Aware Ingestion + SQLite WAL", "Hybrid BM25 + Semantic RRF", "Prompt Guard + Citation Framing", "True SSE Token Stream", "Inspector / Studios / Exports"],
        "<ul><li><strong>Version status:</strong> Production v3.0.0 verified with real GPT-OSS answers, streamed tokens, and interactive source citations. Render Free can cold start after inactivity. Temporary storage can reset demo accounts, documents, sessions, and artifacts.</li><li><strong>Retrieval:</strong> Balanced multi-document BM25 + semantic RRF (no pickle serialization).</li><li><strong>Streaming:</strong> True SSE <code>/ask/stream</code> with AbortController stop/cancel &amp; regenerate.</li></ul>",
        ["React 18", "Vite 5", "FastAPI", "Hybrid RAG", "BM25 + TF-IDF + RRF", "SSE", "Groq GPT-OSS", "SQLite WAL", "Docker"],
        "https://github.com/Omkadam01/DocuMind-AI", "https://documind-ai-beige.vercel.app/",
        "https://drive.google.com/file/d/1BVhkdhrlCVOmGRUUUyOOHXGTVyvonMZ6/view",
        "logo.svg", False,
        [("production-evidence-inspector.png", "Production Evidence Inspector (dark theme)"), ("production-grounded-chat.png", "Production Conversational RAG workspace"), ("production-research.png", "Production Research Studio"), ("production-study.png", "Production Study Studio"), ("production-library.png", "Production Document Library"), ("production-landing-desktop.png", "Production landing page (v3.0.0)")],
        extra_section="""<section class="cs-section"><h2>Interactive v3.0 Studio Switcher</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/documind-ai/production-evidence-inspector.png">Evidence Inspector</button><button type="button" class="lang-tab" data-img="../assets/projects/documind-ai/production-grounded-chat.png">RAG Chat</button><button type="button" class="lang-tab" data-img="../assets/projects/documind-ai/production-research.png">Research Studio</button><button type="button" class="lang-tab" data-img="../assets/projects/documind-ai/production-study.png">Study Studio</button><button type="button" class="lang-tab" data-img="../assets/projects/documind-ai/production-library.png">Document Library</button></div><div class="cs-preview-frame"><img id="dm-preview" src="../assets/projects/documind-ai/production-evidence-inspector.png" alt="DocuMind AI v3.0 studio view" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('dm-preview').src=t.dataset.img;}));""",
        extra_links=[("Release", "https://github.com/Omkadam01/DocuMind-AI/releases/tag/v3.0.0"), ("API Docs", "https://documind-ai-jr89.onrender.com/docs")],
    )),
    ("verinexxa-ai", page(
        "verinexxa-ai", "VeriNexxa AI", "#63B0C4", "Healthcare Payment Integrity & Intelligence", "v1.0.0",
        "An explainable, human-supervised healthcare claims intelligence platform for billing pattern investigation, temporal policy retrieval, and analyst audit workflows using synthetic/public-use demo data.",
        "VeriNexxa AI consolidates coding edits, cross-claim anomaly detection, hybrid BM25/code policy retrieval, and append-only audit queues inside one lightweight containerized workspace.",
        "Payment integrity analysts reconcile policy effective dates, coding rules, and utilization histories across fragmented tools where opaque denials undermine trust.",
        "Deterministic-first rules produce evidence-linked investigation indicators paired with cited policy excerpts and mandatory human review.",
        [
            ("Claims Intelligence", "Quarter-aware PTP/MUE rule evaluation, integer-keyed indexing, and historical replay."),
            ("Cross-Claim Patterns", "Exact/near-duplicate detection, split-billing indicators, and rolling frequency spikes."),
            ("Temporal Policy RAG", "Effective-date & jurisdiction-aware retrieval with quotation checks and explicit abstention."),
            ("Audit & Localization", "Append-only review history, EN/HI/MR/ES interface, light/dark themes."),
        ],
        ["Claims & Policy Inputs", "Validation & Provenance", "PTP/MUE + Pattern Engines", "Temporal Policy Retrieval", "Unified Audit Queue", "Human Review & Feedback"],
        "<ul><li><strong>71 automated tests passed</strong> · <strong>84% statement coverage</strong></li><li><strong>Audit queue P95 latency:</strong> 28.4 ms</li><li><strong>Peak memory:</strong> 191.4 MiB inside a 512 MiB Docker container</li></ul>",
        ["Python", "pandas", "NumPy", "Pydantic", "SQLite WAL", "Docker", "JavaScript"],
        "https://github.com/Omkadam01/VeriNexxa-AI", "https://verinexxa-ai.onrender.com/",
        "https://drive.google.com/file/d/1NH58ZPCHmzI2MRgOzS0lK6xeFw8hxmdu/view",
        "logo.svg", False,
        [("workspace-dark.png", "Dark mode workspace"), ("workspace-overview.png", "Analyst overview"), ("architecture.png", "Deterministic-first architecture")],
        extra_section="""<section class="cs-section"><h2>Interactive Workspace &amp; Architecture Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/verinexxa-ai/workspace-dark.png">Dark Workspace</button><button type="button" class="lang-tab" data-img="../assets/projects/verinexxa-ai/workspace-overview.png">Overview</button><button type="button" class="lang-tab" data-img="../assets/projects/verinexxa-ai/architecture.png">Architecture</button></div><div class="cs-preview-frame"><img id="vn-preview" src="../assets/projects/verinexxa-ai/workspace-dark.png" alt="VeriNexxa AI preview" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('vn-preview').src=t.dataset.img;}));""",
        extra_links=[("Architecture Doc", "https://github.com/Omkadam01/VeriNexxa-AI/blob/main/docs/ARCHITECTURE.md")],
    )),
    ("gi-vision-xai", page(
        "gi-vision-xai", "GI-Vision XAI", "#4FB5A8", "Explainable AI for Gastrointestinal Imaging", "v2.0.0",
        "An uncertainty-aware, quality-gated gastrointestinal endoscopy research platform featuring ResNet-18 classification, explainability, and 100% browser-side ONNX Runtime Web inference.",
        "GI-Vision XAI v2.0 runs neural network inference locally in the visitor’s browser via WebAssembly (with WebGPU fallback probing), keeping sensitive images strictly on-device.",
        "Medical imaging benchmarks frequently leak near-duplicates between splits and hide prediction uncertainty behind uncalibrated softmax scores.",
        "The platform enforces duplicate-grouped splitting across 6,000 images, adds heuristic image-quality gating and entropy abstention flags, and surfaces model-influence visualizations (not clinical lesion localization).",
        [
            ("Client-Side ONNX", "FP32 (42.63 MB) default + experimental INT8 (10.71 MB) model running 100% in browser."),
            ("Quality & Uncertainty", "Heuristic image-quality gating and entropy-based abstention diagnostics."),
            ("Explainability", "Gradient-free occlusion explainability in browser + Grad-CAM in PySide6 desktop app."),
            ("Leakage-Aware Split", "2,391 train / 1,804 val / 1,805 duplicate-grouped test images across 4 classes."),
        ],
        ["Image Input (On-Device)", "Quality Gating Check", "ONNX WASM ResNet-18", "Entropy Uncertainty Flag", "Occlusion / Grad-CAM Map", "Research Export"],
        "<ul><li><strong>Research split (image-level, n=1,805):</strong> 97.06% Accuracy · 96.98% Macro F1.</li><li><strong>Macro Sensitivity:</strong> 96.98% · <strong>Macro Specificity:</strong> 99.03% · <strong>Macro OVR AUC:</strong> 99.87%.</li><li><strong>Status:</strong> Research prototype (not clinically validated diagnostic software).</li></ul>",
        ["Python", "PyTorch", "ONNX Runtime Web", "WebAssembly", "ResNet-18", "Grad-CAM", "PySide6"],
        "https://github.com/Omkadam01/GI-Vision-XAI", "https://omkadam01.github.io/GI-Vision-XAI/",
        "https://drive.google.com/file/d/1dEJDnOVMRqTr33pAJPAbi3giaLNGrphu/view",
        "logo.png", False,
        [("live-v2.png", "Live v2.0 ONNX Web Studio"), ("confusion-matrix.png", "Normalized confusion matrix (n=1,805)"), ("roc-pr.png", "ROC and Precision-Recall curves"), ("macro-f1.png", "Validation Macro F1 progression")],
        extra_section="""<section class="cs-section"><h2>Interactive Evaluation Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/gi-vision-xai/live-v2.png">Live v2.0 Studio</button><button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/confusion-matrix.png">Confusion Matrix</button><button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/roc-pr.png">ROC / PR Curves</button><button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/macro-f1.png">Macro F1</button></div><div class="cs-preview-frame" style="background:#fff;padding:10px"><img id="gi-preview" src="../assets/projects/gi-vision-xai/live-v2.png" alt="GI-Vision XAI view" style="max-height:520px;object-fit:contain;margin:auto" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('gi-preview').src=t.dataset.img;}));""",
    )),
    ("fasalbima-sathi", page(
        "fasalbima-sathi", "FasalBima Sathi", "#9CC27E", "Generative AI for Agricultural Insurance", "v1.0.0",
        "An independent, multilingual, source-grounded AI assistant simplifying PMFBY crop insurance guidance, deterministic premium estimation, voice assistance, and offline claim preparation in English, Hindi, and Marathi.",
        "FasalBima Sathi connects official PMFBY guideline PDFs to accessible farmer-friendly Q&A, pure-Python Decimal premium tools, and printable offline claim packets.",
        "Navigating statutory crop insurance rules, deadlines, and unit conversions is difficult across dense English PDFs and regional languages.",
        "Answers retrieve cited official guideline passages via Chroma while all premium arithmetic executes inside deterministic, human-confirmed Python Decimal functions.",
        [
            ("Multilingual Q&A", "English, Marathi, and Hindi guidance with clickable PDF page citations."),
            ("Deterministic Math", "Decimal rounding (Kharif 2%, Rabi 1.5%, commercial 5%) with ha/acre isolation."),
            ("Offline Claim Packet", "IST 72-hour deadline clock, 7/12 & 8A guidance, printable HTML checklist."),
            ("Production Safeguards", "Rate limiting, prompt-injection guards, LRU cache, optional Web Speech input."),
        ],
        ["Farmer (EN/HI/MR)", "FastAPI Guard Layer", "LangGraph + Chroma Top-5", "Groq / Gemini Fallback", "Decimal HITL Estimator", "Cited Answer / Offline Packet"],
        "<ul><li><strong>Languages:</strong> English, Hindi, and Marathi with source-freshness indicators.</li><li><strong>Benchmark:</strong> 5/5 exact-repeat live cache verification pairs passed.</li><li><strong>Notice:</strong> Independent guidance tool (not a government portal or insurer service).</li></ul>",
        ["Python", "FastAPI", "LangGraph", "Chroma", "Streamlit", "Groq", "Gemini", "Docker"],
        "https://github.com/Omkadam01/FasalBima-Sathi", "https://fasalbima-sathi.onrender.com/",
        "https://drive.google.com/file/d/1vNWJ1aUgT-T9yF5BkM_MHyvMGO0--0x7/view",
        "logo.svg", False,
        [("ui-english.jpg", "English interface"), ("ui-marathi.jpg", "Marathi interface"), ("ui-premium.jpg", "Deterministic premium estimator")],
        extra_section="""<section class="cs-section"><h2>Multilingual Interface Switcher</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/fasalbima-sathi/ui-english.jpg">English</button><button type="button" class="lang-tab" data-img="../assets/projects/fasalbima-sathi/ui-marathi.jpg">Marathi (मराठी)</button><button type="button" class="lang-tab" data-img="../assets/projects/fasalbima-sathi/ui-premium.jpg">Premium Estimator</button></div><div class="cs-preview-frame"><img id="fb-preview" src="../assets/projects/fasalbima-sathi/ui-english.jpg" alt="FasalBima Sathi interface" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('fb-preview').src=t.dataset.img;}));""",
        extra_links=[("Technical Report", "https://github.com/Omkadam01/FasalBima-Sathi/blob/main/docs/TECHNICAL_REPORT.md")],
    )),
    ("ai-restoration-studio", page(
        "ai-restoration-studio", "AI Restoration Studio", "#94A3B8", "Microscopy Denoising & Super-Resolution", "Research",
        "Two-stage grayscale microscopy and semiconductor image restoration pipeline combining Restormer denoising with EDSR 2× super-resolution, nine benchmarked architectures, and a PyQt6 desktop app.",
        "AI Restoration Studio restores degraded SEM/microscopy images at native resolution before performing 2× super-resolution using tiled overlap inference.",
        "Acquisition noise, optical distortion, and low resolution obscure fine semiconductor structures needed for inspection and analysis.",
        "A reproducible dual-stage Restormer → EDSR ×2 pipeline paired with a graphical Windows app, CLI modes, and 9-architecture multi-family benchmarks.",
        [
            ("Two-Stage Pipeline", "Same-resolution Restormer denoising followed by EDSR 2× reconstruction."),
            ("9 Benchmarked Models", "Restormer, EDSR, MIRNet-v2, MPRNet, NAFNet, SRCNN, RCAN, ESRGAN, SwinIR."),
            ("Tiled Inference", "Overlap-tiled prediction controlling memory on large 1024×768 microscopy frames."),
            ("Evaluation Suite", "Optional PSNR, SSIM, MAE, MSE, and RMSE calculation with JSON exports."),
        ],
        ["Degraded SEM Input", "Normalize & Tile", "Restormer Denoising", "EDSR 2× Super-Res", "Stitch & Compare", "Save / Evaluate"],
        "<ul><li><strong>Paired dataset:</strong> 4,158 source SEM images (2,910 train / 831 val / 417 test).</li><li><strong>Deliverables:</strong> 34-page technical report, checkpoints, notebooks, and PyQt6 GUI.</li></ul>",
        ["Python", "PyTorch", "Restormer", "EDSR", "PyQt6", "CUDA"],
        "https://github.com/Omkadam01/AI-Restoration-Studio", None, None,
        "logo.png", False,
        [("sample-triplet.png", "Real Restormer SEM output: Input · Prediction · HR"), ("restormer-curves.png", "Restormer training curves"), ("edsr-curves.png", "EDSR training curves")],
        extra_section="""<section class="cs-section"><h2>Interactive Before &amp; After SEM Slider</h2><div class="ba-wrap"><img src="../assets/projects/ai-restoration-studio/sample-input.png" alt="Degraded SEM input"/><img id="ba-after" class="ba-after" src="../assets/projects/ai-restoration-studio/sample-restored.png" alt="Restormer restored SEM output"/><div id="ba-divider" class="ba-divider"></div><span class="ba-tag ba-tag-left">INPUT</span><span class="ba-tag ba-tag-right">RESTORMER</span></div><label for="ba-range" class="sr-only">Compare input and Restormer output</label><input id="ba-range" class="ba-range" type="range" min="0" max="100" value="50"/></section>""",
        extra_js="""const rng=document.getElementById('ba-range'),aft=document.getElementById('ba-after'),div=document.getElementById('ba-divider');rng.addEventListener('input',()=>{const v=rng.value;aft.style.clipPath=`inset(0 0 0 ${v}%)`;div.style.left=`${v}%`;});""",
        extra_links=[("Dataset Audit", "https://github.com/Omkadam01/AI-Restoration-Studio/blob/main/Dataset/Report/README.md")],
    )),
    ("hyperluma", page(
        "hyperluma", "HYPERLUMA", "#A799D4", "Hyperspectral Retinal Imaging Prototype", "SMART Lab Collab",
        "Collaborative ophthalmic research prototype integrating hyperspectral datacube analysis, soft-voting vision ensembles, Grad-CAM explainability, and dual Windows/Raspberry Pi deployment.",
        "HYPERLUMA combines retinal fundus classification across six categories with HSI cube ingestion, interactive ROI extraction, and wavelength reflectance curve plotting.",
        "Single-modality RGB retinal imaging misses subtle optical reflectance signatures tied to ocular pathology.",
        "Pairs diverse vision ensembles with continuous hyperspectral signature plotting across both clinical desktop PCs and portable Raspberry Pi camera rigs.",
        [
            ("Ensemble Backbones", "Swin Transformer, EfficientNetV2-S, ResNeXt-50, FNet, and Perceiver IO soft-voting."),
            ("HSI Datacube Loader", "Ingests .mat, .npy, and ENVI raw files with interactive rectangle/circle ROI plots."),
            ("Grad-CAM Overlay", "Visualizes class-activation influence regions over fundus captures."),
            ("Dual Deployment", "Windows PyQt desktop app + ARM-optimized Raspberry Pi OS kiosk launcher."),
        ],
        ["Camera / HSI Cube", "Quality & ROI Selection", "Vision Ensemble Inference", "Spectral Curve (400–750 nm)", "Grad-CAM Overlay", "PDF / JSON / Excel Report"],
        "<ul><li><strong>Diagnostic categories:</strong> 6 classes (AMD, Cataract, Dementia markers, Diabetes/DR, Glaucoma, Normal).</li><li><strong>Attribution:</strong> Collaborative SMART Lab repository preserved transparently as a fork (research prototype).</li></ul>",
        ["Python", "PyTorch", "Swin", "EfficientNetV2", "Grad-CAM", "PyQt", "Raspberry Pi"],
        "https://github.com/Omkadam01/Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection", None, None,
        None, False,
        [("screen-1.png", "Desktop UI: ROI, Grad-CAM & spectral curve (400–750 nm)"), ("screen-2.png", "Diagnostic screen 2"), ("screen-3.png", "Hyperspectral analysis screen 3")],
        extra_section="""<section class="cs-section"><h2>Interactive Desktop Capture Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/hyperluma/screen-1.png">ROI + Grad-CAM + Spectrum</button><button type="button" class="lang-tab" data-img="../assets/projects/hyperluma/screen-2.png">Screen 2</button><button type="button" class="lang-tab" data-img="../assets/projects/hyperluma/screen-3.png">Screen 3</button></div><div class="cs-preview-frame"><img id="hl-preview" src="../assets/projects/hyperluma/screen-1.png" alt="HYPERLUMA screen"/></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('hl-preview').src=t.dataset.img;}));""",
    )),
]

for slug, html in PAGES:
    dest = OUT / f"{slug}.html"
    dest.write_text(html, encoding="utf-8")
    print(f"Generated V5.1 projects/{slug}.html ({len(html):,} bytes)")
