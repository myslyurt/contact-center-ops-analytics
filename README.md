<p align="center">
  <img src="reports/figures/readme_header_banner.png" alt="Contact Center Operations Analytics Banner" width="100%">
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-2D0B42?style=for-the-badge" alt="English"></a>
  <a href="README.tr.md"><img src="https://img.shields.io/badge/Dil-T%C3%BCrk%C3%A7e-C10C79?style=for-the-badge" alt="Türkçe"></a>
</p>

<p align="center">
  <a href="https://contact-center-ops.streamlit.app" target="_blank"><img src="https://img.shields.io/badge/Live_Demo-Open_Streamlit_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo"></a>
</p>

<h1 align="center">Contact Center Operations Analytics</h1>

<p align="center">
  <strong>Moving Beyond Surface Averages: Six Sigma Root-Cause Diagnostics, AI-Ranked QA, Fair Scorecards, Human-Centered Agent Support &amp; a 30-60-90 Day Execution Roadmap</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-5B1A78?style=flat-square&logo=python&logoColor=white" alt="Python">
  <a href="https://contact-center-ops.streamlit.app" target="_blank"><img src="https://img.shields.io/badge/Streamlit-Command_Center-C10C79?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"></a>
  <img src="https://img.shields.io/badge/Six_Sigma-DMAIC_2.56%CF%83_%E2%86%92_2.70%CF%83-00A878?style=flat-square" alt="Six Sigma">
  <img src="https://img.shields.io/badge/AI_QA_Lift-2.75x_(~2%2C500_hrs%2Fmo)-2D0B42?style=flat-square" alt="AI QA Lift">
  <a href="reports/presentations/pdf/en/executive_presentation.pdf"><img src="https://img.shields.io/badge/Executive_Deck_EN-PDF_(26_Slides)-C10C79?style=flat-square&logo=adobeacrobatreader&logoColor=white" alt="English PDF"></a>
  <a href="reports/presentations/pdf/tr/executive_presentation_tr.pdf"><img src="https://img.shields.io/badge/Y%C3%B6netici_Sunumu_TR-PDF_(26_Slayt)-5B1A78?style=flat-square&logo=adobeacrobatreader&logoColor=white" alt="Turkish PDF"></a>
  <a href="https://www.linkedin.com/in/yesilyurt-murat"><img src="https://img.shields.io/badge/LinkedIn-Murat_Ye%C5%9Filyurt-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
</p>

---

## Starting Point, Execution Methodology & Target Experience

| Starting Point | Execution Methodology | Target Experience |
| :--- | :--- | :--- |
| Reporting *"CSAT ended at 82%"* at month-end fixes nothing on the floor. We set out to isolate true root causes, evaluate **Agents** working complex queues fairly, and deliver clear actions leadership can execute immediately. | We combined **85,907 real customer interactions** with **2026 global planning bands** inside one end-to-end decision system powered by **Six Sigma (DMAIC)**, **AI-ranked QA**, **Fair Delta scoring**, and structured floor coaching. | A sustainable service culture where customers receive transparent, empathetic, first-contact resolutions—and Agents are empowered through clear authority, **Peer Mentoring**, and constructive leadership. |

> *"When a bottleneck exists in a process, it is not an individual Agent's fault—it is a shared operational system responsibility."*

---

## Headline Results at a Glance

| Metric | Current Baseline | 2026 Industry Anchor | Gap / Target |
| :--- | :---: | :---: | :--- |
| **CSAT (Top-2 Box, 4–5★)** | **82.46%** | 88.0% *(Floor: 80%)* | **85.73%** projected in 90 days (+3.27 pts) |
| **DSAT (Defect, 1–2★)** | **14.57%** *(12,513)* | — | **-2,812/mo** max *(1,202–1,788 realistic 50–75%)* |
| **Neutral (3★)** | **2.97%** | — | Undecided middle band |
| **SLA ≤15 min (Valid FRT)** | **65.68%** | 82.0% *(Floor: 75%)* | **9.3 pts below floor** — top operational driver |
| **FCR Proxy** | **82.21%** | 75.0% *(Floor: 65%)* | Above anchor; protect unresolved closures |
| **Six Sigma Quality** | **2.56σ** *(145,658 DPMO)* | — | **2.70σ** in 90 days *(Email is lowest at 2.23σ)* |
| **AI-Ranked QA Efficiency** | Random sampling | Top 20% risk-ranked | **2.75× lift** • **~30,000 fewer audits** (**~2,500 QA hrs/mo**) |

---

## How Every Metric Is Calculated (Formulas & Operational Meaning)

Every headline figure in this project and the 26-slide executive deck is transparently derived from exact mathematical definitions:

### 1. Customer Satisfaction (CSAT) & Defect Rate (DSAT)
- **Plain Meaning:** CSAT measures happy customers (4–5 stars). DSAT measures unhappy defect cases (1–2 stars) targeted for defect prevention.

$$\text{CSAT} = \frac{n_{4\star} + n_{5\star}}{N} \times 100 = 82.46\%, \qquad \text{DSAT} = \frac{n_{1\star} + n_{2\star}}{N} \times 100 = 14.57\%$$

### 2. Six Sigma Quality Level ($\sigma$) & DPMO
- **Plain Meaning:** Standardizes defects per **1,000,000 interactions** so Inbound (`2.57σ`), Outcall (`2.58σ`), and Email (`2.23σ`) are directly comparable.

$$\text{DPMO} = \frac{\text{DSAT Count}}{N} \times 1{,}000{,}000 = 145{,}658$$

$$Z_{\text{Sigma}} \approx \Phi^{-1}\!\left(1 - \frac{\text{DPMO}}{1{,}000{,}000}\right) + 1.5 = \mathbf{2.56\sigma}$$

### 3. Service Level Agreement (SLA ≤15m) & Timestamp Audit
- **Plain Meaning:** Share of valid interactions answered within 15 minutes. During data quality checks, **3,128 negative FRT records (3.64%)** caused by system clock drift were flagged and excluded (`n = 82,779` valid FRT).

$$\text{SLA}_{15} = \frac{\text{Count}(\text{FRT} \le 15\text{ min})}{n_{\text{valid}}} \times 100 = 65.68\% \qquad (\text{Median FRT} = 6.00\text{ min})$$

### 4. First-Contact Resolution (FCR Proxy)
- **Plain Meaning:** Share of interactions resolved without repeat-contact signals. *(Public dataset lacks unique customer IDs; validated proxy flagged honestly in Limitations.)*

$$\text{FCR}_{\text{proxy}} = \frac{\text{Resolved First-Contact Tickets}}{N} \times 100 = 82.21\%$$

### 5. Case-Mix-Adjusted Team Fairness (**Fair Delta**)
- **Plain Meaning:** Separates true Team Lead skill from queue difficulty by comparing expected DSAT (predicted out-of-fold from ticket mix) against actual DSAT. **Positive (+)** = outperforms a tough queue (`Abigail Suzuki`: `#19 → #2`, `+2.39 pts`). **Negative (-)** = true coaching priority (`Oliver Nguyen`: `-16.03 pts`).

$$\Delta_{\text{Fair}} = \mathbb{E}[\text{DSAT}_{\text{OOF}} \mid \text{Queue Mix}] - \text{DSAT}_{\text{Actual}}$$

### 6. AI-Ranked QA Lift & Reclaimed QA Hours
- **Plain Meaning:** How much faster risk-ranked QA finds defects versus random sampling. At the **Top 20% audit budget (~17,180 audits/mo)**, AI QA captures **55.01%** of DSATs—matching **~47,250** random audits (**2.75× lift**).

$$\text{Lift}_{k} = \frac{\text{DSAT Captured in Top } k\%}{k\%} = \frac{55.01\%}{20\%} = \mathbf{2.75\times}$$

$$\text{Reclaimed QA Hours/Mo} = \frac{(47{,}250 - 17{,}180) \times 5\text{ min}}{60} \approx \mathbf{2{,}500\text{ QA hours/month}}$$

---

## Visual Story: Key Questions, Evidence & Business Impact

### 1. Where Do We Stand Against 2026 Global Standards?
- **Answer:** Overall CSAT (**82.46%**) sits above the 80% floor, yet trails the 88% anchor by 5.5 pts—driven by a **15-minute SLA gap (65.68%, 9.3 pts below floor)**.
- **Impact:** Establishes immediate operational priority around response speed and queue balance rather than broad, unfocused initiatives.

<p align="center"><img src="reports/figures/chart_08_benchmark_gap.png" alt="2026 Global Benchmark Gap" width="90%"></p>

### 2. Is Speed Alone Enough—and Which Shift Carries the Peak Load?
- **Answer:** Answering within 5 minutes delivers **88–89.5% CSAT**, while waiting >15 minutes drops satisfaction to **76.1%**. Yet unresolved closures collapse CSAT to **21.9%**. Meanwhile, **48.2% of volume (41,426 tickets)** peaks in the **Morning Shift** (`81.13%` CSAT).
- **Impact:** Shifts policy from chasing raw handle speed to protecting **resolution quality + morning WFM coverage**.

<p align="center"><img src="reports/figures/chart_14_sla_fcr_shift_en.png" alt="15-Minute SLA Cliff and Morning Shift Pressure" width="90%"></p>

### 3. Which Channel and Which 4 Issues Drive Over Half of All Complaints?
- **Answer:** Just **4 of 57 sub-categories (7.0%) generate 56.1% of all DSAT** (*Reverse Pickup 28.4%, Delayed 11.7%, Order Status 8.5%, Installation 7.5%*). **Email** is the weakest channel at **2.23σ (231,558 DPMO)**.
- **Impact:** Applies the Six Sigma 80/20 rule—concentrating playbooks, fast-tracks, and email callbacks where defects cluster.

<p align="center"><img src="reports/figures/chart_10_pareto_channel.png" alt="Channel Six Sigma and Top-4 Pareto" width="90%"></p>

### 4. What Do We Gain by Replacing Random Audits with AI-Ranked QA?
- **Answer:** At the **Top 20% audit budget (~17,180 audits/mo)**, AI risk-ranking captures **55.01% of all DSATs**—matching **~47,250** random audits (**2.75× lift**).
- **Impact:** Reclaims **~30,000 unnecessary audits (~2,500 QA hours/mo)** to redirect toward calibration, coaching, and Elite Floor Star mentoring.

<p align="center"><img src="reports/figures/chart_04_ml_qa_lift.png" alt="AI-Ranked QA Lift Curve" width="90%"></p>

### 5. Is Ranking Teams by Raw CSAT Actually Fair?
- **Answer:** No. Once adjusted for queue difficulty (**Fair Delta**), `Abigail Suzuki` jumps from **#19 → #2 (+2.39 pts)** and `Layla Taniguchi` from **#16 → #4 (+2.02 pts)**, while 4 teams show true coaching priority (`Oliver Nguyen -16.03`).
- **Impact:** Protects morale on complex queues and directs coaching budget where it genuinely matters.

<p align="center"><img src="reports/figures/chart_05_fair_delta.png" alt="Fair Delta Team Lead Scorecard" width="85%"></p>

### 6. When Combined, Where Does the Entire Operation Go in 90 Days?
- **Answer:** Sequential, zero-double-counting execution lifts CSAT from **82.46% → 85.73% (+3.27 pts)** and Six Sigma from **2.55σ → 2.70σ** (`-2,812 DSATs/mo` max; **1,202–1,788/mo** at realistic 50–75% compliance).
- **Impact:** Proves what Contact Center Operations controls directly—and why the final **+2.27 pts to 88%** require Q2 Logistics & Product partnership (`72.6%` external defects).

<p align="center"><img src="reports/figures/chart_07_whatif_bridge.png" alt="90-Day Recovery Bridge" width="90%"></p>

---

## Core Operational & Leadership Findings

1. **The 15-Minute Cliff & Morning Shift Load:** Answering within 5 minutes yields **88–89.5% CSAT**; past 15 minutes drops to **76.1%**, and past 24 hours collapses to **59.9%**. Meanwhile, **48.2% of total volume (41,426 tickets)** peaks in the **Morning Shift** (lowest CSAT at **81.13%**).
2. **Pareto Focus (4 of 57 = 56.1% of DSAT):** *Reverse Pickup (28.4%)*, *Delayed (11.7%)*, *Order Status (8.5%)*, and *Installation (7.5%)* drive over half of all defects. Email is the weakest channel at **2.23σ (231,558 DPMO)**.
3. **Simpson's Paradox in SPC (±3σ Control Chart):** Late-August DSAT dropped from `16.8%` to `11.5%`, yet median FRT did **not** improve (`p = 0.207`). Tough Order-Linked cases fell `-12.0 pts` and VIP volume halved—proving why weekly swings must be adjusted for queue mix.
4. **Fair QA Ownership (`72.6%` External):** Across `28,742` customer remarks, **72.6% of cause-specific DSAT** is external (carrier, policy, product). NLP also surfaced **796 Hidden Dissatisfaction** cases (4–5★ rating, angry text) and **759 Polite DSAT** cases (1–2★ rating, polite text).
5. **4 Agent Personas & Elite Floor Stars (`n = 799`, ≥50 tickets):**
   - **Elite Floor Stars (`233 • 29%`):** `89.39%` CSAT, `+4.94` Fair Delta on tough queues — natural **Peer Mentors**.
   - **Fast Steady Core (`129 • 16%`):** `+64%` higher ticket load (`128.1` tickets) at `89.39%` CSAT — protect from burnout.
   - **Speed / Queue-Strained (`274 • 34%`):** `81.58%` CSAT, `63.61%` SLA — lifts quickly with templates.
   - **Priority Coaching Cohort (`163 • 20%`):** `72.53%` CSAT, `72.23%` FCR, `-6.91` Fair Delta — biggest coaching upside.
6. **Human-Centered Culture, Peer Mentoring & Service Recovery:**
   - **Constructive Team Lead Soft-Skills:** *Hold & Live Chat Support*, **SBI** feedback, **GROW** coaching, and weekly **joint listening & calibration** (QA + Team Lead + Agent).
   - **Elite Star Peer Mentoring:** Load-protected (2×20 min/wk), judgment-free skill transfer.
   - **Turning DSAT into CSAT (FCR Lock):** Valued-customer tone + exact day breakdowns (*"2 business days address update + 1 business day re-routing = 3 business days total"*) + polite expectation lock preventing repeat status calls.

---

## 30-60-90 Day Execution Roadmap & Exit Criteria

| Phase | Core Actions | Day-30 / 60 / 90 Exit Criteria |
| :--- | :--- | :--- |
| **Phase 1 (Days 1–30)**<br>*Quick Wins & Fair Trust* | VIP ≤5m fast-track (`-371/mo`), Email callback (`-174/mo`), Fair Delta scorecards, external defect separation, Weekly Positive QA, FCR Lock phrasing cards. | **Day 30:** VIP ≤5m SLA & Email callback live • Fair Delta scorecard published across all 40 teams. |
| **Phase 2 (Days 31–60)**<br>*AI QA & Peer Mentoring* | First-30-day trainee shield (`-503/mo`), Top 20% AI QA queue + 796 mismatch alerts, 48-hr side-by-side support for first flags, Elite Star Peer Mentoring, Hold & Live Chat. | **Day 60:** Top 20% AI QA queue live (`~2,500 QA hrs/mo` shifted to coaching) • Peer Mentoring pairs active. |
| **Phase 3 (Days 61–90)**<br>*Structural Scaling to 88%* | Morning Shift WFM balance (`41,426` tickets), live 15m SLA control charts, Cohort-4 graduation (`-441/mo`), monthly Logistics & Product root-cause council for final `+2.27 pts`. | **Day 90:** 15m SLA near `≥75%` floor • CSAT `≥85%` • Cross-functional Logistics/Product council active. |

---

## Repository Structure

```text
bpo-agent-performance-qa/
├── data/
│   ├── raw/                                # Source CSVs (ignored or referenced via Kaggle/Call Force links)
│   └── processed/                          # Parquet checkpoints & trained model artifacts
├── dashboard/
│   └── app.py                              # 5-tab interactive Streamlit Command Center
├── notebooks/
│   └── bpo_agent_performance_analysis.ipynb
├── reports/
│   ├── figures/                            # README banner & high-DPI analytical charts
│   └── presentations/
│       ├── pdf/
│       │   ├── en/executive_presentation.pdf
│       │   └── tr/executive_presentation_tr.pdf
│       └── pptx/                           # Ignored via .gitignore (editable decks kept private/local)
│           ├── en/executive_presentation.pptx
│           └── tr/executive_presentation_tr.pptx
├── README.md                               # English documentation
└── README.tr.md                            # Turkish documentation
```

---

## Running the Interactive Command Center

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

The 5-tab dashboard includes: **(1)** Executive KPI & Six Sigma, **(2)** SPC Control Chart & Queue Mix, **(3)** Fair Delta & 4 Agent Personas, **(4)** QA Sentiment & Ownership, and **(5)** Live DSAT Risk Scoring & 90-Day What-If Simulator.

---

## 4 Transparent Methodological Limitations

1. **Timestamp Audit (`3,128` Negative FRT Records):** `3.64%` of rows showed negative response timestamps from system clock drift and were excluded (`n = 82,779` valid FRT). Live CRM requires automated timestamp validation.
2. **First-Contact Resolution (FCR) Proxy:** Without unique customer IDs to track 7-day repeat contacts, a proxy FCR metric was used and should be replaced by live CRM logs in production.
3. **Continuous Agent Spectrum (`Silhouette = 0.1964`):** The 4 Agent personas represent practical coaching priority segments along a continuum—not rigid, permanent labels.
4. **Simulation vs. Live A/B Testing:** The `+3.27 pt` 90-day recovery bridge is a model-based scenario projection; plan around realistic `50–75%` floor compliance (`1,202–1,788 DSATs prevented/mo`) and validate with live pilots.

---

## Verified Data Sources & Author

- **E-Commerce Support Interactions (`85,907 × 20`):** [Kaggle — Customer Support Data](https://www.kaggle.com/datasets/akashbommidi/customer-support-data)
- **2026 KPI Planning Bands (`54 × 6` Lookup Reference):** [Call Force Global — Call Center KPI Benchmarks](https://callforce.global/tools/call-center-kpi-benchmarks/)

**Prepared by:** **Murat Yeşilyurt** — *Data Analytics & Data Science*  
**GitHub:** [https://github.com/myslyurt/contact-center-ops-analytics](https://github.com/myslyurt/contact-center-ops-analytics)  
**LinkedIn:** [https://www.linkedin.com/in/yesilyurt-murat](https://www.linkedin.com/in/yesilyurt-murat)

---

## License & Third-Party Data Notice

**All Rights Reserved — © 2026 Murat Yeşilyurt.** Original code, visualizations, documentation, and PDF presentations may be viewed for portfolio review and hiring evaluation; unauthorized copying, redistribution, or commercial use is prohibited. Raw third-party datasets remain the property of their respective owners and are excluded from this repository via `.gitignore` (see `LICENSE` and Verified Data Sources above).
