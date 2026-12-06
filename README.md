# Huawei Certified ICT Associate — Artificial Intelligence (HCIA-AI V4.0)
### Complete `H13-311_V4.0` Preparation Suite · Official 473-Slide Courseware · 63Q Verified Recalls · 5-Mode CBT Simulator · PyTorch Labs

<p align="left">
  <a href="https://e.huawei.com/en/talent/#/cert/product-details?target=qualification&badgeId=0&qualificationId=399"><img src="https://img.shields.io/badge/Certification-Huawei_HCIA--AI_V4.0-1F2937?style=flat&logo=huawei&logoColor=EF4444" alt="Certification: Huawei HCIA-AI V4.0" /></a>
  <a href="#author"><img src="https://img.shields.io/badge/Author-HCIA--AI_Certified_(2026--2029)-10B981?style=flat&logo=huawei&logoColor=white" alt="Author: Huawei HCIA-AI Certified" /></a>
  <a href="https://e.huawei.com/en/talent/"><img src="https://img.shields.io/badge/Exam_Code-H13--311_V4.0-1F2937?style=flat&logo=target&logoColor=38BDF8" alt="Exam Code: H13-311_V4.0" /></a>
  <a href="#recalls"><img src="https://img.shields.io/badge/Verified_Recalls-63Q_&_Slide_Proofs-1F2937?style=flat&logo=gitbook&logoColor=F59E0B" alt="Verified Recalls: 63Q" /></a>
  <a href="#simulator"><img src="https://img.shields.io/badge/CBT_Simulator-900_Verified_Items-1F2937?style=flat&logo=python&logoColor=10B981" alt="CBT Simulator: 900 Items" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-1F2937?style=flat&logo=opensourceinitiative&logoColor=94A3B8" alt="License: MIT" /></a>
</p>

**[Overview](#overview)** · **[Structure](#structure)** · **[01. Official Courseware](#official)** · **[02. Verified Recalls](#recalls)** · **[03. CBT Exam Simulator](#simulator)** · **[04. Question Banks & CNN Code Guide](#practice-archive)** · **[05. Hands-on Labs](#labs)** · **[Curriculum](#curriculum)** · **[Study Roadmap](#roadmap)** · **[Author & Connect](#author)**

---

<a id="overview"></a>
## Overview

This repository is a structured, slide-verified academic preparation suite for the **Huawei HCIA-AI V4.0 Certification Exam (`H13-311_V4.0`)**.

Compiled and used to pass the official `H13-311_V4.0` examination by **Umed Jamal Nouri** (**Huawei Certified ICT Associate – AI**, Valid `2026–2029` · Senior B.Sc. Electrical Engineering student at Salahaddin University – Erbil), this suite integrates the official 473-slide curriculum, **63 verified Pearson VUE recalls** with verbatim slide proofs, a 5-mode interactive terminal CBT simulator backed by **900 verified V4.0 items**, a CNN & Softmax code mastery guide, and runnable Scikit-Learn / PyTorch laboratory implementations. Validated by multiple passing HCIA-AI V4.0 candidates across undergraduate Computer Science and Electrical Engineering cohorts.

> [!TIP]
> **Official Exam Specification (`H13-311_V4.0`):** 60 examination items (Single Choice, Multiple Choice, True/False) · 90-minute duration · Passing threshold: **600 / 1000 points** (60%).

---

<a id="structure"></a>
## Repository Structure

Organized sequentially into **5 numbered directories** matching the recommended preparation workflow:

```text
HCIA-AI-V4.0-Certification-Preparation/
│
├── 01_Official_Huawei_Materials/                                <- Phase 1: Official Curriculum & Mock Assessment
│   ├── HCIA-AI_V4.0_Exam_Outline.pdf                            (Official syllabus & module weights)
│   ├── HCIA-AI_V4.0_Training_Material.pdf                       (Official 473-slide comprehensive courseware)
│   ├── HCIA-AI_V4.0_Official_Lab_Guide.pdf                      (Official 111-page ML, DL, PyTorch & Env Lab Guide)
│   └── HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf (66Q mock assessment & verified key)
│
├── 02_Verified_Exam_Recalls/                                    <- Phase 2: Authentic Recalls & Slide Proofs
│   ├── HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_63Q.pdf (19-page exam paper + verified answer key)
│   └── HCIA-AI_V4.0_Official_Slide_Solutions_and_Traps_63Q.pdf  (17-page verbatim slide citations, derivations & VUE traps)
│
├── 03_Interactive_Exam_Simulator/                               <- Phase 3: 5-Mode Pearson VUE CBT Terminal Engine
│   ├── take_exam.py                                             (Interactive CBT simulator with [S] inline slide citations)
│   └── exam_database.json                                       (Deduplicated 900-item V4.0 bank: 819 CBT + 81 Fill-in)
│
├── 04_Question_Banks_and_Study_Guides/                          <- Phase 4: Master Question Banks, CNN Code Drills & Rapid Guides
│   ├── HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf (Self-test edition with end-of-module answer matrices)
│   ├── HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf (Rapid review edition with direct inline solutions)
│   ├── Study_Guides_and_Summaries/                              (PDF study guides + 5 rapid HTML review & trap sheets)
│   │   ├── HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf
│   │   ├── HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf
│   │   ├── HCIA-AI_V4.0_Review_Module_1_and_6.html
│   │   ├── HCIA-AI_V4.0_Review_Module_2_and_4.html
│   │   ├── HCIA-AI_V4.0_Review_Module_3_and_5.html
│   │   ├── HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html
│   │   └── HCIA-AI_V4.0_Activation_Functions_and_Mechanisms.html
│   └── Code_Mastery_Guide/                                      (50% CNN Math/Code Mastery Guide & printable OMR sheets)
│       ├── HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf
│       └── HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf
│
├── 05_Hands_on_Labs/                                            <- Phase 5: Runnable ML, NumPy & PyTorch Vision Labs
│   ├── 01_Linear_Regression.ipynb
│   ├── 02_Linear_Regression_Expansion_Experiment.ipynb
│   ├── 03_Logistic_Regression.ipynb
│   ├── 04_Decision_Tree.ipynb
│   ├── 05_K-means_Clustering.ipynb
│   ├── 06_MNIST_From_Scratch/                                   (NumPy multi-layer network & optimizer benchmark on MNIST)
│   ├── 07_GullNas_Flower_Vision/                                (PyTorch ResNet-50 lab notebook, training pipeline & Flask UI)
│   └── data/                                                    (Clean ML tabular datasets: lr2_data.txt & tennis.txt)
│
└── take_exam.py                                                 <- Root Launcher for Pearson VUE CBT Exam Simulator
```

---

<a id="official"></a>
## 01. Official Huawei Courseware (`01_Official_Huawei_Materials/`)

Primary Huawei `H13-311_V4.0` curriculum materials alongside the formatted 66-question mock assessment:

| Document | Description | Direct Download (PDF) | Repository View |
| :--- | :--- | :---: | :---: |
| **Exam Outline** | Official Huawei certification syllabus, module percentages, and test item topics. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Exam_Outline.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Exam_Outline.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Training Material** | Complete 473-slide official training deck covering all 6 syllabus modules (single source of truth). | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Official Lab Guide** | Complete 111-page official laboratory manual (ML, Deep Learning from Scratch, PyTorch, Deployment & Setup). | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Lab_Guide.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Lab_Guide.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Official Mock Exam (66Q)** | Formatted 66-question Huawei mock examination (13 pages) with complete verified answer key (Pass: 600/1000). | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |

---

<a id="recalls"></a>
## 02. Verified Exam Recalls & Slide Solutions (`02_Verified_Exam_Recalls/`)

Consolidates **63 authentic Pearson VUE candidate recalls (`Q01–Q63`)** into two complementary, non-redundant volumes:

| Document | Description | Direct Download (PDF) | Repository View |
| :--- | :--- | :---: | :---: |
| **Real Exam Recalled Questions (63Q)** | Complete 63-question Pearson VUE practice paper (19 pages: unsolved exam section first with pinned page-bottom keys, full explanations at the back). | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_63Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_63Q.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Official Slide Solutions & Traps (63Q)** | Printable 17-page master solutions guide featuring verbatim slide quotes, math derivations, and Pearson VUE wording trap breakdowns for all 63 items. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/02_Verified_Exam_Recalls/HCIA-AI_V4.0_Official_Slide_Solutions_and_Traps_63Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Official_Slide_Solutions_and_Traps_63Q.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |

---

<a id="simulator"></a>
## 03. Interactive Pearson VUE Exam Simulator (`03_Interactive_Exam_Simulator/`)

A terminal-based computer-based testing (CBT) engine backed by **900 deduplicated, slide-verified V4.0 questions** (`819` CBT objective items + `81` CNN math, Softmax, PyTorch code & active-recall fill-in-the-blank items), replicating Pearson VUE's countdown timer, question interleaving, flagging grid, and 6-chapter diagnostic scoring:

```bash
python take_exam.py
```
*(or `python 03_Interactive_Exam_Simulator/take_exam.py`)*

### Simulator Modes & Features
1. **Mode 1 — Official Real Exam Simulation (`60Q · 90 Min · 1000 Pts`):** Full timed examination sampling 60 questions from the 63 authentic Pearson VUE recalls (`Pass: 600 / 1000`).
2. **Mode 2 — Official Syllabus-Weighted Mock Exam (`60Q · 90 Min · 1000 Pts`):** Draws 60 objective CBT items strictly matching official `H13-311_V4.0` weights (`Ch1: 6Q · Ch2: 12Q · Ch3: 18Q · Ch4: 12Q · Ch5: 9Q · Ch6: 3Q`).
3. **Mode 3 — Hard & Tricky Exam Traps Sprint (`20Q · 25 Min · 300 Pts`):** Focused drill on subtle `FALSE` traps and multi-select distractors.
4. **Mode 4 — CNN, Softmax & PyTorch Code Fill-in-the-Blank Drill (`20Q · 25 Min · 300 Pts`):** Prioritizes CNN output shapes, parameter counts, `Softmax`/`CrossEntropyLoss`, `LeNet-5`/`ResNet-50` code, and PyTorch/Scikit-Learn APIs.
5. **Mode 5 — Chapter-Focused Practice (`20Q · 25 Min · 300 Pts`):** Targeted 20-question drill on any chosen syllabus chapter (`Chapter 01`–`06`).
- **`[S]` Instant Slide Citation Toggle:** View the exact Huawei chapter, slide number, and verbatim courseware quote inline at any point.
- **Pearson VUE Review Grid & Exportable Reports:** Flag items (`F`), jump to unanswered (`U`) or flagged (`F`) questions on the review screen (`R`), and export timestamped `.txt` diagnostic scorecards.

---

<a id="practice-archive"></a>
## 04. Question Banks, CNN Code Guide & Study Summaries (`04_Question_Banks_and_Study_Guides/`)

Comprehensive practice volumes, high-frequency CNN numerical & code drills, printable bubble sheets, and rapid review guides *(see [directory overview](./04_Question_Banks_and_Study_Guides/README.md))*:

### Master Question Bank Editions
- **Solved Edition (`Direct Answers`):** [HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf](./04_Question_Banks_and_Study_Guides/HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf) · <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_Question_Banks_and_Study_Guides/HCIA-AI_V4.0_Master_Question_Bank_Solved_Direct_Answers_900Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a>  
  *Verified answer key and concise official reference directly below every question.*
- **Self-Test Edition (`Questions Only`):** [HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf](./04_Question_Banks_and_Study_Guides/HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf) · <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_Question_Banks_and_Study_Guides/HCIA-AI_V4.0_Master_Question_Bank_Questions_Only_900Q.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a>  
  *Blind testing format across Modules 01–09 with end-of-module answer key matrices.*

### CNN Math & Code Mastery Guide (`Code_Mastery_Guide/`)
| Document | Description | Direct Download (PDF) | Repository View |
| :--- | :--- | :---: | :---: |
| **CNN Math & Code Mastery Guide** | **12-Page Dedicated CNN & Softmax Guide:** Starts with a standalone **Page-1 CNN & Softmax PyTorch Function Sheet** (`Conv2d`, `MaxPool2d`, `BatchNorm2d`, `flatten`, `F.softmax`, `CrossEntropyLoss`), followed by 50 drills (`Q01–Q25` CNN spatial/parameter math, `LeNet-5` & `ResNet-50`; `Q26–Q50` PyTorch, `RNN`/Attention, `LoRA`, Scikit-Learn & NumPy). | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_Question_Banks_and_Study_Guides/Code_Mastery_Guide/HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Code_Mastery_Guide/HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |
| **Student Answer Sheets (Printable)** | 10-page printable OMR bubble answer sheets for all 9 practice modules with self-grading checkboxes. | <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_Question_Banks_and_Study_Guides/Code_Mastery_Guide/HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Code_Mastery_Guide/HCIA-AI_V4.0_Student_Answer_Sheets_Printable.pdf"><img src="https://img.shields.io/badge/View_in_Repo-181717?style=flat&logo=github&logoColor=white" alt="View in Repo" /></a> |

### Study Guides & Rapid HTML Review Suite (`Study_Guides_and_Summaries/`)
- **Comprehensive Study Guide (6 Pages):** [HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf](./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf) · <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a>  
  *Full V4.0 study guide with PDF bookmarks, Confusion Matrix & F<sub>β</sub> / Bias–Variance STIX math cards, CNN 4-stage shape tracing, PyTorch/TF/JAX comparison, LoRA (`A=Gaussian, B=0`), `llama.cpp`, and 2024 Nobels.*
- **Onsite Masterclass Notes (3 Pages):** [HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf](./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf) · <a href="https://raw.githubusercontent.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf"><img src="https://img.shields.io/badge/Download_PDF-0284C7?style=flat" alt="Download PDF" /></a>  
  *High-yield instructor synthesis covering standalone runtimes (`llama.cpp`), pre/post evaluation traps, MAE vs. MSE, INT8 vs. FP32, and exam pacing.*

| Rapid Review HTML Sheet | Coverage & Language | Live Browser View | Repository Source |
| :--- | :--- | :---: | :---: |
| **Module 1 & 6 Fast Review** | AI Schools (`Logicism`, `Bionicsism`), DeepSeek-V3/R1, Federated Learning, Celia, Qiankun ADS 3.0, RT-2 / RDT-1B, 2024 Nobels & AI4Science *(EN + KU)*. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_1_and_6.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_1_and_6.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **Module 2 & 4 Fast Review** | ML paradigms, Dirty Data, Filter/Wrapper/Embedded, Confusion Matrix & $F_\beta$, Scikit-Learn APIs, PyTorch vs. TF vs. JAX, `[N,C,H,W]`, `torch.jit`, ResNet blocks *(EN + KU)*. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_2_and_4.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_2_and_4.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **Module 3 & 5 Fast Review** | Perceptron/XOR, Activations, Optimizers, Dropout/L1/L2, CNN/RNN/LSTM/Transformer, 3D Parallelism, PEFT, RLHF (`3H`), `BLEU/ROUGE-L`, `llama.cpp` *(EN + KU)*. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_3_and_5.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Review_Module_3_and_5.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **23 Traps & 30 MC Master Lists** | Exam-day shield: 23 official `FALSE` wording traps with slide citations + 30 Multiple-Choice "Select vs. Reject" tables *(EN)*. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |
| **Activation Functions & Mechanisms** | Single-page SVG curves (`Step`, `Sigmoid`, `Tanh`, `ReLU`, `Leaky ReLU`, `Swish`, `Softmax`, `XOR`), `LSTM 3+2` gates & `torch.nn` APIs *(EN + KU)*. | <a href="https://htmlpreview.github.io/?https://github.com/UmedJaMala/HCIA-AI-V4.0-Certification-Preparation/blob/main/04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Activation_Functions_and_Mechanisms.html"><img src="https://img.shields.io/badge/Open_HTML-Live_Preview-10B981?style=flat" alt="Open Live Preview" /></a> | <a href="./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Activation_Functions_and_Mechanisms.html"><img src="https://img.shields.io/badge/View_Source-181717?style=flat&logo=github&logoColor=white" alt="View Source" /></a> |

---

<a id="labs"></a>
## 05. Hands-on Laboratory Experiments (`05_Hands_on_Labs/`)

Runnable, self-contained implementations of all official Machine Learning, Deep Learning from Scratch, and PyTorch Computer Vision experiments *(see [labs guide](./05_Hands_on_Labs/README.md))*:

### Machine Learning & Scratch Deep Learning Labs
- **[01_Linear_Regression.ipynb](./05_Hands_on_Labs/01_Linear_Regression.ipynb)** & **[02_Linear_Regression_Expansion_Experiment.ipynb](./05_Hands_on_Labs/02_Linear_Regression_Expansion_Experiment.ipynb)** — Scikit-Learn linear regression and vectorized NumPy batch gradient descent on `./data/lr2_data.txt`.
- **[03_Logistic_Regression.ipynb](./05_Hands_on_Labs/03_Logistic_Regression.ipynb)** — `StandardScaler` preprocessing and binary classification (`predict` / `predict_proba`).
- **[04_Decision_Tree.ipynb](./05_Hands_on_Labs/04_Decision_Tree.ipynb)** — Entropy-based ID3 decision tree induction on `./data/tennis.txt`.
- **[05_K-means_Clustering.ipynb](./05_Hands_on_Labs/05_K-means_Clustering.ipynb)** — Unsupervised $k$-means clustering ($k=3$ vs. $k=4$ centroid partitioning).
- **[06_MNIST_From_Scratch/](./05_Hands_on_Labs/06_MNIST_From_Scratch/)** — Pure NumPy 5-layer neural network comparing `SGD`, `Momentum`, `AdaGrad`, and `Adam` on MNIST (auto-downloads MNIST `.gz` files on first run via `python train_mnist.py`).

### GullNas Vision — PyTorch ResNet-50 Flower Classification (`07_GullNas_Flower_Vision/`)
Includes both the official from-scratch Huawei `BottleNeck` lab notebook ([HCIA_AI_ResNet50_Flower_Lab.ipynb](./05_Hands_on_Labs/07_GullNas_Flower_Vision/HCIA_AI_ResNet50_Flower_Lab.ipynb)) and a real-time Flask inference web UI across 5 botanical classes (*Daisy, Dandelion, Roses, Sunflowers, Tulips*):

> [!IMPORTANT]
> **Vision Benchmark:** Fine-tuned `torchvision.models.resnet50` (`train_resnet50.py`) achieves **90.20% test accuracy** with **~5–8 ms GPU inference latency** (automatically downloads the Huawei Cloud OBS flower dataset on first run).

```bash
cd 05_Hands_on_Labs/07_GullNas_Flower_Vision
pip install -r requirements.txt
python train_resnet50.py   # Downloads dataset & trains resnet50.pth if not present locally
python app.py              # Launches GullNas Vision Web UI at http://127.0.0.1:5000
```

---

<a id="curriculum"></a>
## Official Curriculum Breakdown (`H13-311_V4.0`)

| Chapter | Module Title | Exam Weight | Key V4.0 Focus Areas |
| :--- | :--- | :---: | :--- |
| **01** | **AI Overview** | **10%** | AI History, Symbolism / Connectionism / Behaviorism, DeepSeek innovations, Federated Learning, AI Ethics & Governance |
| **02** | **Machine Learning Overview** | **20%** | Supervised / Unsupervised / RL, Dirty Data, Feature Selection, Decision Trees (`ID3`, `C4.5`, `CART`), `k-NN`, Confusion Matrix & $F_\beta$ |
| **03** | **Basics of Deep Learning & Foundation Models** | **30%** | Perceptron & XOR, Activations (`Sigmoid`, `Tanh`, `ReLU`), Optimizers, Regularization, CNN shape & parameter math, `RNN` / `LSTM`, Transformer Attention |
| **04** | **AI Development Framework** | **20%** | Static vs. Dynamic Graphs, **PyTorch** APIs (`Conv2d`, `MaxPool2d`, `autograd`, `DataLoader`, `torch.jit`), `LeNet-5` & `ResNet-50` blocks |
| **05** | **AI Business Process Overview** | **15%** | 3D Distributed Parallelism (`Data`, `Tensor`, `Pipeline`), PEFT (**LoRA**), **RLHF** (`SFT → RM → PPO`), Prompt Engineering (`Zero-Shot-CoT`), `llama.cpp` |
| **06** | **Cutting-Edge AI Applications** | **5%** | CV, NLP, Autonomous Driving (`Qiankun ADS 3.0`), Robotics (`RT-2`, `RDT-1B`), Recommendation, **AI4Science** (`Pangu-Weather`, `AlphaFold`) |

---

<a id="roadmap"></a>
## Recommended Study Roadmap

1. **Phase 1 — Official Courseware & Baseline Mock (`01_Official_Huawei_Materials/`):**  
   Study [HCIA-AI_V4.0_Training_Material.pdf](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf) (473 slides) alongside [HCIA-AI_V4.0_Exam_Outline.pdf](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Exam_Outline.pdf), then gauge baseline readiness with [Official_Mock_Exam_66Q.pdf](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Official_Mock_Exam_66_Questions_and_Answers.pdf).
2. **Phase 2 — Authentic Recalls & Verbatim Slide Proofs (`02_Verified_Exam_Recalls/`):**  
   Solve [Real_Exam_Recalled_Questions_63Q.pdf](./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Real_Exam_Recalled_Questions_and_Verified_Answers_63Q.pdf) under timed conditions and master every slide citation and wording trap in [Official_Slide_Solutions_and_Traps_63Q.pdf](./02_Verified_Exam_Recalls/HCIA-AI_V4.0_Official_Slide_Solutions_and_Traps_63Q.pdf).
3. **Phase 3 — Interactive Pearson VUE CBT Simulations (`03_Interactive_Exam_Simulator/`):**  
   Run `python take_exam.py` and practice **Mode 1** (60Q Real Recalls), **Mode 2** (60Q Syllabus-Weighted Mock), and **Mode 3** (Tricky Traps Sprint), using `[S]` to inspect official slide proofs.
4. **Phase 4 — CNN Math, Code Drills & Hands-on Labs (`04` & `05`):**  
   Master CNN spatial dimensions, parameter calculations, and PyTorch syntax with [Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf](./04_Question_Banks_and_Study_Guides/Code_Mastery_Guide/HCIA-AI_V4.0_Code_Writing_Fill_in_the_Blank_Mastery_Guide.pdf) (and Simulator **Mode 4**), then run the notebooks in [05_Hands_on_Labs/](./05_Hands_on_Labs/).
5. **Phase 5 — Final 24-Hour Rapid Review (`Study_Guides_and_Summaries/`):**  
   Review [Comprehensive_Exam_Focus_Study_Guide.pdf](./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Comprehensive_Exam_Focus_Study_Guide.pdf), [Onsite_Masterclass.pdf](./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf), and the 5 rapid HTML review sheets 24 hours prior to your exam.

> [!NOTE]
> **Fast-Track Exam Week (Core 4):** If you already have foundational course knowledge and are preparing in your final week, passing candidates consistently highlight four highest-yield resources: (1) both PDFs in [`02_Verified_Exam_Recalls/`](./02_Verified_Exam_Recalls/), (2) both PDFs in [`Code_Mastery_Guide/`](./04_Question_Banks_and_Study_Guides/Code_Mastery_Guide/), (3) [`Exam_Traps_and_Multiple_Choice_Lists.html`](./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Exam_Traps_and_Multiple_Choice_Lists.html), and (4) [`Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf`](./04_Question_Banks_and_Study_Guides/Study_Guides_and_Summaries/HCIA-AI_V4.0_Onsite_Masterclass_Core_Concepts_and_Exam_Tips.pdf).

> [!TIP]
> **AI-Assisted Study Workflow:** For deeper concept mastery, connect or share **this entire GitHub repository** together with [`HCIA-AI_V4.0_Training_Material.pdf`](./01_Official_Huawei_Materials/HCIA-AI_V4.0_Training_Material.pdf) (473 slides) in Claude, ChatGPT, or NotebookLM and use:  
> *"Act as an HCIA-AI V4.0 tutor grounded strictly in the uploaded 473-slide courseware and this repository. Quiz me on CNN output shapes, Softmax/CrossEntropyLoss, and subtle TRUE/FALSE traps, citing the exact slide number after each answer."*

### Candidate Feedback
> *"With foundational course knowledge, studying the official 473-slide material alongside this repository—especially the Verified Exam Recalls, Code Mastery Guide (CNN & Softmax), Exam Traps, and Onsite Masterclass—provides a clear, practical path to passing HCIA-AI V4.0."*  
> — **2nd-Year Computer Science Undergraduate · Passed `H13-311_V4.0`**

---

## Disclaimer & Academic Honesty

- **Educational Purpose:** Independent academic study suite compiled to assist students and engineers in mastering AI fundamentals and preparing for `H13-311_V4.0`.
- **Huawei Trademarks:** Huawei and HCIA are registered trademarks of Huawei Technologies Co., Ltd. This repository is not officially affiliated with or endorsed by Huawei. For official exam registration, visit the [Huawei Talent Portal](https://e.huawei.com/en/talent/).

---

<a id="author"></a>
## Author & Connect

**Umed Jamal Nouri**  
**Huawei Certified ICT Associate — Artificial Intelligence (`HCIA-AI`)**  
Senior B.Sc. Electrical Engineering Student · Salahaddin University – Erbil  
Curator & Maintainer · Universal Handle: [`@UmedJaMala`](https://github.com/UmedJaMala)

<p align="left">
  <a href="https://github.com/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://t.me/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/Telegram-2CA5E0?style=flat&logo=telegram&logoColor=white" alt="Telegram" /></a>
  <a href="https://instagram.com/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram&logoColor=white" alt="Instagram" /></a>
  <a href="https://facebook.com/UmedJaMala" target="_blank"><img src="https://img.shields.io/badge/Facebook-1877F2?style=flat&logo=facebook&logoColor=white" alt="Facebook" /></a>
</p>
