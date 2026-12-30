"""Generate V5 product-grade case-study HTML pages (compact watermark header, no repeated poster, no standalone limitation blocks)."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "projects"
OUT.mkdir(parents=True, exist_ok=True)


def page(slug, title, accent, spec, version, lead, overview, problem, arch, results_html, tech, repo_url, live_url, demo_url, logo_file, logo_dark_bg, gallery, extra_section="", extra_js=""):
    logo_cls = "cs-logo needs-dark" if logo_dark_bg else "cs-logo"
    logo_img = f'<img src="../assets/projects/{slug}/{logo_file}" alt="{title} logo" class="{logo_cls}" />' if logo_file else ""
    wm_img = f'<img src="../assets/projects/{slug}/{logo_file}" alt="" class="cs-watermark" aria-hidden="true" />' if logo_file else ""

    btns = []
    if live_url:
        btns.append(f'<a href="{live_url}" class="act-btn is-primary" target="_blank" rel="noopener noreferrer">Live Application</a>')
    if demo_url:
        btns.append(f'<a href="{demo_url}" class="act-btn" target="_blank" rel="noopener noreferrer">Full Demo</a>')
    btns.append(f'<a href="{repo_url}" class="act-btn" target="_blank" rel="noopener noreferrer">GitHub</a>')

    tech_html = "".join(f'<span class="tech-tag">{t}</span>' for t in tech)
    arch_html = "".join(f"<li>{a}</li>" for a in arch)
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
  <title>{title} — Case Study | Project Showcase</title>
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
        <a href="../index.html#work">Selected Projects</a>
        <a href="../archive.html">All Projects</a>
        <a href="{repo_url}" class="hide-sm" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
      </nav>
      <div class="nav-actions">
        <button type="button" id="btn-theme" class="icon-btn">Dark</button>
      </div>
    </div>
  </header>

  <section class="cs-hero">
    {wm_img}
    <div class="wrap" style="position:relative;z-index:2">
      <a href="../index.html#work" class="cs-back">← Selected Projects</a>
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
      <div><h2>Problem &amp; Motivation</h2><p>{problem}</p></div>
    </section>

    <section class="cs-section cs-two">
      <div><h2>Architecture &amp; Implementation</h2><ul>{arch_html}</ul></div>
      <div><h2>Verified Results</h2>{results_html}</div>
    </section>

    {extra_section}

    <section class="cs-section" style="border-bottom:0">
      <h2>Application Visuals &amp; Evidence</h2>
      <div class="cs-gallery">{gal_html}</div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <a href="../index.html#work">← Back to Selected Projects</a>
      <div class="footer-links">
        <a href="../archive.html">All Projects</a>
        <a href="{repo_url}" target="_blank" rel="noopener noreferrer">Upstream Documentation &amp; Source</a>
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
        "An end-to-end industrial AI platform predicting equipment remaining useful life, failure risks, and model drift using explainable machine learning on simulated NASA C-MAPSS FD001 turbofan data.",
        "MaintenX AI transforms multi-sensor degradation sequences into transparent maintenance intelligence, pairing vectorized NumPy feature engineering with served XGBoost inference, conformal prediction intervals, and a 12-workflow React + TypeScript interface.",
        "Predictive maintenance prototypes often overlook temporal leakage, uncertainty bounds, and drift monitoring. MaintenX AI enforces chronology validation, engine-grouped 3-way splits (70/15/15, zero overlap), and automated MLflow/DVC lifecycle tracking.",
        [
            "Causal vectorized NumPy pipeline (153 features, zero future leakage) delivering 18.52× speedup (272.56 ms → 14.71 ms).",
            "Active served champion fd001-xgboost-v2.0.0 alongside offline GRU/CNN1D Kaggle T4 benchmarks.",
            "Split-conformal 90% uncertainty intervals (±31.53 cyc XGBoost, ±25.06 cyc GRU) and Bonferroni-calibrated KS/PSI drift monitoring.",
            "FastAPI REST backend, Prometheus /metrics, MLflow 3.19 registry, and read-only public demo mode.",
        ],
        "<ul><li><strong>XGBoost v2.0.0 (served, simulated FD001):</strong> 15.83 historical test RMSE (cap 125) / 17.07 uncapped · 15.09 Sel-Val.</li><li><strong>GRU (offline GPU benchmark):</strong> 14.08 test RMSE (cap 125) / 15.23 uncapped.</li><li><strong>Risk classifier (≤30 cyc):</strong> 0.988 test ROC-AUC, 0.870 F1.</li><li><strong>Local HTTP latency:</strong> 31.70 ms median / 44.55 ms P95.</li></ul>",
        ["Python", "XGBoost", "FastAPI", "React", "TypeScript", "MLflow", "DVC", "SHAP", "Docker"],
        "https://github.com/Omkadam01/MaintenX-AI", "https://maintenx-ai.onrender.com/",
        "https://drive.google.com/file/d/1tL-c51d3oU3cQYjIGvxCTMBoGKHMHoK4/view",
        "logo.svg", True,
        [("diagnostics.png", "NASA C-MAPSS FD001 conformal interval diagnostics"), ("trajectories.png", "Sensor degradation trajectories"), ("comparison.png", "Model comparison across baselines and sequence architectures"), ("cover-raw.png", "MaintenX AI product preview")],
        extra_section="""<section class="cs-section"><h2>Interactive FD001 Benchmark Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-mode="cap">Capped (125 cyc)</button><button type="button" class="lang-tab" data-mode="uncap">Uncapped</button></div><div class="bench-list" id="mx-bench"></div></section>""",
        extra_js="""const mxData=[{name:'GRU (offline GPU)',sub:'Kaggle T4 benchmark',cap:14.08,uncap:15.23,muted:false},{name:'XGBoost v2.0.0',sub:'Served champion',cap:15.83,uncap:17.07,muted:false},{name:'Ridge Regression',sub:'Linear baseline',cap:17.41,uncap:18.65,muted:true},{name:'Median Baseline',sub:'Reference',cap:49.20,uncap:49.82,muted:true}];function renderMx(m){document.getElementById('mx-bench').innerHTML=mxData.map(d=>{const v=d[m],pct=Math.max(4,(v/52)*100).toFixed(1);return `<div class="bench-row"><div class="bench-label">${d.name}<small>${d.sub}</small></div><div class="bench-track"><div class="bench-fill ${d.muted?'is-muted':''}" style="width:${pct}%"></div></div><div class="bench-val">${v.toFixed(2)}</div></div>`;}).join('');}renderMx('cap');document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');renderMx(t.dataset.mode);}));""",
    )),
    ("documind-ai", page(
        "documind-ai", "DocuMind AI", "#8B7BFF", "Intelligent Document Analysis & RAG", "v2.0",
        "A generative AI document intelligence platform enabling conversational Q&A across multiple PDFs with semantic FAISS retrieval, exact page-level citations, and persistent conversation history.",
        "DocuMind AI lets users upload multiple PDF documents and query them naturally through a responsive React + FastAPI conversational workspace powered by Groq LLaMA 3.3 70B.",
        "Single-document chat tools lose context across related files and omit source provenance. DocuMind AI balances retrieval across all uploaded PDFs and grounds every response with explicit page numbers.",
        [
            "React 18 + Vite + Tailwind + Framer Motion frontend decoupled from an async FastAPI REST backend.",
            "PyPDF extraction → LangChain chunking (350 tokens, 15% overlap) → MiniLM-L6-v2 (384-d) embeddings.",
            "Balanced per-document FAISS cosine similarity retrieval + Groq LLaMA 3.3 70B + optional DuckDuckGo web search.",
            "SQLite session persistence preserving 6-turn conversational context across restarts.",
        ],
        "<ul><li><strong>Live deployment:</strong> Verified HTTP 200 on Vercel.</li><li><strong>Retrieval:</strong> Simultaneous multi-PDF balanced FAISS search with page citations.</li><li><strong>Persistence:</strong> SQLite-backed named sessions and message history.</li></ul>",
        ["React 18", "FastAPI", "LangChain", "FAISS", "Groq LLaMA 3.3", "SQLite", "Tailwind"],
        "https://github.com/Omkadam01/DocuMind-AI", "https://documind-ai-beige.vercel.app/",
        "https://drive.google.com/file/d/1BVhkdhrlCVOmGRUUUyOOHXGTVyvonMZ6/view",
        "logo.png", False,
        [("live-ui.png", "Live DocuMind AI application interface")],
    )),
    ("verinexxa-ai", page(
        "verinexxa-ai", "VeriNexxa AI", "#63B0C4", "Healthcare Payment Integrity & Intelligence", "v1.0.0",
        "An explainable, human-supervised healthcare claims intelligence platform for billing pattern investigation, temporal policy retrieval, and streamlined analyst audit workflows using synthetic/public-use demo data.",
        "VeriNexxa AI consolidates quarter-aware PTP/MUE coding edits, cross-claim pattern detection, hybrid BM25/code policy retrieval, and an append-only audit queue inside a lightweight containerized workspace.",
        "Analysts often reconcile coding rules, effective dates, and claim histories across disconnected systems. VeriNexxa AI provides evidence-linked investigation indicators built for human review.",
        [
            "Integer-keyed claims engine with atomic rule reload and historical replay.",
            "Cross-claim detector for duplicates, split-billing indicators, and rolling frequency anomalies.",
            "Temporal policy retrieval with effective-date scoping, quote verification, and explicit abstention.",
            "Multilingual UI (EN, HI, MR, ES), light/dark themes, and SQLite WAL storage in a 512 MiB Docker container.",
        ],
        "<ul><li><strong>71 tests passed</strong> · <strong>84% statement coverage</strong></li><li><strong>Audit queue P95 latency:</strong> 28.4 ms</li><li><strong>Peak memory:</strong> 191.4 MiB inside 512 MiB container</li></ul>",
        ["Python", "pandas", "NumPy", "Pydantic", "SQLite WAL", "Docker", "JavaScript"],
        "https://github.com/Omkadam01/VeriNexxa-AI", "https://verinexxa-ai.onrender.com/",
        "https://drive.google.com/file/d/1NH58ZPCHmzI2MRgOzS0lK6xeFw8hxmdu/view",
        "logo.svg", False,
        [("workspace-dark.png", "Dark mode workspace"), ("workspace-overview.png", "Analyst overview interface"), ("architecture.png", "System architecture diagram")],
        extra_section="""<section class="cs-section"><h2>Interactive Workspace &amp; Architecture Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/verinexxa-ai/workspace-dark.png">Dark Workspace</button><button type="button" class="lang-tab" data-img="../assets/projects/verinexxa-ai/workspace-overview.png">Overview</button><button type="button" class="lang-tab" data-img="../assets/projects/verinexxa-ai/architecture.png">Architecture</button></div><div class="cs-preview-frame"><img id="vn-preview" src="../assets/projects/verinexxa-ai/workspace-dark.png" alt="VeriNexxa AI preview" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('vn-preview').src=t.dataset.img;}));""",
    )),
    ("gi-vision-xai", page(
        "gi-vision-xai", "GI-Vision XAI", "#4FB5A8", "Explainable AI for Gastrointestinal Imaging", "v2.0.0",
        "A medical imaging research platform featuring gastrointestinal endoscopy classification, explainable AI model-influence maps, quality gating, entropy-based uncertainty flags, and privacy-preserving browser-based ONNX inference.",
        "GI-Vision XAI v2.0 runs ResNet-18 ONNX inference client-side via WebAssembly (with WebGPU fallback probing) so images never leave the user’s device, complementing its standalone PySide6 desktop research application.",
        "Endoscopy datasets often leak near-duplicates across splits and report raw accuracy alone. This research platform enforces duplicate-grouped splitting across 6,000 images and reports sensitivity, specificity, macro F1, AUC, and uncertainty diagnostics.",
        [
            "6,000 balanced images (1,500 per class) split via duplicate-aware grouping: 2,391 train / 1,804 val / 1,805 test.",
            "v2.0 Web Studio: ONNX Runtime Web client-side inference (FP32 42.63 MB default, INT8 10.71 MB option).",
            "Heuristic image-quality gating, entropy abstention flags, and gradient-free occlusion / Grad-CAM model-influence maps.",
        ],
        "<ul><li><strong>Research evaluation (image-level duplicate-grouped split, n=1,805):</strong> 97.06% Accuracy · 96.98% Macro F1.</li><li><strong>Macro Sensitivity:</strong> 96.98% · <strong>Macro Specificity:</strong> 99.03% · <strong>Macro OVR AUC:</strong> 99.87%.</li><li><strong>Status:</strong> Medical imaging research prototype (not clinically validated diagnostic software; heatmaps indicate model influence, not lesion localization).</li></ul>",
        ["Python", "PyTorch", "ONNX Runtime Web", "WebAssembly", "ResNet-18", "Grad-CAM", "PySide6"],
        "https://github.com/Omkadam01/GI-Vision-XAI", "https://omkadam01.github.io/GI-Vision-XAI/",
        "https://drive.google.com/file/d/1dEJDnOVMRqTr33pAJPAbi3giaLNGrphu/view",
        "logo.png", False,
        [("live-v2.png", "Live GI-Vision XAI v2.0 Web Studio"), ("confusion-matrix.png", "Normalized confusion matrix (n=1,805)"), ("roc-pr.png", "ROC and Precision-Recall curves"), ("macro-f1.png", "Validation Macro F1 progression")],
        extra_section="""<section class="cs-section"><h2>Interactive Evaluation Explorer</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/gi-vision-xai/live-v2.png">Live v2.0 Studio</button><button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/confusion-matrix.png">Confusion Matrix</button><button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/roc-pr.png">ROC / PR Curves</button><button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/macro-f1.png">Macro F1</button></div><div class="cs-preview-frame" style="background:#fff;padding:10px"><img id="gi-preview" src="../assets/projects/gi-vision-xai/live-v2.png" alt="GI-Vision XAI view" style="max-height:520px;object-fit:contain;margin:auto" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('gi-preview').src=t.dataset.img;}));""",
    )),
    ("fasalbima-sathi", page(
        "fasalbima-sathi", "FasalBima Sathi", "#9CC27E", "Generative AI for Agricultural Insurance", "v1.0.0",
        "An independent, multilingual, source-grounded AI assistant simplifying PMFBY crop insurance guidance, deterministic premium estimation, voice assistance, and offline claim checklists in English, Hindi, and Marathi.",
        "FasalBima Sathi grounds responses directly in indexed official PMFBY documents with clickable PDF page citations, human-approved Decimal premium math, and printable offline claim preparation packets.",
        "Farmers navigating statutory crop insurance rules face dense PDFs and language barriers. FasalBima Sathi isolates arithmetic in pure-Python Decimal tools while surfacing verified policy excerpts.",
        [
            "LangGraph agent with Chroma top-5 retrieval, PDF page citations, and native interrupt human approval.",
            "Pure-Python Decimal premium estimator (Kharif 2%, Rabi 1.5%, commercial 5%) with ha/acre unit isolation.",
            "IST 72-hour reporting deadline clock, printable offline HTML packet, and optional Web Speech input.",
        ],
        "<ul><li><strong>Languages:</strong> English, Hindi, and Marathi with source-freshness indicators.</li><li><strong>Safeguards:</strong> Per-client rate limiting, prompt-injection &amp; leakage checks, bounded LRU cache.</li></ul>",
        ["Python", "FastAPI", "LangGraph", "Chroma", "Streamlit", "Groq", "Gemini", "Docker"],
        "https://github.com/Omkadam01/FasalBima-Sathi", "https://fasalbima-sathi.onrender.com/",
        "https://drive.google.com/file/d/1vNWJ1aUgT-T9yF5BkM_MHyvMGO0--0x7/view",
        "logo.svg", False,
        [("ui-english.jpg", "English interface"), ("ui-marathi.jpg", "Marathi interface"), ("ui-premium.jpg", "Deterministic premium estimator")],
        extra_section="""<section class="cs-section"><h2>Multilingual Interface Switcher</h2><div class="lang-tabs"><button type="button" class="lang-tab is-active" data-img="../assets/projects/fasalbima-sathi/ui-english.jpg">English</button><button type="button" class="lang-tab" data-img="../assets/projects/fasalbima-sathi/ui-marathi.jpg">Marathi (मराठी)</button><button type="button" class="lang-tab" data-img="../assets/projects/fasalbima-sathi/ui-premium.jpg">Premium Estimator</button></div><div class="cs-preview-frame"><img id="fb-preview" src="../assets/projects/fasalbima-sathi/ui-english.jpg" alt="FasalBima Sathi interface" /></div></section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('fb-preview').src=t.dataset.img;}));""",
    )),
    ("ai-restoration-studio", page(
        "ai-restoration-studio", "AI Restoration Studio", "#94A3B8", "Microscopy Denoising & Super-Resolution", "Research",
        "Two-stage grayscale microscopy and semiconductor image restoration pipeline combining Restormer denoising with EDSR 2× super-resolution, nine benchmarked architectures, and a PyQt6 desktop interface.",
        "AI Restoration Studio restores degraded SEM/microscopy images at native resolution before performing 2× super-resolution using tiled overlap inference to control memory usage.",
        "Acquisition noise and optical distortion obscure fine semiconductor edges. This platform enables reproducible multi-family benchmarking across CNN, attention, GAN, and transformer models.",
        [
            "Fixed Restormer → EDSR ×2 deployment pipeline with CLI modes (denoise, sr, full) and PyQt6 desktop UI.",
            "Benchmarks 9 architectures (Restormer, EDSR, MIRNet-v2, MPRNet, NAFNet, SRCNN, RCAN, ESRGAN, SwinIR).",
            "Source-level paired split of 4,158 images: 2,910 train / 831 val / 417 test.",
        ],
        "<ul><li><strong>Dataset:</strong> 4,158 paired source SEM images with audit report.</li><li><strong>Outputs:</strong> Checkpoints, notebooks, 34-page technical report, and Windows GUI.</li></ul>",
        ["Python", "PyTorch", "Restormer", "EDSR", "PyQt6", "CUDA"],
        "https://github.com/Omkadam01/AI-Restoration-Studio", None, None,
        "logo.png", False,
        [("sample-triplet.png", "Real Restormer SEM output: Input · Prediction · HR"), ("restormer-curves.png", "Restormer training curves"), ("edsr-curves.png", "EDSR training curves")],
        extra_section="""<section class="cs-section"><h2>Interactive Before &amp; After SEM Slider</h2><div class="ba-wrap"><img src="../assets/projects/ai-restoration-studio/sample-input.png" alt="Degraded SEM input"/><img id="ba-after" class="ba-after" src="../assets/projects/ai-restoration-studio/sample-restored.png" alt="Restormer restored SEM output"/><div id="ba-divider" class="ba-divider"></div><span class="ba-tag ba-tag-left">INPUT</span><span class="ba-tag ba-tag-right">RESTORMER</span></div><label for="ba-range" class="sr-only">Compare input and Restormer output</label><input id="ba-range" class="ba-range" type="range" min="0" max="100" value="50"/></section>""",
        extra_js="""const rng=document.getElementById('ba-range'),aft=document.getElementById('ba-after'),div=document.getElementById('ba-divider');rng.addEventListener('input',()=>{const v=rng.value;aft.style.clipPath=`inset(0 0 0 ${v}%)`;div.style.left=`${v}%`;});""",
    )),
    ("hyperluma", page(
        "hyperluma", "HYPERLUMA", "#A799D4", "Hyperspectral Retinal Imaging Prototype", "SMART Lab Collab",
        "Collaborative ophthalmic research prototype integrating hyperspectral datacube analysis, soft-voting vision ensembles, Grad-CAM explainability, and dual Windows/Raspberry Pi deployment.",
        "HYPERLUMA combines retinal fundus classification across six categories with HSI cube ingestion, interactive ROI extraction, and wavelength reflectance curve plotting.",
        "Single-modality RGB screening misses subtle spectral reflectance cues. This SMART Lab collaboration explores pairing vision ensembles with spectral signature analysis on portable hardware.",
        [
            "Soft-voting ensembles across Swin, EfficientNetV2-S, ResNeXt-50, FNet, and Perceiver IO.",
            "HSI cube ingestion (.mat, .npy, ENVI raw) with interactive rectangle/circle ROI plotting.",
            "Grad-CAM overlay and dual Windows desktop / Raspberry Pi OS deployment launchers.",
        ],
        "<ul><li><strong>Classes:</strong> 6 retinal fundus categories (AMD, Cataract, Dementia markers, Diabetic Retinopathy, Glaucoma, Normal).</li><li><strong>Attribution:</strong> Collaborative SMART Lab repository preserved as a fork; research prototype only.</li></ul>",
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
    print(f"Generated V5 projects/{slug}.html ({len(html):,} bytes)")
