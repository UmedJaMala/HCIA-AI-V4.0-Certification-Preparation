# Huawei Certified ICT Associate - Artificial Intelligence (HCIA-AI V4.0)
### Complete Certification Preparation Suite · Verified Pearson VUE Recalls · 904-Question V4.0 Bank · Interactive CBT Simulator

<p align="left">
  <a href="https://e.huawei.com/en/talent/#/cert/product-details?target=qualification&badgeId=0&qualificationId=399"><img src="https://img.shields.io/badge/Certification-Huawei_HCIA--AI_V4.0-1F2937?style=flat&logo=huawei&logoColor=EF4444" alt="Certification: Huawei HCIA-AI V4.0" /></a>
  <a href="https://e.huawei.com/en/talent/"><img src="https://img.shields.io/badge/Exam_Code-H13--311_V4.0-1F2937?style=flat&logo=target&logoColor=38BDF8" alt="Exam Code: H13-311" /></a>
  <a href="./01_Official_Huawei_Materials/"><img src="https://img.shields.io/badge/Official_Courseware-473_Slides-1F2937?style=flat&logo=bookstack&logoColor=10B981" alt="Official Slides: 473 Slides" /></a>
  <a href="./02_Verified_Exam_Recalls/"><img src="https://img.shields.io/badge/Verified_Recalls-41Q_&_60Q-1F2937?style=flat&logo=gitbook&logoColor=F59E0B" alt="Verified Recalls: 41Q & 60Q" /></a>
  <a href="#simulator"><img src="https://img.shields.io/badge/Exam_Simulator-Pearson_VUE_CBT-1F2937?style=flat&logo=terminal&logoColor=10B981" alt="Exam Simulator" /></a>
  <a href="./03_Interactive_Exam_Simulator/"><img src="https://img.shields.io/badge/Question_Bank-904_V4.0_Items-1F2937?style=flat&logo=gitbook&logoColor=38BDF8" alt="Question Bank: 904 Items" /></a>
  <a href="./05_Hands_on_Labs/"><img src="https://img.shields.io/badge/GullNas_Vision-PyTorch_ResNet50-1F2937?style=flat&logo=pytorch&logoColor=EE4C2C" alt="GullNas Vision: PyTorch ResNet50" /></a>
  <a href="https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/releases"><img src="https://img.shields.io/badge/Release-v2.1_(Dec_2026)-1F2937?style=flat&logo=git&logoColor=A855F7" alt="Release: v2.1 (Dec 2026)" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-1F2937?style=flat&logo=opensourceinitiative&logoColor=94A3B8" alt="License: MIT" /></a>
</p>

<p align="left">
  <a href="#simulator"><img src="https://img.shields.io/badge/Exam_Simulator-10B981?style=flat&logo=terminal&logoColor=white" alt="Exam Simulator" /></a>
  <a href="#overview"><img src="https://img.shields.io/badge/Overview-21262D?style=flat" alt="Overview" /></a>
  <a href="#structure"><img src="https://img.shields.io/badge/Structure-21262D?style=flat" alt="Structure" /></a>
  <a href="#official"><img src="https://img.shields.io/badge/01._Official_Courseware-21262D?style=flat" alt="Official Courseware" /></a>
  <a href="#recalls"><img src="https://img.shields.io/badge/02._Verified_Recalls-21262D?style=flat" alt="Verified Recalls" /></a>
  <a href="#practice-archive"><img src="https://img.shields.io/badge/04._Question_Banks_&_Code-21262D?style=flat" alt="Question Banks & Code" /></a>
  <a href="#labs"><img src="https://img.shields.io/badge/05._Hands--on_Labs-21262D?style=flat" alt="Hands-on Labs" /></a>
  <a href="#curriculum"><img src="https://img.shields.io/badge/Curriculum_Breakdown-21262D?style=flat" alt="Curriculum Breakdown" /></a>
  <a href="#roadmap"><img src="https://img.shields.io/badge/Study_Roadmap-21262D?style=flat" alt="Study Roadmap" /></a>
  <a href="#author"><img src="https://img.shields.io/badge/Author_&_Connect-21262D?style=flat" alt="Author & Connect" /></a>
</p>

---

<a id="overview"></a>
## Overview

This repository is an organized, verified, and student-focused preparation suite for the **Huawei HCIA-AI V4.0 Certification Exam (`H13-311_V4.0`)**.

Curated by **Umed Jamal Nouri** (Senior B.Sc. Electrical Engineering student at Salahaddin University – Erbil), this suite aligns the official 473-slide curriculum, verified Pearson VUE candidate recalls, an interactive terminal CBT simulator with inline slide citations, a 904-question V4.0 database, and hands-on PyTorch labs into one structured preparation workflow.

${\color{#10B981}\textsf{\textbf{TIP}}}$ &nbsp;**Official Exam Specification (`H13-311_V4.0`):** 60 examination items (Single Choice, Multiple Choice, True/False) · 90-minute limit · Passing threshold: **600 / 1000 points** (60%).

---

<a id="structure"></a>
## Repository Structure

The entire repository is structured strictly according to the **Recommended Study Roadmap** into **5 dedicated, numbered directories** culminating in an interactive Pearson VUE CBT exam simulator:

```text
HCIA-AI/
│
├── 01_Official_Huawei_Materials/                                <- Phase 1: Official Huawei Curriculum & Mock Exam
│   ├── HCIA-AI_V4.0_Exam_Outline.pdf                            (Official syllabus & module weights)
│   ├── HCIA-AI_V4.0_Training_Material.pdf                       (Official 473-slide comprehensive curriculum)
│   ├── HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf (Official 66Q Huawei mock assessment & key)
│   └── HCIA-AI_V4.0_Official_Lab_Guide.pdf                      (Official Huawei lab manual)
│
├── 02_Verified_Exam_Recalls/                                    <- Phase 2: Authentic Recalls & Slide Solutions
│   ├── HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_60Q.pdf (60Q real exam simulation)
│   ├── HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_41Q.pdf (41Q candidate recall set)
│   ├── 41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.md                      (Complete slide proofs, trap analysis & derivations)
│   └── 41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.pdf                     (Printable 17-page slide solutions guide)
│
├── 03_Interactive_Exam_Simulator/                               <- Phase 3: Pearson VUE CBT Terminal Engine
│   ├── take_exam.py                                             (Full CBT exam simulator with [S] slide shortcut)
│   └── exam_database.json                                       (Verified 904-question V4.0 database)
│
├── 04_AI_Generated_Summaries_Archive/                           <- Phase 4: Practice Banks, Code Drills & Summaries
│   ├── HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf (Unsolved for self-assessment)
│   ├── HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf (Direct answers for rapid review)
│   ├── Study_Guides_and_Summaries/                              (All PDF & HTML Study Guides, Cheat Sheets & Traps)
│   │   ├── HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf (6-page full guide, STIX math & visual matrices)
│   │   ├── HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf (3-page instructor notes & traps)
│   │   ├── HCIA-AI_V4.0_Review_Module_1_and_6.html              (Fast HTML review: M1 10% + M6 5% + Nobels & AI4Science)
│   │   ├── HCIA-AI_V4.0_Review_Module_2_and_4.html              (Fast HTML review: M2 20% + M4 20% + PyTorch & Lab APIs)
│   │   ├── HCIA-AI_V4.0_Review_Module_3_and_5.html              (Fast HTML review: M3 30% + M5 15% + llama.cpp & LLM Eval)
│   │   ├── HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html (23 True/False traps & 30 MC master selection lists)
│   │   └── HCIA-AI_V4.0_Activation_Functions_and_Mechanisms.html (Visual SVG curve & PyTorch API cheat sheet)
│   ├── Code_Mastery_Guide/                                      (Code writing guide & printable answer sheets)
│   │   ├── HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf (50 code & matrix drills)
│   │   └── HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf      (10-page printable bubble answer sheets)
│
├── 05_Hands_on_Labs/                                            <- Phase 5: Hands-on Experiments & Labs
│   ├── 01_Linear_Regression.ipynb
│   ├── 02_Linear_Regression_Expansion_Experiment.ipynb
│   ├── 03_Logistic_Regression.ipynb
│   ├── 04_Decision_Tree.ipynb
│   ├── 05_K-means_Clustering.ipynb
│   ├── 06_Deep_Learning_Lab_Guide.docx
│   └── Dataset/ (MNIST, ResNet-50 weights, TextCNN, Web UI)
│
└── take_exam.py                                                 <- Root Launcher for Pearson VUE CBT Exam Simulator
```

---

<a id="simulator"></a>
## 🚀 Interactive Pearson VUE Exam Simulator (`take_exam.py`)

A full-featured, interactive computer-based test (CBT) simulator designed to run directly in your terminal. It authentically replicates the **Pearson VUE testing engine** with live 90-minute countdown, question interleaving, bookmarking/flagging, and diagnostic scoring:

```bash
python take_exam.py
```
*(or run `python 03_Interactive_Exam_Simulator/take_exam.py`)*

### 🎯 Simulator Modes & Key Features:
* **Mode 1: Official Real Exam Simulation (60Q Pearson VUE Recalls):**
  Full 60-question timed examination built from verified real exam recalls, weighted to **1000 Points** with a **90-minute countdown timer** and a **600 / 1000** pass threshold.
* **Mode 2: `[Verified Official & Recalled Questions Only]` (Recommended):**
  Practices exclusively on 60 questions verified against the official 473 slides, filtering out unverified AI filler.
* **Mode 3: Quick Practice Sprint (15Q · 20 Minutes):**
  Compact daily drill drawing 15 verified items from the official slide-cited pool.
* **Mode 4: Full Question Bank Practice (60Q):**
  Broad practice across the complete active 904-question V4.0 database.
* **`[S]` Instant Slide Reference Shortcut:**
  Press **`S`** during any question to toggle an inline box showing the Chapter, Slide Number, and official Huawei courseware quote.
* **Pearson VUE Navigation & Review Grid:** Flag for review (`F`), next (`N`), back (`B`), and open the review grid (`R`) to inspect completion status or jump straight to unanswered (`U`) or flagged (`F`) questions.
* **Diagnostic Score Report:** Evaluates your score against the **600 / 1000** threshold, displays module-by-module mastery bars, exports `.txt` reports, and enables missed-question review with official slide references.

---

<a id="official"></a>
## 01. Official Huawei Courseware (`01_Official_Huawei_Materials/`)

Contains untouched, authorized Huawei curriculum files representing the primary source of truth for the `H13-311_V4.0` examination:

| Document | Description | Direct Download (PDF) | Repository View |
| :--- | :--- | :---: | :---: |
| **HCIA-AI_V4.0_Exam_Outline** | Official Huawei certification syllabus, module percentages, and detailed test item topics. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Exam_Outline.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Exam_Outline.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **HCIA-AI_V4.0_Training_Material** | Complete 473-slide official training deck covering all 6 syllabus modules. Primary reference for all exam questions. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **HCIA-AI_V4.0_Official_Mock_Exam_66Q** | Official Huawei 66-question mock exam (13 pages) with balanced layout and complete answer strips (Passing Score: 600/1000). | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **HCIA-AI_V4.0_Official_Lab_Guide** | Official step-by-step laboratory experiment guide for Machine Learning and Deep Learning. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Lab_Guide.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Lab_Guide.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |

---

<a id="recalls"></a>
## 02. Verified Exam Recalls & Slide Solutions (`02_Verified_Exam_Recalls/`)

Contains authentic recalled exam sets from recent successful test-takers alongside master solution guides with slide proofs:

| Document | Description | Direct Download / View | Repository Link |
| :--- | :--- | :---: | :---: |
| **Real_Exam_Recalled_Questions_60Q** | Full 60-question Pearson VUE exam simulation with exact 1000-point weighting, authentic candidate recalls, CNN dimension tracing, and official slide citations. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_60Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_60Q.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Real_Exam_Recalled_Questions_41Q** | Verified solutions for the 41 historical exam questions directly recalled from recent test-takers with step-by-step derivations. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_41Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_41Q.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS (PDF)** | Printable 17-page solutions book with verbatim slide proofs, derivations, and Pearson VUE traps. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/02_Verified_Exam_Recalls/41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./02_Verified_Exam_Recalls/41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS (MD)** | Complete reference guide containing official slide quotes, mathematical proofs, and trap analysis. | <a href="./02_Verified_Exam_Recalls/41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.md"><img src="https://img.shields.io/badge/View_Guide-Markdown-10B981?style=flat" alt="View Guide" /></a> | <a href="./02_Verified_Exam_Recalls/41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.md"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |

---

<a id="practice-archive"></a>
## 04. Question Banks, Code Guide & Study Archive (`04_AI_Generated_Summaries_Archive/`)

Contains categorized practice questions, 50 high-yield code syntax drills, printable answer sheets, and supplementary study summaries *(see [archive notice](./04_AI_Generated_Summaries_Archive/README.md); always prioritize `01_Official_Huawei_Materials/` and `02_Verified_Exam_Recalls/` for exact exam wording)*:

### Master Editions (All Questions in Single Volume)
- `SOLVED` &nbsp; **HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf** &nbsp; <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_AI_Generated_Summaries_Archive/HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> <a href="./04_AI_Generated_Summaries_Archive/HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a>  
  *Accelerated recall format: verified answer key and concise official reference directly below each question.*
- `EXAM-MODE` &nbsp; **HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf** &nbsp; <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_AI_Generated_Summaries_Archive/HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> <a href="./04_AI_Generated_Summaries_Archive/HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a>  
  *Blind testing format organized by Modules 01–09: zero visible solutions throughout practice; full answer key matrix at the end of each module (paired directly with Printable OMR Answer Sheets).*

### Code Mastery & Printable Answer Sheets (`Code_Mastery_Guide/`)
| Document | Description | Direct Download (PDF) | Repository View |
| :--- | :--- | :---: | :---: |
| **Code_Writing_Mastery_Guide** | 50 exam-format fill-in-the-blank and matrix math items covering PyTorch workflows, CNN dimension tracing, Transformer attention, Scikit-Learn, and NumPy array operations. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_AI_Generated_Summaries_Archive/Code_Mastery_Guide/HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Code_Mastery_Guide/HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Student_Answer_Sheets_Printable** | 10-page printable bubble answer sheets adapted for all 9 modules with self-grading checkboxes `[✓/✗]` matching Single Choice, True/False, Multiple Select, and Fill-in blanks. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_AI_Generated_Summaries_Archive/Code_Mastery_Guide/HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Code_Mastery_Guide/HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |

### Study Guides, HTML Review Suite & Instructor Notes (`Study_Guides_and_Summaries/`)
- `STUDY-GUIDE` &nbsp; **HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf** &nbsp; <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a>  
  *Comprehensive 6-page V4.0 study & rapid-review guide with sidebar PDF bookmarks, official Slides 140–142 Confusion Matrix & $F_\beta$ / Bias–Variance STIX math cards, CNN 4-stage shape tracing, PyTorch/TensorFlow/JAX comparison, LoRA (`A=Gaussian, B=0`), `llama.cpp`, 2024 Nobels, and quick-reference decision matrices.*
- `MASTERCLASS` &nbsp; **HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf** &nbsp; <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a>  
  *3-page instructor masterclass covering standalone runtimes (`llama.cpp`), pre/post evaluation traps, MAE vs MSE, INT8 vs FP32, and Pearson VUE time-management strategies.*

| Rapid Review HTML Sheet | Coverage & Key Contents | Live Browser View | Repository Source |
| :--- | :--- | :---: | :---: |
| **Module 1 & 6 Fast Review** | AI Schools & aliases (`Logicism`, `Bionicsism`, `Evolutionism`), DeepSeek-V3/R1, Federated Learning, Celia, Qiankun ADS 3.0 (`99.9%`), RT-2 / RDT-1B, 2024 Nobels & AI4Science. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_1_and_6.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_1_and_6.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **Module 2 & 4 Fast Review** | ML paradigms, Dirty Data, Filter/Wrapper/Embedded, Confusion Matrix & $F_\beta$, Scikit-Learn lab tips, PyTorch vs TF vs JAX, `[N,C,H,W]` vs `[N,H,W,C]`, `torch.jit`, ResNet `BasicBlock/BottleNeck`. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_2_and_4.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_2_and_4.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **Module 3 & 5 Fast Review** | Perceptron/XOR, Activations, Optimizers, Dropout/L1/L2, CNN/RNN/LSTM/Seq2Seq/Transformer, 3D Parallelism (`Row/Column`), 4 PEFT methods, RLHF (`3H`), `BLEU/NIST/ROUGE-L`, `llama.cpp`. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_3_and_5.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_3_and_5.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **23 Traps & 30 MC Master Lists** | Exam-day shield: 23 official `FALSE` wording traps with slide proofs + 30 Multiple-Choice "Select vs Reject" checklist tables. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **Activation Functions & Mechanisms** | Single-page SVG curves (`Step/sign`, `Sigmoid`, `Tanh`, `ReLU`, `Leaky ReLU`, `Swish`, `Softmax`, `XOR`), architecture mapping (`LSTM 3+2`), gradient traps & `torch.nn`/`F.` APIs. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Activation_Functions_and_Mechanisms.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Activation_Functions_and_Mechanisms.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |

---

<a id="labs"></a>
## 05. Hands-on Laboratory Experiments (`05_Hands_on_Labs/`)

Contains complete, runnable implementations of all officially required machine learning and deep learning lab practicals alongside a production-grade vision AI application:

### Jupyter Notebooks & Experiments
- `01_Linear_Regression.ipynb` & `02_Linear_Regression_Expansion_Experiment.ipynb`
- `03_Logistic_Regression.ipynb`
- `04_Decision_Tree.ipynb`
- `05_K-means_Clustering.ipynb`
- `06_Deep_Learning_Lab_Guide.docx`
- `Dataset/TextCNN/` — NLP sentiment analysis pipeline on movie reviews.
- `Dataset/CODE/` — Standalone HTML visualizers for experiment outputs.

### Interactive Deep Learning Web App: GullNas Vision

A high-performance, modern Claymorphism web application powered by **PyTorch ResNet-50** for real-time botanical flower classification across 5 categories (*Daisy, Dandelion, Roses, Sunflowers, Tulips*):

${\color{#8B5CF6}\textsf{\textbf{IMPORTANT}}}$ &nbsp;**Production Vision Benchmark:** Fine-tuned `torchvision.models.resnet50` on NVIDIA RTX 5060 Laptop GPU achieves **90.20% overall accuracy** with **~5–8 ms inference latency**.

```bash
# To run GullNas Vision locally:
cd 05_Hands_on_Labs/Dataset/MNIST/
python app.py
```

---

<a id="curriculum"></a>
## Official Curriculum Breakdown (`H13-311_V4.0`)

| Chapter | Module Title | Exam Weight | Key Focus Areas in V4.0 |
| :--- | :--- | :---: | :--- |
| **01** | **AI Overview** | **10%** | AI History, Symbolism/Connectionism/Behaviorism, DeepSeek influence, AI Governance & Ethics |
| **02** | **Machine Learning Overview** | **20%** | Supervised/Unsupervised/RL, Data Cleansing (Dirty Data), Decision Trees (ID3, C4.5, CART), KNN, Evaluation Metrics (Confusion Matrix, Precision, Recall, F1) |
| **03** | **Basics of Deep Learning & Foundation Models** | **30%** | Perceptron & XOR, Activation Functions (Sigmoid, Tanh, ReLU), CNN (Kernels, Stride, Padding, Pooling), RNN & LSTM gates, Transformer Self-Attention |
| **04** | **AI Development Framework** | **20%** | Computational Graphs (Static vs Dynamic), **PyTorch** core APIs (`torch.nn`, `torch.optim`, `torchvision`), Tensor shapes & manipulation, Training loop |
| **05** | **AI Business Process Overview** | **15%** | Business workflow, Distributed Training (Data/Tensor/Pipeline parallelism), PEFT (**LoRA**, Prefix Tuning), **RLHF** (SFT → RM → PPO), **Prompt Engineering** (Zero-Shot-CoT) |
| **06** | **Cutting-edge AI Applications** | **5%** | CV, NLP, Robotics (RT-2), Intelligent Recommendation, **AI4Science** (AlphaFold, FermiNet, GNoME, DeePMD) |

---

<a id="roadmap"></a>
## Recommended Study Roadmap

${\color{#10B981}\textsf{\textbf{TIP}}}$ &nbsp;**Structured Preparation Sequence:** Progress methodically from fundamental AI theory through code syntax to timed mock exams.

1. **Phase 1: Official Courseware & Mock Assessment (`01_Official_Huawei_Materials/`)**  
   Read through the [HCIA-AI_V4.0_Training_Material](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf) (473 slides) and [HCIA-AI_V4.0_Exam_Outline](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Exam_Outline.pdf), and test baseline readiness with the [Official_Mock_Exam_66Q](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf).

2. **Phase 2: Master Authentic Recalls & Slide Solutions (`02_Verified_Exam_Recalls/`)**  
   Study [41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.md](./02_Verified_Exam_Recalls/41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.md) or the [41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS (PDF)](./02_Verified_Exam_Recalls/41Q_60Q_OFFICIAL_SLIDE_SOLUTIONS.pdf) to memorize verbatim slide phrasings, tricky word traps, and derivations for [Real_Exam_Recalled_Questions_60Q](./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_60Q.pdf).

3. **Phase 3: Interactive CBT Timed Simulations (`03_Interactive_Exam_Simulator/`)**  
   Launch the terminal simulator (`python take_exam.py`) and practice with **Mode 2: `[Verified Official & Recalled Questions Only]`** and **Mode 1: `[Official Real Exam Simulation]`**. Press **`S`** to verify tricky questions against official slides.

4. **Phase 4: Systematic Question Bank Practice & Code Drills (`04_AI_Generated_Summaries_Archive/` & `05_Hands_on_Labs/`)**  
   Print the [Student_Answer_Sheets_Printable](./04_AI_Generated_Summaries_Archive/Code_Mastery_Guide/HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf) and solve practice modules. Work through the [Code_Writing_Fill_in_the_Blank_Mastery_Guide](./04_AI_Generated_Summaries_Archive/Code_Mastery_Guide/HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf) and run the notebooks in [05_Hands_on_Labs/](./05_Hands_on_Labs/).

5. **Phase 5: Final Rapid Review (24 Hours Prior to Exam)**  
   Review the [Master_Question_Bank_Solved_Direct_Answers_900Q](./04_AI_Generated_Summaries_Archive/HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf), all guides and HTML sheets inside [Study_Guides_and_Summaries/](./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/), including [Comprehensive_Exam_Focus_Study_Guide](./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf), [Onsite_Masterclass](./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf), and [23 Traps & 30 MC Lists](./04_AI_Generated_Summaries_Archive/Study_Guides_and_Summaries/HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html), 24 hours prior to the official exam session.

---

## Disclaimer & Academic Honesty

- **Educational Purpose:** This repository is an independent study aid compiled to assist students and professionals in mastering AI fundamentals and preparing for the HCIA-AI V4.0 certification exam.
- **Huawei Trademarks:** Huawei, Huawei Certified ICT Associate, MindSpore, Ascend, and ModelArts are registered trademarks of Huawei Technologies Co., Ltd. This project is not officially affiliated with, endorsed by, or sponsored by Huawei.
- **Official Enrollment:** For official exam registration, vouchers, and authorized academy materials, please visit the [Huawei Talent Portal](https://e.huawei.com/en/talent/).

---

<a id="author"></a>
## Author & Connect

**Umed Jamal Nouri**  
Senior B.Sc. Electrical Engineering Student · Salahaddin University – Erbil  
Curator & Lead Maintainer

**Universal Social Handle:** [`@UmedJaMala`](https://github.com/UmedJaMala) *(same username across all platforms)*

<p align="left">
  <a href="https://github.com/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white" alt="GitHub" /></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  &nbsp;
  <a href="https://t.me/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/Telegram-2CA5E0?style=flat&logo=telegram&logoColor=white" alt="Telegram" /></a>
  &nbsp;
  <a href="https://instagram.com/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram&logoColor=white" alt="Instagram" /></a>
  &nbsp;
  <a href="https://facebook.com/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/Facebook-1877F2?style=flat&logo=facebook&logoColor=white" alt="Facebook" /></a>
</p>
