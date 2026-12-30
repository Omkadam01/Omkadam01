"""Generate 6 dedicated editorial case-study HTML pages under projects/."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "projects"
OUT.mkdir(parents=True, exist_ok=True)


def page_shell(slug: str, title: str, accent: str, category: str, lead: str, role: str, status: str, repo_url: str, live_url: str | None, extra_links: list[tuple[str, str]], overview: str, problem: str, architecture: list[str], results_html: str, limitation: str, tech: list[str], gallery: list[tuple[str, str]], extra_js: str = "", extra_section: str = "") -> str:
    links_html = f'<a href="{repo_url}" class="btn-primary" target="_blank" rel="noopener noreferrer">Source Code ↗</a>'
    if live_url:
        links_html += f' <a href="{live_url}" class="btn-link" target="_blank" rel="noopener noreferrer">Live Demo</a>'
    for lbl, href in extra_links:
        links_html += f' <a href="{href}" class="btn-link" target="_blank" rel="noopener noreferrer">{lbl}</a>'

    arch_items = "".join(f"<li>{a}</li>" for a in architecture)
    tech_txt = " · ".join(tech)
    gal_html = "".join(
        f'<figure><img src="../assets/projects/{slug}/{fn}" alt="{cap}" loading="lazy"/><figcaption>{cap}</figcaption></figure>'
        for fn, cap in gallery
    )

    return f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="description" content="{title} — Case study by Om Kadam." />
  <title>{title} — Case Study | Om Kadam</title>
  <link rel="icon" type="image/svg+xml" href="../assets/branding/ok-monogram.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../src/styles.css" />
  <style>:root {{ --gold: {accent}; }}</style>
  <script>(function(){{try{{var t=localStorage.getItem('om_theme');if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
</head>
<body>
  <header class="site-nav is-scrolled">
    <div class="wrap nav-inner">
      <a class="nav-brand" href="../index.html">Om <em>Kadam</em></a>
      <nav class="nav-links" aria-label="Case study navigation">
        <a href="../index.html#work">All Work</a>
        <a href="../index.html#about">About</a>
        <a href="../index.html#archive">Archive</a>
      </nav>
      <div class="nav-actions">
        <button type="button" id="btn-theme" class="nav-btn">Light</button>
        <a href="{repo_url}" class="nav-btn" target="_blank" rel="noopener noreferrer">Repo ↗</a>
      </div>
    </div>
  </header>

  <main class="wrap">
    <section class="case-hero">
      <a href="../index.html#work" class="case-back">← Back to Selected Work</a>
      <p class="band-eyebrow">{category}</p>
      <h1>{title}</h1>
      <p class="lead">{lead}</p>
      <div class="hero-actions">{links_html}</div>
      <div class="case-meta-strip">
        <div><span>ROLE</span>{role}</div>
        <div><span>STATUS</span>{status}</div>
        <div><span>STACK</span>{tech_txt}</div>
      </div>
      <div class="case-cover">
        <img src="../assets/projects/{slug}/cover.png" alt="{title} cover" />
      </div>
    </section>

    <section class="case-grid">
      <div>
        <h2>Overview</h2>
        <p>{overview}</p>
      </div>
      <div>
        <h2>Problem &amp; Motivation</h2>
        <p>{problem}</p>
      </div>
    </section>

    <section class="case-grid">
      <div>
        <h2>Architecture &amp; Engineering</h2>
        <ul>{arch_items}</ul>
      </div>
      <div>
        <h2>Verified Results</h2>
        {results_html}
      </div>
    </section>

    {extra_section}

    <section class="band" style="border-bottom:1px solid var(--line)">
      <p class="band-eyebrow">Authentic Artifacts</p>
      <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Evidence &amp; <em>Visuals.</em></h2>
      <div class="case-gallery">{gal_html}</div>
      <div class="case-limit">
        <strong>Scientific Scope &amp; Limitations:</strong> {limitation}
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-meta" style="margin-top:0;border-top:0">
      <a href="../index.html#work" class="btn-link">← Return to Portfolio</a>
      <span>Om Kadam · Sanjivani University · SMART Lab</span>
    </div>
  </footer>

  <script>
    const btn=document.getElementById('btn-theme');
    btn.textContent=document.documentElement.getAttribute('data-theme')==='dark'?'Light':'Dark';
    btn.addEventListener('click',()=>{{
      const n=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';
      document.documentElement.setAttribute('data-theme',n);
      try{{localStorage.setItem('om_theme',n);}}catch(e){{}}
      btn.textContent=n==='dark'?'Light':'Dark';
    }});
    {extra_js}
  </script>
</body>
</html>
"""


PAGES = [
    page_shell(
        slug="maintenx-ai",
        title="MaintenX AI",
        accent="#E0A85C",
        category="Industrial AI · Predictive Maintenance & MLOps",
        lead="Industrial asset intelligence platform featuring remaining useful life (RUL) forecasting, split-conformal uncertainty, KS/PSI drift monitoring, SHAP explainability, and reproducible MLflow/DVC pipelines.",
        role="Creator & Sole Developer",
        status="Release v2.1.0",
        repo_url="https://github.com/Omkadam01/MaintenX-AI",
        live_url="https://maintenx-ai.onrender.com/",
        extra_links=[
            ("Demo Video (MP4)", "https://github.com/Omkadam01/MaintenX-AI/releases/download/v2.1.0/MaintenX-AI-Cinematic-Demo.mp4"),
            ("Technical Report (PDF)", "https://github.com/Omkadam01/MaintenX-AI/blob/main/docs/MaintenX-AI-Technical-Report.pdf"),
        ],
        overview="MaintenX AI turns multi-sensor degradation sequences into transparent maintenance decisions. It pairs a fast, vectorized NumPy feature pipeline with served XGBoost models, conformal prediction intervals, and a 12-workflow React + TypeScript interface.",
        problem="Predictive maintenance demos frequently ignore temporal leakage, model uncertainty, and drift detection. MaintenX AI addresses these gaps with strict chronology validation, engine-grouped 3-way splits (70/15/15, zero overlap), and operational monitoring.",
        architecture=[
            "Causal vectorized NumPy feature engineering (153 features, zero future leakage) delivering 18.52× speedup (272.56 ms → 14.71 ms).",
            "Active served champion fd001-xgboost-v2.0.0 with offline GRU/CNN1D sequence benchmarks trained on Kaggle T4 GPU.",
            "Split-conformal 90% uncertainty intervals (±31.53 cyc XGBoost, ±25.06 cyc GRU with 92% test coverage).",
            "MLflow 3.19 tracking/registry/rollback, reproducible DVC pipeline, SHAP TreeExplainer, and Bonferroni-calibrated KS/PSI drift alerts.",
            "FastAPI backend + Prometheus /metrics + read-only public demo lockdown (HTTP 403 on mutations, 90 RPM limiter).",
        ],
        results_html="""<ul>
          <li><strong>Served XGBoost (fd001-xgboost-v2.0.0):</strong> 15.83 historical test RMSE (cap 125) / 17.07 uncapped · 15.09 Sel-Val RMSE.</li>
          <li><strong>Offline GRU research leader:</strong> 14.08 test RMSE (cap 125) / 15.23 uncapped.</li>
          <li><strong>Failure risk classifier (≤30 cyc):</strong> 0.988 test ROC-AUC, 0.870 F1.</li>
          <li><strong>Serving latency:</strong> 31.70 ms median / 44.55 ms P95 local HTTP inference.</li>
        </ul>""",
        limitation="Trained and evaluated exclusively on simulated NASA C-MAPSS FD001 turbofan degradation data. Not a certified industrial control system. Official FD001 test metrics are historical benchmark comparisons, not a newly unseen blind holdout.",
        tech=["Python", "XGBoost", "FastAPI", "React", "TypeScript", "MLflow", "DVC", "SHAP", "Docker"],
        gallery=[
            ("trajectories.png", "NASA C-MAPSS FD001 sensor degradation trajectories"),
            ("diagnostics.png", "Champion model residual & prediction diagnostics"),
            ("comparison.png", "Model comparison across baselines, XGBoost, and deep sequence models"),
            ("cover-raw.png", "MaintenX AI product visual"),
        ],
        extra_section="""<section class="band" style="border-bottom:1px solid var(--line)">
          <p class="band-eyebrow">Interactive Benchmark</p>
          <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">FD001 Test <em>RMSE Explorer.</em></h2>
          <div class="lang-tabs" role="tablist" aria-label="RMSE evaluation mode" style="margin-top:1.1rem">
            <button type="button" class="lang-tab is-active" data-mode="cap">Capped (125 cyc)</button>
            <button type="button" class="lang-tab" data-mode="uncap">Uncapped</button>
          </div>
          <div class="bench-list" id="mx-bench"></div>
          <p class="showcase-note" style="margin-top:0.9rem">Lower RMSE is better. Official FD001 test partition (100 engines) is a historical benchmark comparison, not a newly unseen blind holdout.</p>
        </section>""",
        extra_js="""const mxData=[
  {name:'GRU (offline GPU)',sub:'Research leader · Kaggle T4',cap:14.08,uncap:15.23,muted:false},
  {name:'XGBoost v2.0.0',sub:'Active served champion',cap:15.83,uncap:17.07,muted:false},
  {name:'Ridge Regression',sub:'Linear baseline',cap:17.41,uncap:18.65,muted:true},
  {name:'Median Baseline',sub:'Dummy reference',cap:49.20,uncap:49.82,muted:true}
];
function renderMx(mode){
  const max=52;
  document.getElementById('mx-bench').innerHTML=mxData.map(d=>{
    const v=d[mode];const pct=Math.max(4,(v/max)*100).toFixed(1);
    return `<div class="bench-row"><div class="bench-label">${d.name}<small>${d.sub}</small></div><div class="bench-track"><div class="bench-fill ${d.muted?'is-muted':''}" style="width:${pct}%"></div></div><div class="bench-val">${v.toFixed(2)}</div></div>`;
  }).join('');
}
renderMx('cap');
document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{
  document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));
  t.classList.add('is-active');renderMx(t.dataset.mode);
}));""",
    ),
    page_shell(
        slug="documind-ai",
        title="DocuMind AI",
        accent="#8B7BFF",
        category="Generative AI · Multi-Document RAG",
        lead="Production-oriented document intelligence platform for conversational Q&A across multiple PDFs with page-level citations, balanced FAISS retrieval, and persistent SQLite conversation history.",
        role="Creator & Sole Developer",
        status="Live Application (Vercel)",
        repo_url="https://github.com/Omkadam01/DocuMind-AI",
        live_url="https://documind-ai-beige.vercel.app/",
        extra_links=[
            ("Watch Demo", "https://drive.google.com/file/d/1BVhkdhrlCVOmGRUUUyOOHXGTVyvonMZ6/view"),
        ],
        overview="DocuMind AI lets users upload multiple PDF documents and ask grounded natural-language questions through a modern React + FastAPI conversational workspace powered by Groq LLaMA 3.3 70B.",
        problem="Single-document chat tools lose context across related PDFs and omit page provenance. DocuMind AI uses balanced FAISS retrieval across every uploaded document, citing exact page numbers and maintaining 6-turn conversational memory.",
        architecture=[
            "Decoupled React 18 + Vite + Tailwind + Framer Motion frontend paired with an async FastAPI REST backend.",
            "PyPDF extraction → LangChain recursive chunking (350 tokens, 15% overlap) → MiniLM-L6-v2 (384-d) embeddings.",
            "Balanced per-document FAISS cosine similarity retrieval + Groq LLaMA 3.3 70B inference with optional DuckDuckGo web augmentation.",
            "SQLite session and message persistence so multi-turn conversations survive restarts.",
        ],
        results_html="""<ul>
          <li><strong>Live deployment:</strong> Verified HTTP 200 on Vercel (<code>documind-ai-beige.vercel.app</code>)</li>
          <li><strong>Grounded answers:</strong> Page-level citations across simultaneous multi-PDF uploads</li>
          <li><strong>Memory:</strong> Persistent SQLite sessions with 6-turn conversational context</li>
        </ul>""",
        limitation="Response accuracy depends on retrieved chunk coverage and external Groq LLM / web search availability. Not intended for confidential regulated records without private hosting.",
        tech=["React 18", "FastAPI", "LangChain", "FAISS", "Groq LLaMA 3.3", "SQLite", "Tailwind"],
        gallery=[
            ("live-ui.png", "Live DocuMind AI workspace captured from documind-ai-beige.vercel.app"),
        ],
    ),
    page_shell(
        slug="gi-vision-xai",
        title="GI-Vision XAI",
        accent="#4FB5A8",
        category="Medical Computer Vision · v2.0 Browser Inference",
        lead="Uncertainty-aware, quality-gated gastrointestinal endoscopy research platform featuring ResNet-18 classification, Grad-CAM / occlusion explainability, entropy-based abstention, and 100% browser-side ONNX Runtime Web inference.",
        role="Researcher & Developer",
        status="Release v2.0.0 · Live Web Studio",
        repo_url="https://github.com/Omkadam01/GI-Vision-XAI",
        live_url="https://omkadam01.github.io/GI-Vision-XAI/",
        extra_links=[
            ("Watch Demo", "https://drive.google.com/file/d/1dEJDnOVMRqTr33pAJPAbi3giaLNGrphu/view"),
        ],
        overview="GI-Vision XAI v2.0 brings privacy-preserving gastrointestinal endoscopy assessment directly into the browser via WebAssembly (with WebGPU fallback probing), ensuring images never leave the user’s device. It pairs v1.0 baseline metrics with image-quality gating and uncertainty flags.",
        problem="Medical imaging benchmarks often suffer from duplicate leakage between train and test splits and report only raw accuracy. This project enforces duplicate-aware grouped splitting, reports sensitivity/specificity/macro F1/AUC, and exposes uncertainty diagnostics.",
        architecture=[
            "Balanced 6,000-image collection (1,500 per class) split with duplicate/near-duplicate grouping: 2,391 train / 1,804 val / 1,805 test.",
            "v2.0 Web Studio runs ResNet-18 ONNX inference client-side via ONNX Runtime Web (FP32 42.63 MB default + experimental INT8 10.71 MB option).",
            "Heuristic image-quality gating, entropy-based abstention flags, and gradient-free occlusion explainability alongside Grad-CAM desktop app.",
        ],
        results_html="""<ul>
          <li><strong>v1.0 Test Accuracy:</strong> 97.06% (duplicate-grouped image-level test split, n=1,805)</li>
          <li><strong>Macro F1:</strong> 96.98% · <strong>Macro Sensitivity:</strong> 96.98%</li>
          <li><strong>Macro Specificity:</strong> 99.03% · <strong>Macro OVR AUC:</strong> 99.87%</li>
          <li><strong>Live Web Studio:</strong> Verified HTTP 200 at <code>omkadam01.github.io/GI-Vision-XAI/</code></li>
        </ul>""",
        limitation="Image-level duplicate-grouped research evaluation only — not patient-level, external, prospective, or clinical validation. Softmax confidence is uncalibrated. Explainability maps highlight model-influence regions, not clinical lesion localization.",
        tech=["Python", "PyTorch", "ONNX Runtime Web", "WebAssembly", "ResNet-18", "Grad-CAM", "PySide6"],
        gallery=[
            ("live-v2.png", "Live GI-Vision XAI v2.0 Web Studio (local ONNX WASM inference)"),
            ("confusion-matrix.png", "Normalized four-class confusion matrix (n=1,805)"),
            ("roc-pr.png", "ROC and Precision-Recall curves across all classes"),
            ("macro-f1.png", "Validation Macro F1 progression"),
        ],
        extra_section="""<section class="band" style="border-bottom:1px solid var(--line)">
          <p class="band-eyebrow">Interactive Explorer</p>
          <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Evaluation <em>Plots &amp; Live UI.</em></h2>
          <div class="lang-tabs" style="margin-top:1.1rem">
            <button type="button" class="lang-tab is-active" data-img="../assets/projects/gi-vision-xai/live-v2.png">Live v2.0 Studio</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/confusion-matrix.png">Confusion Matrix</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/roc-pr.png">ROC / PR Curves</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/gi-vision-xai/macro-f1.png">Validation Macro F1</button>
          </div>
          <div class="case-cover" style="background:#fff;padding:12px;margin-top:0.5rem"><img id="gi-preview" src="../assets/projects/gi-vision-xai/live-v2.png" alt="GI-Vision XAI preview" style="max-height:540px;object-fit:contain;margin:auto" /></div>
        </section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('gi-preview').src=t.dataset.img;}));""",
    ),
    page_shell(
        slug="verinexxa-ai",
        title="VeriNexxa AI",
        accent="#63B0C4",
        category="Healthcare AI · Payment Integrity Platform",
        lead="Explainable, human-in-the-loop workspace for investigating healthcare claims, coding edits, cross-claim utilization patterns, and temporal policy applicability.",
        role="Creator & Sole Developer",
        status="Release v1.0.0",
        repo_url="https://github.com/Omkadam01/VeriNexxa-AI",
        live_url="https://verinexxa-ai.onrender.com/",
        extra_links=[
            ("Demo Video (MP4)", "https://github.com/Omkadam01/VeriNexxa-AI/releases/download/v1.0.0/VeriNexxa-AI-v1.0.0-Demo.mp4"),
            ("Architecture Doc", "https://github.com/Omkadam01/VeriNexxa-AI/blob/main/docs/ARCHITECTURE.md"),
        ],
        overview="VeriNexxa AI unifies deterministic coding edits (quarter-aware PTP/MUE), cross-claim anomaly patterns, hybrid BM25/code policy retrieval, and an append-only analyst audit queue inside one lightweight containerized platform.",
        problem="Analysts often reconcile coding rules, policy effective dates, and claim histories across fragmented tools. VeriNexxa AI emphasizes evidence-linked findings and explicit human review rather than opaque automated denials.",
        architecture=[
            "Integer-keyed claims engine supporting atomic rule reloads and historical replay.",
            "Cross-claim detector for exact/near duplicates, split-billing indicators, and rolling frequency spikes.",
            "Temporal policy retrieval with effective-date scoping, quotation verification, conflict detection, and explicit abstention.",
            "Multilingual UI (EN, HI, MR, ES), light/dark themes, and SQLite WAL persistence in a 512 MiB Docker container.",
        ],
        results_html="""<ul>
          <li><strong>71 automated tests passed</strong> · <strong>84% statement coverage</strong></li>
          <li><strong>Audit queue P95 latency:</strong> 28.4 ms</li>
          <li><strong>Peak memory footprint:</strong> 191.4 MiB inside 512 MiB container</li>
        </ul>""",
        limitation="Built strictly for human review — never automated claim denial. All findings are investigation indicators generated from synthetic and public-use demonstration data, not proof of fraud.",
        tech=["Python", "pandas", "NumPy", "Pydantic", "SQLite WAL", "Docker", "JavaScript"],
        gallery=[
            ("workspace-dark.png", "VeriNexxa AI dark mode workspace"),
            ("workspace-overview.png", "Unified analyst overview interface"),
            ("architecture.png", "Deterministic-first system architecture diagram"),
            ("cover-raw.png", "VeriNexxa AI product demo thumbnail"),
        ],
        extra_section="""<section class="band" style="border-bottom:1px solid var(--line)">
          <p class="band-eyebrow">Interactive Preview</p>
          <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Workspace &amp; <em>Architecture.</em></h2>
          <div class="lang-tabs" style="margin-top:1.1rem">
            <button type="button" class="lang-tab is-active" data-img="../assets/projects/verinexxa-ai/workspace-dark.png">Dark Workspace</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/verinexxa-ai/workspace-overview.png">Overview</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/verinexxa-ai/architecture.png">Architecture</button>
          </div>
          <div class="case-cover" style="margin-top:0.5rem"><img id="vn-preview" src="../assets/projects/verinexxa-ai/workspace-dark.png" alt="VeriNexxa AI view" /></div>
        </section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('vn-preview').src=t.dataset.img;}));""",
    ),
    page_shell(
        slug="ai-restoration-studio",
        title="AI Restoration Studio",
        accent="#B8C4D0",
        category="Scientific Imaging · Denoising & Super-Resolution",
        lead="Two-stage grayscale microscopy and semiconductor image restoration pipeline combining Restormer denoising with EDSR 2× super-resolution, nine benchmarked architectures, and a PyQt6 desktop app.",
        role="Researcher & Developer",
        status="Research Platform",
        repo_url="https://github.com/Omkadam01/AI-Restoration-Studio",
        live_url=None,
        extra_links=[
            ("Dataset Audit", "https://github.com/Omkadam01/AI-Restoration-Studio/blob/main/Dataset/Report/README.md"),
        ],
        overview="AI Restoration Studio restores degraded grayscale SEM/microscopy images at native resolution before performing 2× super-resolution, using tiled overlap inference to avoid memory spikes on large inputs.",
        problem="Optical distortion, contrast loss, and acquisition noise obscure fine edges in semiconductor and microscopy imaging. Learned restoration demands careful multi-family benchmarking and transparency about potential artifacts.",
        architecture=[
            "Fixed Restormer → EDSR ×2 deployment pipeline with CLI modes (denoise, sr, full) and PyQt6 GUI.",
            "Benchmarks 9 architectures across CNN, attention, GAN, and transformer families (Restormer, EDSR, MIRNet-v2, MPRNet, NAFNet, SRCNN, RCAN, ESRGAN, SwinIR).",
            "Source-level paired split of 4,158 images: 2,910 train / 831 val / 417 test.",
        ],
        results_html="""<ul>
          <li><strong>Dataset scale:</strong> 4,158 paired source images documented with full audit report</li>
          <li><strong>Deliverables:</strong> 34-page technical report, checkpoints, reproducible notebooks, and desktop app</li>
        </ul>""",
        limitation="Research tool for microscopy and semiconductor inspection. Learned restoration models can suppress faint genuine features or synthesize plausible-looking artifacts; outputs must be interpreted cautiously.",
        tech=["Python", "PyTorch", "Restormer", "EDSR", "PyQt6", "CUDA"],
        gallery=[
            ("sample-triplet.png", "Real Restormer test output: Input · Prediction · Ground Truth (HR)"),
            ("restormer-curves.png", "Restormer training loss and learning-rate curves"),
            ("edsr-curves.png", "EDSR 2× super-resolution training curves"),
        ],
        extra_section="""<section class="band" style="border-bottom:1px solid var(--line)">
          <p class="band-eyebrow">Authentic Comparison</p>
          <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Before &amp; After <em>Restoration Slider.</em></h2>
          <p class="band-intro">Drag the handle to compare the real degraded SEM input against Restormer’s actual restored output cropped directly from <code>Outputs/Output_Imgs/Test_Outputs/Restormer_test_comparison.png</code>.</p>
          <div class="ba-wrap" id="ba-wrap">
            <img src="../assets/projects/ai-restoration-studio/sample-input.png" alt="Degraded SEM input image" />
            <img id="ba-after" class="ba-after" src="../assets/projects/ai-restoration-studio/sample-restored.png" alt="Restormer restored SEM output" />
            <div id="ba-divider" class="ba-divider"></div>
            <span class="ba-tag ba-tag-left">DEGRADED INPUT</span>
            <span class="ba-tag ba-tag-right">RESTORMER OUTPUT</span>
          </div>
          <label for="ba-range" class="sr-only">Slide to compare degraded input and Restormer restored output</label>
          <input id="ba-range" class="ba-range" type="range" min="0" max="100" value="50" />
        </section>""",
        extra_js="""const rng=document.getElementById('ba-range'),aft=document.getElementById('ba-after'),div=document.getElementById('ba-divider');
rng.addEventListener('input',()=>{const v=rng.value;aft.style.clipPath=`inset(0 0 0 ${v}%)`;div.style.left=`${v}%`;});""",
    ),
    page_shell(
        slug="fasalbima-sathi",
        title="FasalBima Sathi",
        accent="#9CC27E",
        category="Multilingual Agentic AI · Public Guidance",
        lead="Independent, source-grounded Pradhan Mantri Fasal Bima Yojana (PMFBY) crop insurance assistant in English, Marathi, and Hindi with deterministic Decimal premium estimates and offline claim checklists.",
        role="Creator & Sole Developer",
        status="Release v1.0.0 · Live",
        repo_url="https://github.com/Omkadam01/FasalBima-Sathi",
        live_url="https://fasalbima-sathi.onrender.com/",
        extra_links=[
            ("Technical Report", "https://github.com/Omkadam01/FasalBima-Sathi/blob/main/docs/TECHNICAL_REPORT.md"),
            ("Demo Video", "https://github.com/Omkadam01/FasalBima-Sathi/blob/main/docs/demo.mp4"),
        ],
        overview="FasalBima Sathi helps Indian farmers navigate official PMFBY guidelines in their preferred language, calculate statutory maximum premiums with mandatory human confirmation, and prepare printable offline claim packets.",
        problem="LLMs frequently hallucinate policy terms or perform unreliable arithmetic on insurance premiums. FasalBima Sathi isolates math inside pure-Python Decimal tools and anchors answers directly to cited official PDF pages.",
        architecture=[
            "LangGraph agent with Chroma top-5 retrieval, clickable PDF citations, and native interrupt-based human approval.",
            "Pure-Python Decimal premium estimator (Kharif 2%, Rabi 1.5%, commercial 5%) with ha/acre unit isolation.",
            "IST 72-hour reporting deadline clock, Maharashtra 7/12 & 8A guidance, printable offline HTML packet, and optional Web Speech input.",
        ],
        results_html="""<ul>
          <li><strong>Languages:</strong> English, Marathi, and Hindi with source-freshness indicators</li>
          <li><strong>Safeguards:</strong> Per-client rate limiting, prompt-injection &amp; output-leakage checks, bounded LRU cache</li>
        </ul>""",
        limitation="Independent guidance tool — not a government portal or insurer service. Does not buy policies, check personal claim status, or submit claims.",
        tech=["Python", "FastAPI", "LangGraph", "Chroma", "Streamlit", "Groq", "Gemini", "Docker"],
        gallery=[
            ("ui-english.jpg", "English interface with source-grounded citations"),
            ("ui-marathi.jpg", "Marathi language interface"),
            ("ui-premium.jpg", "Deterministic premium estimator view"),
        ],
        extra_section="""<section class="band" style="border-bottom:1px solid var(--line)">
          <p class="band-eyebrow">Interactive Preview</p>
          <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Multilingual <em>Interface.</em></h2>
          <div class="lang-tabs" role="tablist" aria-label="Interface language preview" style="margin-top:1.25rem">
            <button type="button" class="lang-tab is-active" data-img="../assets/projects/fasalbima-sathi/ui-english.jpg">English</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/fasalbima-sathi/ui-marathi.jpg">Marathi (मराठी)</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/fasalbima-sathi/ui-premium.jpg">Premium Estimator</button>
          </div>
          <div class="case-cover" style="margin-top:0.75rem"><img id="fb-preview" src="../assets/projects/fasalbima-sathi/ui-english.jpg" alt="FasalBima Sathi interface preview" /></div>
        </section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>{t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('fb-preview').src=t.dataset.img;});});""",
    ),
    page_shell(
        slug="hyperluma",
        title="HYPERLUMA",
        accent="#A799D4",
        category="Spectral Imaging · SMART Lab Collaboration",
        lead="Collaborative ophthalmic research prototype combining hyperspectral imaging, soft-voting vision ensembles, Grad-CAM explainability, and dual Windows/Raspberry Pi deployment.",
        role="SMART Lab Collaborator (Fork preserved with attribution)",
        status="Collaborative Research Prototype",
        repo_url="https://github.com/Omkadam01/Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection",
        live_url=None,
        extra_links=[],
        overview="HYPERLUMA integrates retinal fundus classification across six categories (AMD, Cataract, Dementia markers, Diabetic Retinopathy, Glaucoma, Normal) with HSI datacube ingestion, interactive ROI extraction, and wavelength reflectance plotting.",
        problem="Single-modality RGB screening misses subtle spectral reflectance cues. HYPERLUMA explores pairing ensemble vision backbones with spectral signature curves on portable desktop and Raspberry Pi hardware.",
        architecture=[
            "Soft-voting ensembles across Swin Transformer, EfficientNetV2-S, ResNeXt-50, FNet, and Perceiver IO.",
            "HSI cube ingestion (.mat, .npy, ENVI raw) with interactive rectangle/circle ROI spectral signature plotting.",
            "Grad-CAM heatmap overlay plus Windows desktop and Raspberry Pi OS deployment launchers.",
        ],
        results_html="""<ul>
          <li><strong>Diagnostic categories:</strong> 6 retinal fundus classes</li>
          <li><strong>Deployment targets:</strong> Windows desktop &amp; Raspberry Pi 4/5 portable edge setup</li>
          <li><strong>Attribution:</strong> Collaborative SMART Lab repository preserved transparently as a fork.</li>
        </ul>""",
        limitation="Research prototype developed within SMART Lab — not a clinically certified ophthalmic diagnostic device. Collaborative fork preserved with attribution.",
        tech=["Python", "PyTorch", "Swin", "EfficientNetV2", "Grad-CAM", "PyQt", "Raspberry Pi"],
        gallery=[
            ("screen-1.png", "HYPERLUMA desktop UI: fundus ROI, Grad-CAM overlay & spectral curve (400–750 nm)"),
            ("screen-2.png", "Additional desktop diagnostic screen capture"),
            ("screen-3.png", "Additional hyperspectral analysis view"),
        ],
        extra_section="""<section class="band" style="border-bottom:1px solid var(--line)">
          <p class="band-eyebrow">Interactive Preview</p>
          <h2 class="band-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Desktop <em>Captures.</em></h2>
          <div class="lang-tabs" style="margin-top:1.1rem">
            <button type="button" class="lang-tab is-active" data-img="../assets/projects/hyperluma/screen-1.png">ROI + Grad-CAM + Spectrum</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/hyperluma/screen-2.png">Screen 2</button>
            <button type="button" class="lang-tab" data-img="../assets/projects/hyperluma/screen-3.png">Screen 3</button>
          </div>
          <div class="case-cover" style="margin-top:0.5rem"><img id="hl-preview" src="../assets/projects/hyperluma/screen-1.png" alt="HYPERLUMA desktop capture" /></div>
        </section>""",
        extra_js="""document.querySelectorAll('.lang-tab').forEach(t=>t.addEventListener('click',()=>{document.querySelectorAll('.lang-tab').forEach(x=>x.classList.remove('is-active'));t.classList.add('is-active');document.getElementById('hl-preview').src=t.dataset.img;}));""",
    ),
]

for p_html in PAGES:
    # extract slug from meta title quickly via mapping
    pass

slugs = ["maintenx-ai", "documind-ai", "gi-vision-xai", "verinexxa-ai", "ai-restoration-studio", "fasalbima-sathi", "hyperluma"]
for slug, content in zip(slugs, PAGES):
    path = OUT / f"{slug}.html"
    path.write_text(content, encoding="utf-8")
    print(f"Generated projects/{slug}.html ({len(content):,} bytes)")
