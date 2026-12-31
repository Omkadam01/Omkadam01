"""Build data/projects.json and data/activity.json from fetched GitHub data."""
import json
import pathlib
from collections import Counter

SCRATCH = pathlib.Path(r"C:\Users\Admin\.gemini\antigravity\brain\b7f7d1f7-04fd-4170-af80-0e004ae5cf8f\scratch")
REPO = pathlib.Path(r"c:\Users\Admin\Documents\Codex\2026-12-23\new-chat\outputs\Omkadam01")

# Curated research metadata keyed by exact GitHub repository name
CURATED = {
    "MaintenX-AI": {
        "title": "MaintenX AI",
        "domain": "industrial-mlops",
        "secondaryDomains": ["trustworthy-xai", "applied-ml"],
        "tier": "flagship",
        "type": "Platform & MLOps",
        "short": "Industrial predictive maintenance & RUL forecasting platform with conformal uncertainty, drift monitoring, SHAP explainability, and MLflow/DVC pipelines.",
        "highlights": [
            "Historical capped FD001 test RMSE of 15.83 (17.07 uncapped) for served XGBoost champion; offline GRU research leader at 14.08 (cap 125).",
            "18.52× local vectorized NumPy pipeline speedup (272.56 ms → 14.71 ms); 31.70 ms median HTTP inference latency.",
            "Split-conformal 90% uncertainty intervals (±31.53 cyc XGBoost), XGBClassifier failure risk (ROC-AUC 0.988), and KS/PSI drift monitoring."
        ],
        "limitation": "Trained on simulated NASA C-MAPSS FD001 turbofan degradation data; not a certified industrial control system. Official FD001 test metrics are historical benchmark comparisons, not a blind holdout.",
        "tech": ["Python", "XGBoost", "FastAPI", "React", "TypeScript", "MLflow", "DVC", "SHAP", "Docker"],
        "liveUrl": "https://maintenx-ai.onrender.com/",
        "videoUrl": "https://github.com/Omkadam01/MaintenX-AI/releases/download/v2.1.0/MaintenX-AI-Cinematic-Demo.mp4",
        "reportUrl": "https://github.com/Omkadam01/MaintenX-AI/blob/main/docs/MaintenX-AI-Technical-Report.pdf",
        "release": "v2.1.0",
        "imageUrl": "https://raw.githubusercontent.com/Omkadam01/MaintenX-AI/main/docs/demo/MaintenX-AI-Thumbnail.png",
        "metricBadge": "FD001 RMSE 15.83 · 18.52× speedup",
        "related": ["VeriNexxa-AI", "credit-risk-prediction", "customer-churn-prediction"]
    },
    "GI-Vision-XAI": {
        "title": "GI-Vision XAI",
        "domain": "vision-healthcare",
        "secondaryDomains": ["trustworthy-xai"],
        "tier": "flagship",
        "type": "Research Prototype",
        "short": "Explainable four-class gastrointestinal endoscopy image classification using ResNet-18, Grad-CAM influence maps, and a standalone PySide6 desktop app.",
        "highlights": [
            "97.06% accuracy, 96.98% macro F1, 99.03% macro specificity, and 99.87% macro OVR AUC on a 1,805-image duplicate-grouped test split.",
            "Leakage-aware grouped split across 6,000 balanced images (2,391 train / 1,804 val / 1,805 test).",
            "Standalone Windows desktop application with probability bars, Grad-CAM overlay, and PDF/JSON export."
        ],
        "limitation": "Image-level duplicate-grouped research evaluation only — not patient-level, external, or clinical validation. Grad-CAM highlights model-influence regions, not clinical lesion localization.",
        "tech": ["Python", "PyTorch", "ResNet-18", "Grad-CAM", "PySide6"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": None,
        "release": None,
        "imageUrl": None,
        "metricBadge": "97.06% Acc · 96.98% Macro F1",
        "related": ["Gastro-vision", "Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection", "LeafLens-XAI-Portable-Plant-Disease-Detector"]
    },
    "VeriNexxa-AI": {
        "title": "VeriNexxa AI",
        "domain": "applied-ml",
        "secondaryDomains": ["generative-agentic", "trustworthy-xai"],
        "tier": "flagship",
        "type": "Enterprise Platform",
        "short": "Explainable, human-in-the-loop healthcare payment integrity workspace for claims edits, cross-claim pattern detection, and temporal policy intelligence.",
        "highlights": [
            "71 tests passed with 84% statement coverage, 28.4 ms audit queue P95 latency, and 191.4 MiB peak memory in a 512 MiB Docker container.",
            "Quarter-aware PTP/MUE rule evaluation, hybrid BM25/code policy retrieval with source citation checks, and MS-DRG peer benchmarking.",
            "Multilingual UI (EN, HI, MR, ES), read-only public demo mode, and append-only analyst audit history."
        ],
        "limitation": "Built for human review, not automated claim denial. Findings are investigation indicators on synthetic/public-use demo data, not proof of fraud.",
        "tech": ["Python", "pandas", "NumPy", "Pydantic", "SQLite WAL", "Docker", "JavaScript"],
        "liveUrl": "https://verinexxa-ai.onrender.com/",
        "videoUrl": "https://github.com/Omkadam01/VeriNexxa-AI/releases/download/v1.0.0/VeriNexxa-AI-v1.0.0-Demo.mp4",
        "reportUrl": "https://github.com/Omkadam01/VeriNexxa-AI/blob/main/docs/ARCHITECTURE.md",
        "release": "v1.0.0",
        "imageUrl": "https://raw.githubusercontent.com/Omkadam01/VeriNexxa-AI/main/docs/demo-thumbnail.png",
        "metricBadge": "71 tests · 28.4 ms P95 · 4 langs",
        "related": ["MaintenX-AI", "FasalBima-Sathi", "DocuMind-AI"]
    },
    "AI-Restoration-Studio": {
        "title": "AI Restoration Studio",
        "domain": "vision-healthcare",
        "secondaryDomains": ["spectral-imaging"],
        "tier": "flagship",
        "type": "Research & Desktop App",
        "short": "Two-stage grayscale microscopy and semiconductor image restoration pipeline (Restormer → EDSR ×2) with 9 model benchmarks and a PyQt6 desktop app.",
        "highlights": [
            "Dual-task dataset documentation: 4,158 paired source images (2,910 train / 831 val / 417 test) for denoising and 2× super-resolution.",
            "Benchmarks 9 architectures across CNN, attention, GAN, and transformer families (Restormer, EDSR, MIRNet-v2, MPRNet, NAFNet, SRCNN, RCAN, ESRGAN, SwinIR).",
            "Tiled overlap inference to control memory on large microscopy images plus CLI & 34-page technical report."
        ],
        "limitation": "Research tool for SEM/microscopy imagery; learned restoration models can suppress faint real features or introduce plausible-looking artifacts.",
        "tech": ["Python", "PyTorch", "Restormer", "EDSR", "PyQt6", "CUDA"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": "https://github.com/Omkadam01/AI-Restoration-Studio/blob/main/Dataset/Report/README.md",
        "release": None,
        "imageUrl": None,
        "metricBadge": "9 models · 4,158 paired SEM imgs",
        "related": ["Spectrum-Aided-Vision-Enhancer", "Axovrim-Toolkit-Inspector", "GI-Vision-XAI"]
    },
    "Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection": {
        "title": "HYPERLUMA",
        "domain": "spectral-imaging",
        "secondaryDomains": ["vision-healthcare", "trustworthy-xai"],
        "tier": "flagship",
        "type": "Collaborative Prototype",
        "short": "SMART Lab collaborative prototype combining hyperspectral imaging, soft-voting vision ensembles, and Grad-CAM for retinal fundus research.",
        "highlights": [
            "Supports 6 retinal fundus categories (AMD, Cataract, Dementia markers, Diabetes/DR, Glaucoma, Normal) using Swin, EfficientNetV2-S, ResNeXt-50, FNet, and Perceiver IO ensembles.",
            "HSI cube ingestion (.mat, .npy, ENVI), interactive ROI extraction, and wavelength reflectance curve plotting.",
            "Packaged for both Windows desktop and Raspberry Pi portable camera setups."
        ],
        "limitation": "Research prototype developed within SMART Lab; not a clinically certified ophthalmic diagnostic device. Collaborative fork preserved with attribution.",
        "tech": ["Python", "PyTorch", "Swin", "EfficientNetV2", "Grad-CAM", "PyQt", "Raspberry Pi"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": None,
        "release": None,
        "imageUrl": None,
        "metricBadge": "6 classes · HSI + XAI · Win/Pi",
        "related": ["GI-Vision-XAI", "Spectrum-Aided-Vision-Enhancer", "Low-Cost-Hyperspectral-Imager"]
    },
    "FasalBima-Sathi": {
        "title": "FasalBima Sathi",
        "domain": "generative-agentic",
        "secondaryDomains": ["applied-ml"],
        "tier": "flagship",
        "type": "Live Web Application",
        "short": "Source-grounded PMFBY crop insurance assistant in English, Marathi, and Hindi with deterministic Decimal estimates and offline claim checklists.",
        "highlights": [
            "LangGraph agent with Chroma top-5 retrieval, PDF page citations, human-in-the-loop approval via native interrupts, and Groq/Gemini fallback.",
            "Pure-Python Decimal premium estimator enforcing statutory caps (Kharif 2%, Rabi 1.5%, commercial 5%) and unit isolation (ha/acre).",
            "IST 72-hour reporting deadline clock, Maharashtra 7/12 & 8A guidance, printable offline HTML packet, and optional voice input."
        ],
        "limitation": "Independent guidance tool — not a government portal or insurer service. Does not buy policies or submit claims.",
        "tech": ["Python", "FastAPI", "LangGraph", "Chroma", "Streamlit", "Groq", "Gemini", "Docker"],
        "liveUrl": "https://fasalbima-sathi.onrender.com/",
        "videoUrl": "https://github.com/Omkadam01/FasalBima-Sathi/blob/main/docs/demo.mp4",
        "reportUrl": "https://github.com/Omkadam01/FasalBima-Sathi/blob/main/docs/TECHNICAL_REPORT.md",
        "release": "v1.0.0",
        "imageUrl": "https://raw.githubusercontent.com/Omkadam01/FasalBima-Sathi/main/docs/images/day11-english.jpg",
        "metricBadge": "EN/MR/HI · RAG + Decimal HITL",
        "related": ["DocuMind-AI", "VeriNexxa-AI", "LeafLens-XAI-Portable-Plant-Disease-Detector"]
    },
    "DocuMind-AI": {
        "title": "DocuMind AI",
        "domain": "generative-agentic",
        "secondaryDomains": ["applied-ml"],
        "tier": "flagship",
        "type": "Full-Stack AI App",
        "short": "An evidence-grounded document workspace with multi-format uploads, hybrid BM25 and TF-IDF retrieval, live GPT-OSS answers, interactive page citations, Research and Study Studios, and artifact exports.",
        "highlights": ["BM25 and TF-IDF cosine retrieval combined with Reciprocal Rank Fusion for multi-document workspaces.", "GPT-OSS 120B on Groq with a configurable GPT-OSS 20B fallback and visible answer streaming.", "Vercel hosts the React and Vite frontend. Render Free hosts the FastAPI backend."],
        "limitation": "Render Free can cold start after inactivity. Temporary storage can reset demo accounts, documents, sessions, and artifacts.",
        "tech": ["React 18", "Vite 5", "FastAPI", "BM25 + TF-IDF", "RRF", "SSE", "Groq GPT-OSS", "SQLite WAL", "Render", "Vercel"],
        "liveUrl": "https://documind-ai-beige.vercel.app",
        "videoUrl": "https://drive.google.com/file/d/1BVhkdhrlCVOmGRUUUyOOHXGTVyvonMZ6/view",
        "reportUrl": "https://github.com/Omkadam01/DocuMind-AI/releases/download/v3.0.0/DocuMind_AI_v3.0_Technical_Report.pdf",
        "release": "v3.0.0",
        "imageUrl": None,
        "metricBadge": "v3.0.0 · GPT-OSS · Live SSE",
        "related": ["FasalBima-Sathi", "VeriNexxa-AI"]
    },
    "cnn-adversarial-robustness-analysis": {
        "title": "CNN Adversarial Robustness",
        "domain": "trustworthy-xai",
        "secondaryDomains": ["vision-healthcare"],
        "tier": "featured",
        "type": "AI Safety Research",
        "short": "Empirical evaluation of CIFAR-10 CNN robustness under FGSM and PGD-20 perturbations, paired with adversarial training defense.",
        "highlights": [
            "Standard CNN: ~85% clean accuracy drops to ~45% under FGSM and ~20% under PGD-20 (ε=0.03).",
            "Adversarial training recovers robustness to ~65% (FGSM) and ~55% (PGD-20) at ~75% clean accuracy.",
            "Modular PyTorch scripts + self-contained Colab notebook."
        ],
        "limitation": "Evaluated on CIFAR-10 with standard perturbation budgets (ε=0.03).",
        "tech": ["Python", "PyTorch", "CIFAR-10", "FGSM", "PGD", "Jupyter"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": None,
        "release": None,
        "imageUrl": None,
        "metricBadge": "PGD-20: ~20% → ~55% defended",
        "related": ["backdoor-attacks-neural-networks", "GI-Vision-XAI"]
    },
    "backdoor-attacks-neural-networks": {
        "title": "Neural Network Backdoor Research",
        "domain": "trustworthy-xai",
        "secondaryDomains": [],
        "tier": "featured",
        "type": "AI Safety Research",
        "short": "Trigger-based data poisoning study demonstrating how a 4×4 px trigger embeds a stealthy backdoor in a CIFAR-10 classifier.",
        "highlights": [
            "At 10% poison rate, achieves ~93% clean accuracy alongside 95%+ attack success rate on triggered inputs.",
            "Illustrates why clean test accuracy alone fails to detect poisoned models."
        ],
        "limitation": "Educational AI-safety demonstration on CIFAR-10; includes ethical notice and defense analysis.",
        "tech": ["Python", "PyTorch", "CIFAR-10", "AI Security", "Jupyter"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": None,
        "release": None,
        "imageUrl": None,
        "metricBadge": "93% clean · 95%+ trigger ASR",
        "related": ["cnn-adversarial-robustness-analysis"]
    },
    "Axovrim-Toolkit-Inspector": {
        "title": "AXOVRIM Toolkit Inspector",
        "domain": "industrial-mlops",
        "secondaryDomains": ["vision-healthcare", "spectral-imaging"],
        "tier": "featured",
        "type": "Collaborative Prototype",
        "short": "Desktop and Raspberry Pi 5 industrial toolkit inspection combining YOLO instance segmentation and RealSense RGB-D metrology.",
        "highlights": [
            "Verifies tool counts and estimates socket outer diameters against editable Excel reference sheets.",
            "Traceable operator workflow with PASS/REVIEW/FAIL dispositions and PDF/JSON batch reports."
        ],
        "limitation": "Collaborative fork preserved with attribution. Inspection aid requiring camera calibration verification before production use.",
        "tech": ["Python", "YOLO", "RealSense RGB-D", "PyQt5", "Raspberry Pi 5"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": None,
        "release": None,
        "imageUrl": None,
        "metricBadge": "YOLO Seg + RGB-D Metrology",
        "related": ["MaintenX-AI", "Counterfeit-Hologram-Detector", "CepaMetric-Onion-Quality-Assessment"]
    },
    "LeafLens-XAI-Portable-Plant-Disease-Detector": {
        "title": "LeafLens XAI",
        "domain": "vision-healthcare",
        "secondaryDomains": ["trustworthy-xai", "spectral-imaging"],
        "tier": "featured",
        "type": "Collaborative Prototype",
        "short": "Explainable grape & tomato leaf disease screening with EfficientNet-B0, Grad-CAM, RGB-derived spectral curves (380–780 nm), and EN/HI/MR guidance.",
        "highlights": [
            "Integrates classification, Grad-CAM heatmaps, and estimated 401-channel spectral bands in one PySide6 desktop app.",
            "Includes Excel reporting, ROI gain analysis, webcam capture, and Raspberry Pi support."
        ],
        "limitation": "Collaborative repository; reconstructed spectra are RGB estimates rather than direct hyperspectral sensor readings.",
        "tech": ["Python", "EfficientNet-B0", "Grad-CAM", "PySide6", "Raspberry Pi"],
        "liveUrl": None,
        "videoUrl": None,
        "reportUrl": None,
        "release": None,
        "imageUrl": None,
        "metricBadge": "XAI + 401-band RGB-Spectral",
        "related": ["Plant-Disease-AI", "GI-Vision-XAI", "FasalBima-Sathi"]
    },
    "Plant-Disease-AI": {
        "title": "Plant Disease AI",
        "domain": "vision-healthcare",
        "secondaryDomains": ["trustworthy-xai"],
        "tier": "catalog",
        "type": "Desktop Application",
        "short": "PySide6 desktop application for grape and tomato leaf disease detection using EfficientNet-B0, Grad-CAM, camera capture, and multilingual guidance.",
        "highlights": ["Trained models, evaluation results, and reusable preprocessing/inference code."],
        "limitation": "Decision-support prototype for controlled leaf imagery.",
        "tech": ["Python", "PyTorch", "EfficientNet-B0", "Grad-CAM", "PySide6"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "EfficientNet-B0 · Grad-CAM",
        "related": ["LeafLens-XAI-Portable-Plant-Disease-Detector", "CepaMetric-Onion-Quality-Assessment"]
    },
    "Gastro-vision": {
        "title": "Gastro-Vision",
        "domain": "vision-healthcare",
        "secondaryDomains": [],
        "tier": "catalog",
        "type": "Collaborative Prototype",
        "short": "Collaborative research prototype for gastrointestinal endoscopy image analysis.",
        "highlights": ["Companion research repository to GI-Vision XAI."],
        "limitation": "Research prototype; fork preserved for collaboration transparency.",
        "tech": ["Python", "Computer Vision"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "GI Research",
        "related": ["GI-Vision-XAI"]
    },
    "deepfake-prediction": {
        "title": "Deepfake Prediction",
        "domain": "trustworthy-xai",
        "secondaryDomains": ["vision-healthcare"],
        "tier": "catalog",
        "type": "Hackathon Solution",
        "short": "Team Cadre's Synergy'25 Hackathon solution for deepfake detection with model code and prediction outputs.",
        "highlights": ["Competitive ML submission for Synergy'25 Deepfake ML Detection Challenge."],
        "limitation": "Hackathon benchmark solution.",
        "tech": ["Python", "Deep Learning"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "Synergy'25 Hackathon",
        "related": ["cnn-adversarial-robustness-analysis"]
    },
    "CepaMetric-Onion-Quality-Assessment": {
        "title": "CepaMetric",
        "domain": "vision-healthcare",
        "secondaryDomains": ["industrial-mlops"],
        "tier": "catalog",
        "type": "Collaborative Prototype",
        "short": "Computer vision onion quality inspection system developed as a collaborative agricultural AI project.",
        "highlights": ["Automated agricultural grading and defect assessment prototype."],
        "limitation": "Collaborative fork preserved with attribution.",
        "tech": ["Python", "Computer Vision"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "Agri-Vision Inspection",
        "related": ["LeafLens-XAI-Portable-Plant-Disease-Detector", "Plant-Disease-AI"]
    },
    "Spectrum-Aided-Vision-Enhancer": {
        "title": "Spectrum-Aided Vision Enhancer",
        "domain": "spectral-imaging",
        "secondaryDomains": ["vision-healthcare"],
        "tier": "featured",
        "type": "Collaborative Toolkit",
        "short": "Applications, source code, documentation, and curated models for processing and visualizing multispectral and hyperspectral imagery.",
        "highlights": ["End-to-end spectral enhancement toolkit supporting downstream vision models."],
        "limitation": "Collaborative fork preserved with attribution.",
        "tech": ["Python", "Spectral Imaging", "Computer Vision"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "Multispectral / HSI Suite",
        "related": ["Hyperspectral-Analysis-System", "Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection"]
    },
    "Hyperspectral-Analysis-System": {
        "title": "Hyperspectral Analysis System",
        "domain": "spectral-imaging",
        "secondaryDomains": [],
        "tier": "catalog",
        "type": "Collaborative Toolkit",
        "short": "Desktop application and project materials for exploring and analyzing hyperspectral image cubes.",
        "highlights": ["Interactive wavelength inspection and cube exploration workflows."],
        "limitation": "Collaborative fork preserved with attribution.",
        "tech": ["Python", "Hyperspectral Imaging"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "HSI Desktop",
        "related": ["Spectrum-Aided-Vision-Enhancer", "Low-Cost-Hyperspectral-Imager"]
    },
    "Low-Cost-Hyperspectral-Imager": {
        "title": "Low-Cost Hyperspectral Imager",
        "domain": "spectral-imaging",
        "secondaryDomains": ["industrial-mlops"],
        "tier": "catalog",
        "type": "Collaborative Hardware/Software",
        "short": "Prototype exploring accessible, lower-cost hyperspectral image acquisition workflows.",
        "highlights": ["Bridges optical hardware experimentation and computational spectral imaging."],
        "limitation": "Collaborative fork; prototype instrumentation.",
        "tech": ["Optics", "Spectral Imaging", "Python"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "Optical Prototype",
        "related": ["Hyperspectral-Analysis-System", "Hyperluma-Portable-Hyperspectrum-Based-Diabetic-Retinopathy-Detection"]
    },
    "Counterfeit-Hologram-Detector": {
        "title": "Counterfeit Hologram Detector",
        "domain": "spectral-imaging",
        "secondaryDomains": ["vision-healthcare"],
        "tier": "catalog",
        "type": "Collaborative Prototype",
        "short": "Camera-based hologram authenticity analysis combining spectral reconstruction and template matching.",
        "highlights": ["Applies spectral signatures to security and anti-counterfeit inspection."],
        "limitation": "Collaborative fork preserved with attribution.",
        "tech": ["Python", "Spectral Reconstruction", "Template Matching"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "Spectral Auth",
        "related": ["Spectrum-Aided-Vision-Enhancer", "Axovrim-Toolkit-Inspector"]
    },
    "uplift-modeling-marketing-campaign": {
        "title": "Uplift Modeling",
        "domain": "applied-ml",
        "secondaryDomains": ["data-analytics"],
        "tier": "featured",
        "type": "Causal ML Study",
        "short": "Causal machine learning project comparing T-Learner and S-Learner uplift models with Qini evaluation to optimize campaign targeting.",
        "highlights": ["Estimates incremental treatment effect rather than raw propensity alone."],
        "limitation": "Offline observational/benchmark dataset evaluation.",
        "tech": ["Python", "Scikit-learn", "Causal ML", "Jupyter"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "T/S-Learner · Qini Eval",
        "related": ["customer-churn-prediction", "credit-risk-prediction"]
    },
    "customer-churn-prediction": {
        "title": "Customer Churn Prediction",
        "domain": "applied-ml",
        "secondaryDomains": ["trustworthy-xai"],
        "tier": "catalog",
        "type": "Applied ML",
        "short": "End-to-end telecom churn prediction using XGBoost with SHAP-based explainability and retention strategy framing.",
        "highlights": ["Connects feature attributions directly to actionable retention levers."],
        "limitation": "Public benchmark dataset study.",
        "tech": ["Python", "XGBoost", "SHAP", "Jupyter"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "XGBoost + SHAP",
        "related": ["credit-risk-prediction", "uplift-modeling-marketing-campaign"]
    },
    "credit-risk-prediction": {
        "title": "Credit Risk Prediction",
        "domain": "applied-ml",
        "secondaryDomains": ["trustworthy-xai"],
        "tier": "catalog",
        "type": "Applied ML",
        "short": "End-to-end loan default risk modeling using XGBoost and SHAP interpretability.",
        "highlights": ["Supervised risk modeling with transparent feature-level explanations."],
        "limitation": "Public benchmark dataset study; not a production lending model.",
        "tech": ["Python", "XGBoost", "SHAP", "Jupyter"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "XGBoost + SHAP",
        "related": ["customer-churn-prediction", "MaintenX-AI"]
    },
    "customer-segmentation-project": {
        "title": "Customer Segmentation",
        "domain": "data-analytics",
        "secondaryDomains": ["applied-ml"],
        "tier": "catalog",
        "type": "Analytics & Interactive HTML",
        "short": "RFM + K-Means customer segmentation with Python, Scikit-learn, SQL, and an interactive GitHub Pages report.",
        "highlights": ["Published interactive web report for exploring segment profiles."],
        "limitation": "Exploratory analytics on sample retail data.",
        "tech": ["Python", "Scikit-learn", "SQL", "HTML"],
        "liveUrl": "https://omkadam01.github.io/customer-segmentation-project/",
        "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "RFM + K-Means · Live",
        "related": ["ecommerce-analysis-project", "sales-dashboard-project"]
    },
    "sales-dashboard-project": {
        "title": "Sales Dashboard",
        "domain": "data-analytics",
        "secondaryDomains": [],
        "tier": "catalog",
        "type": "Analytics Dashboard",
        "short": "End-to-end business sales analytics built with Python, SQL, Excel, and an interactive GitHub Pages dashboard.",
        "highlights": ["Live interactive sales metrics report hosted on GitHub Pages."],
        "limitation": "Portfolio analytics project on demonstration dataset.",
        "tech": ["Python", "SQL", "Excel", "HTML"],
        "liveUrl": "https://omkadam01.github.io/sales-dashboard-project/",
        "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "Live Dashboard",
        "related": ["ecommerce-analysis-project", "customer-segmentation-project"]
    },
    "ecommerce-analysis-project": {
        "title": "E-Commerce Analysis",
        "domain": "data-analytics",
        "secondaryDomains": [],
        "tier": "catalog",
        "type": "Analytics Report",
        "short": "Transaction, customer, and product performance analysis surfacing five business insights via Python, SQL, Excel, and HTML.",
        "highlights": ["Structured exploratory analysis paired with visual summary."],
        "limitation": "Portfolio analytics study.",
        "tech": ["Python", "SQL", "Excel", "HTML"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "5 Business Insights",
        "related": ["sales-dashboard-project", "customer-segmentation-project"]
    },
    "EV-Adoption-Analytics": {
        "title": "EV Adoption Analytics",
        "domain": "data-analytics",
        "secondaryDomains": ["applied-ml"],
        "tier": "catalog",
        "type": "Internship Portfolio",
        "short": "AICTE-supported internship collection covering electric-vehicle adoption trends, AI, Cloud, and Green Skills notebooks.",
        "highlights": ["Combines EV adoption trend exploration with weekly applied tasks and green-tech analysis."],
        "limitation": "Educational and exploratory notebook collection.",
        "tech": ["Python", "Jupyter", "Data Analytics", "Forecasting"],
        "liveUrl": None, "videoUrl": None, "reportUrl": None, "release": None, "imageUrl": None,
        "metricBadge": "AI · Cloud · Green Skills",
        "related": ["sales-dashboard-project", "uplift-modeling-marketing-campaign"]
    }
}

def main():
    raw_repos = [
        json.loads(line)
        for line in (SCRATCH / "omkadam01_repos.jsonl").read_text(encoding="utf-8-sig").splitlines()
        if line.strip()
    ]
    project_repos = [r for r in raw_repos if r["name"] != "Omkadam01"]

    projects = []
    for r in project_repos:
        name = r["name"]
        c = CURATED.get(name, {})
        projects.append({
            "id": name,
            "name": c.get("title", name),
            "repoName": name,
            "url": f"https://github.com/Omkadam01/{name}",
            "domain": c.get("domain", "applied-ml"),
            "secondaryDomains": c.get("secondaryDomains", []),
            "tier": c.get("tier", "catalog"),
            "type": c.get("type", "Repository"),
            "description": c.get("short", r.get("description") or "Public repository by Om Kadam."),
            "highlights": c.get("highlights", []),
            "limitation": c.get("limitation", ""),
            "language": r.get("language") or "Research / Multi-file",
            "tech": c.get("tech", [r["language"]] if r.get("language") else ["Research"]),
            "stars": r.get("stargazers_count", 0),
            "forks": r.get("forks_count", 0),
            "isFork": bool(r.get("fork", False)),
            "pushedAt": (r.get("pushed_at") or "")[:10],
            "createdAt": (r.get("created_at") or "")[:10],
            "liveUrl": c.get("liveUrl") or (r.get("homepage") if r.get("homepage") else None),
            "videoUrl": c.get("videoUrl"),
            "reportUrl": c.get("reportUrl"),
            "release": c.get("release"),
            "imageUrl": c.get("imageUrl"),
            "metricBadge": c.get("metricBadge"),
            "related": c.get("related", [])
        })

    # Sort: flagship first, then featured, then catalog, then by pushedAt desc
    tier_order = {"flagship": 0, "featured": 1, "catalog": 2}
    projects.sort(key=lambda p: (tier_order.get(p["tier"], 3), p["pushedAt"]), reverse=False)
    # Within same tier sort newest first
    projects.sort(key=lambda p: (tier_order.get(p["tier"], 3), -int(p["pushedAt"].replace("-", "") or "0")))

    domain_counts = Counter(p["domain"] for p in projects)
    lang_counts = Counter(r.get("language") or "Docs / Multi" for r in project_repos)

    catalog = {
        "schemaVersion": "3.0.0",
        "owner": "Omkadam01",
        "totalPublicReposIncludingProfile": len(raw_repos),
        "totalProjectRepos": len(projects),
        "originalRepos": sum(1 for p in projects if not p["isFork"]),
        "collaborativeForkRepos": sum(1 for p in projects if p["isFork"]),
        "domainCounts": dict(domain_counts),
        "languageCounts": dict(lang_counts.most_common()),
        "projects": projects
    }
    (REPO / "data" / "projects.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Build activity.json from GraphQL contribution calendar
    contrib_raw = json.loads((SCRATCH / "contributions_clean.json").read_text(encoding="utf-8"))
    cal = contrib_raw["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = []
    monthly = Counter()
    for week in cal["weeks"]:
        for day in week["contributionDays"]:
            d = day["date"]
            cnt = int(day["contributionCount"])
            days.append({"date": d, "count": cnt})
            monthly[d[:7]] += cnt

    active_days = sum(1 for d in days if d["count"] > 0)
    peak_day = max(days, key=lambda d: d["count"]) if days else {"date": "", "count": 0}
    total_stars = sum(p["stars"] for p in projects)

    activity = {
        "totalContributions": cal["totalContributions"],
        "activeDays": active_days,
        "totalDaysTracked": len(days),
        "peakDay": peak_day,
        "totalStars": total_stars,
        "monthly": [{"month": m, "count": monthly[m]} for m in sorted(monthly.keys())],
        "days": days,
        "source": "GitHub GraphQL contributionCalendar (publicly synced)",
        "followers": contrib_raw["data"]["user"]["followers"]["totalCount"],
        "following": contrib_raw["data"]["user"]["following"]["totalCount"]
    }
    (REPO / "data" / "activity.json").write_text(json.dumps(activity, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote projects.json: {len(projects)} project repos ({catalog['originalRepos']} original, {catalog['collaborativeForkRepos']} collaborative forks)")
    print(f"Domain counts: {dict(domain_counts)}")
    print(f"Wrote activity.json: {cal['totalContributions']} contributions, {active_days} active days, {total_stars} total stars")

if __name__ == "__main__":
    main()
