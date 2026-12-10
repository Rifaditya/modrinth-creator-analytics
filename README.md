# 📈 Modrinth Creator Analytics Studio

[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Plotly](https://img.shields.io/badge/Plotly-5.20%2B-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-DSRL%20v1.0-blue?style=for-the-badge)](https://rifaditya.github.io/DSRL/license.html)
[![Zero-Keys](https://img.shields.io/badge/API%20Keys-Zero%20Required-success?style=for-the-badge)](#-1-click-streamlit-community-cloud-deployment)

> **Autonomous Executive Intelligence Suite for Minecraft Mod Creators**  
> High-performance, offline-first dashboard designed to ingest raw Modrinth analytics exports, resolve telemetry ambiguities, model creator revenue economics, analyze launcher ecosystems, and visualize global geospatial distributions.

---

## 🌟 Executive Overview & Studio Telemetry

Over the **178-day historical observation window** (April 16, 2026 – October 13, 2026), the studio recorded milestone telemetry across 21 published Fabric mods and libraries:

| Studio Metric | Value | Architectural Significance |
| :--- | :--- | :--- |
| **Total Downloads** | **100,226** | 100K milestone achieved across 21 production projects |
| **Creator Revenue** | **$29.40** | Total Modrinth Creator Program net monetization yield |
| **Cumulative Playtime** | **1,048.96 hours (~43.7 days)** | Logged in-game engagement tracked across Modrinth App telemetry |
| **Blended RPM** | **$0.29** | Blended revenue per 1,000 total downloads |
| **Monetized RPM** | **$2.95** | Effective revenue per 1,000 eligible monetized downloads |
| **Monetized View RPM** | **$1.17** | Revenue per 1,000 monetized project page views |
| **Lead Engine Anchor** | **MC 26.2** | Sovereign target anchor leading adoption with 32,556 DLs |
| **Modern Adoption (26.x)** | **92.3%** | Modern Minecraft versions dominate user installations |
| **Direct vs Modpack** | **72.0% / 28.0%** | 72,195 standalone user installs vs 28,031 ecosystem modpack pulls |
| **Version Mapping Rate** | **99.80%** | Enriched Engine disambiguates 38.7k raw telemetry unknowns |

---

## 🧭 The 6 Dedicated Intelligence Tabs

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   MODRINTH CREATOR ANALYTICS STUDIO                                    │
├───────────────┬───────────────────┬──────────────────┬─────────────────┬───────────────┬───────────────┤
│ 💰 Tab 1      │ 🚀 Tab 2          │ 🎮 Tab 3         │ 📦 Tab 4        │ 🌍 Tab 5      │ 🔬 Tab 6      │
│ Revenue       │ Launchers &       │ Minecraft        │ Projects &      │ Global        │ Advanced      │
│ Economics     │ Sources           │ Demographics     │ Modpacks        │ Geography     │ Econometrics  │
└───────────────┴───────────────────┴──────────────────┴─────────────────┴───────────────┴───────────────┘
```

### 💰 Tab 1: Revenue Economics, Rolling RPM & Milestone Forecaster
- **Dual-RPM & View-Based Monetization**: Breaks down the revenue funnel into **Blended RPM** ($0.29 / 1,000 downloads) and **Monetized RPM** ($2.95 / 1,000 eligible downloads), complemented by **View-Based Monetization** ($1.17 per 1,000 monetized views) reflecting verified ad impressions on creator project pages. Non-monetized downloads (90.1%) represent launcher updates, background syncs, and direct API pulls where impressions are not served.
- **Rolling Trailing-30D RPM Dynamics**: Computes 30-day moving window blended and monetized RPMs over time to capture longitudinal monetization momentum beyond static lifetime averages.
- **Daily Financial Trendlines + 7D Rolling Overlay & Range Selector**: Dual-axis Plotly visualization correlating daily net earnings ($), 7-day rolling mean trendlines, peak callout badges, and interactive `1M` / `3M` / `All` range buttons.
- **Monthly Revenue Attribution by Flagship Mod**: Stacked monthly revenue decomposition attributing dollar earnings across *VO: Better Dogs*, *Dasik Library*, *IG: Item Clumps*, *VO: True Sleep*, *VO: Agrarian Reform*, and the long-tail catalog.
- **Interactive Milestone Forecasting Calculator**: Dynamic slider projecting estimated days, daily run-rates, and download targets required to achieve creator milestones ($50, $100, $250, $500, etc.).
- **Streamer Privacy Mode & Pre-Tracking Baseline**: Sidebar toggles to instantly mask revenue figures (`$••••`) for public streaming, and exclude the April 16–30 pre-tracking baseline where dimension telemetry was unrecorded by Modrinth to focus on active logging from May 1 onward.

### 🚀 Tab 2: Launchers & Distribution Sources
- **Launcher Market Share**: Deep-dive audit comparing the **Modrinth App** (44,055 DLs, 44.0%), **Web Direct** (17,845 DLs, 17.8%), **Prism Launcher** (16,332 DLs, 16.3%), and third-party clients (**Lunar Client**, **Badlion**, **CurseForge**, **ATLauncher**).
- **Standalone vs Ecosystem Distribution**: Quantifies direct player intent (72,195 direct downloads) vs secondary modpack bundle syndication (28,031 downloads).
- **Download Intent Dynamics (100% Normalized)**: Tracks monthly acquisition mix across Standalone (21% -> 29%), Version Update (8% -> 18.8% peak in Aug), and Modpack Ingestion (21.2% surge in Sep).
- **Dependency Flywheel Analysis**: Decomposes dependency downloads into Internal Studio Pull-Through (13,361 DLs / 62.4%) vs External Modpacks (8,067 DLs / 37.6% via *Sensible MC* and *Legacies*).
- **Longitudinal Launcher & Modpack Virality Timelines**: Weekly stacked launcher evolution and viral step-function curves tracking when *Sensible MC*, *Legacies*, and *The Vanilla Experience* ingested studio mods.

### 🎮 Tab 3: Minecraft Demographics & Disambiguation Engine
- **Sovereign Lead Anchor (MC 26.2)**: Tracks sovereign generational adoption leading studio releases.
- **Multi-Era Anchor Parity & Dwell-Time Index**: Quantifies that players on legacy LTS versions (**MC 1.21.1: 2.49 min/DL**, **MC 1.20.1: 1.51 min/DL**) exhibit **2.3x higher stickiness** than modern rapid releases (**MC 26.2: 1.09 min/DL**), providing quantitative proof for sustaining multi-era backports.
- **The Enriched Disambiguation Engine & Side-by-Side Bridge Chart**: Modrinth's raw telemetry leaves **38,775 downloads** categorized as "Unknown" due to headless launcher API queries and the April 16–30 pre-tracking baseline. Our custom enrichment engine cross-references file hash fingerprints and version metadata against `data/modrinth_version_catalog.json` to resolve **99.82%** of all version downloads into their true Minecraft targets, visualized directly via a side-by-side Disambiguation Bridge chart.
- **Multi-Era Anchor Parity Matrix Heatmap**: 2D log-scaled matrix plotting the top 12 studio mods across all active Minecraft version anchors (`26.x Multi-Ver`, `MC 26.3`, `MC 26.2`, `MC 26.1.2`, `MC 1.21.11`, `MC 1.21.1`, `MC 1.20.1`).

### 📦 Tab 4: Projects & Modpack Ecosystem Matrix
- **Full Catalog Matrix**: Interactive, sortable leaderboard ranking all 21 studio projects by total downloads, views, revenue, conversion rates, playtime, and **Downloads per View (x)**.
- **Portfolio Monetization Quadrant**: Bubble chart plotting Download Share % vs Revenue Share % against the $y=x$ parity line, spotlighting high-yield flagships (**VO: Better Dogs**, 38.4% rev from 31.0% DLs, $0.364 RPM) vs volume engines (**Dasik Library**, 21.3% rev from 41.1% DLs, $0.152 RPM).
- **4-Pillar Studio Architecture Breakdown**: Compares `VO (Vanilla Outsider)`, `SYS (Core & Utility)`, `IG (Instant Gratification)`, and `DG (Delayed Gratification)` across Downloads Share %, Views Share %, Revenue Share %, Playtime Share %, and Blended RPM ($).
- **The Bingeability Index & Mod Naming Linguistics**: Ranks projects by gameplay session depth per install (`Minutes / DL`) and runs a Log-OLS regression proving that concise mod titles ($\le 15$ characters) command a **13.3x download advantage**.
- **Third-Party Modpack Virality**: Tracks dependent project adoption, revealing organic syndication through curated modpacks like **Sensible MC** and **Legacies**.
- **Single Mod Deep-Dive Inspector**: Dedicated sub-view allowing creators to isolate a single project and inspect its daily velocity, 7-day rolling trend, cumulative growth S-curve, and anchor-colored version adoption.

### 🌍 Tab 5: Global Geography & Telemetry Analytics
- **World Choropleth Map**: Interactive choropleth visualizer rendering geographic distribution across **8 sovereign nations** (US, Germany, Brazil, UK, China, Russia, Indonesia, Singapore) + Other.
- **US Headless Telemetry Diagnostic & Country Engagement Quadrant**: Explains why the United States records 20,381 downloads with only 59 web views (345.4 DLs/view) and 0.03 min playtime/DL by attributing it to automated modpack server syncs, accompanied by a 2D log-bubble quadrant separating Organic Human Discovery markets from Automated Server Hubs.
- **Dual Display Metrics**: Toggle between **Total Downloads** and **Cumulative Playtime (Hours)** to analyze player engagement depth.
- **High-Contrast Logarithmic Scaling**: Optional logarithmic color normalization to prevent dominant nations from flattening international gradients.

### 🔬 Tab 6: Advanced Econometrics & Deep Insights
- **Day-of-Week Seasonality (B8)**: Empirically validates that downloads build monotonically from Friday (492 avg) to Sunday (643 avg, +30.8%), justifying weekly releases on **Friday at 19:00 UTC**.
- **Spike Detection & Anomaly Attribution (B9)**: 14-day rolling median anomaly filters isolating 4 historical catalysts (May 16 launch, Aug 9 monetization, Sep 13 modpack surge, Oct 6 peak day with 1,987 DLs).
- **Version Adoption Velocity & Migration Lag (B10)**: Contrasts automated 1-day library dependency adoption vs 5-day human content mod discovery waves.
- **Portfolio Pareto & Lorenz Concentration (B11)**: Lorenz curve and Gini/HHI index confirming an **HHI of 2,731** (top 2 mods drive 72.0% volume).
- **Growth Waterfall Decomposition (B12)**: Monthly contribution waterfall deconstructing growth from April baseline (+1.2k) to October MTD (+19.9k) reaching **100,226 total downloads**.
- **Cross-Mod Ecosystem Correlation Heatmap & Release Cadence Econometrics**: Symmetric $8 \times 8$ Pearson correlation matrix proving daily download lockstep with *Dasik Library* ($r = 0.79\text{--}0.90$), paired with dual OLS regressions proving that published version count explains **81.3% of creator revenue variance ($r = 0.90, R^2 = 81.3\%$)**.
- **Senior Data Analyst Inquiries & Hypotheses**: Interactive analytical inquiry cards at the base of each tab guiding strategic creator decision-making.

---

## 🏗️ Architecture & Directory Tree

```
modrinth-creator-analytics/
├── .streamlit/
│   └── config.toml               # Studio dark theme & typography configuration
├── data/
│   ├── modrinth_version_catalog.json # Version hash metadata catalog (99.80% disambiguation)
│   └── raw/                      # 10 Modrinth raw CSV exports (Apr 16 - Oct 13, 2026)
│       ├── Modrinth Analytics Country Breakdown ... .csv
│       ├── Modrinth Analytics Dependent project Breakdown ... .csv
│       ├── Modrinth Analytics Download reason Breakdown ... .csv
│       ├── Modrinth Analytics Download source Breakdown ... .csv
│       ├── Modrinth Analytics Game version Breakdown ... .csv
│       ├── Modrinth Analytics Loader Breakdown ... .csv
│       ├── Modrinth Analytics Member Breakdown ... .csv
│       ├── Modrinth Analytics Monetization Breakdown ... .csv
│       ├── Modrinth Analytics Project Breakdown ... .csv
│       └── Modrinth Analytics Project version Breakdown ... .csv
├── src/
│   ├── __init__.py               # Package root
│   ├── charts.py                 # Plotly visualization components & dark theme styling
│   ├── loader.py                 # Data loader, normalization, enrichment & caching
│   └── metrics.py                # Financial, launcher, demographic & summary KPI calculations
├── tests/
│   ├── __init__.py               # Test package root
│   ├── test_app.py               # Headless Streamlit AppTest suite (widgets, tabs, toggles)
│   ├── test_loader.py            # Unit tests for loading, enrichment & parity bounds
│   └── test_metrics.py           # Unit tests for KPIs, milestones, charts & empty resilience
├── app.py                        # Main Streamlit executive dashboard entrypoint
├── requirements.txt              # Production dependency specifications
├── run.bat                       # 1-Click Windows execution launcher
├── verify_app.py                 # Standalone 5-Gate automated verification engine
└── README.md                     # High-density technical documentation & cloud deploy guide
```

---

## ☁️ 1-Click Streamlit Community Cloud Deployment

Deploying this studio to **Streamlit Community Cloud** (`share.streamlit.io`) is completely free, requires **zero environment variables**, and operates with **zero API keys**:

### Step 1: Push Repository to GitHub
Ensure this repository is pushed to your GitHub account:
```bash
git remote add origin https://github.com/<your-username>/modrinth-creator-analytics.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud
1. Navigate to [share.streamlit.io](https://share.streamlit.io/) and sign in with your GitHub account.
2. Click **"Create app"** (or **"New app"**).
3. Fill in the deployment parameters:
   - **Repository**: `<your-username>/modrinth-creator-analytics`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL**: *(Optional)* Select a custom subdomain (e.g. `modrinth-creator-analytics.streamlit.app`)
4. Click **"Deploy!"**.

### Why Zero Configuration is Required:
- **Zero API Keys**: Uses static, offline CSV exports and a bundled metadata catalog.
- **Zero Environment Variables**: No credentials, database connections, or tokens needed.
- **Self-Contained Data**: Bundled in `data/raw/` and cached via `@st.cache_data`.
- **Custom Upload Ready**: Any viewer or creator can use the built-in sidebar file uploader to analyze their own Modrinth export archives on the fly.

---

## 💻 Local Quickstart

### Prerequisites
- Python 3.10, 3.11, 3.12, 3.13, or 3.14
- Standard `pip` package manager

### 1. Clone & Install
```bash
git clone https://github.com/<your-username>/modrinth-creator-analytics.git
cd modrinth-creator-analytics
pip install -r requirements.txt
```

### 2. Launch the Application
- **Windows 1-Click**: Double-click `run.bat`
- **Command Line**:
  ```bash
  python -m streamlit run app.py
  ```
The dashboard will open automatically in your browser at `http://localhost:8501`.

---

## 🛡️ 5-Gate Automated Verification Suite

The repository includes a standalone, production-grade verification runner that validates all 5 architectural gates before deployment:

```bash
python verify_app.py
```

### The 5 Verification Gates:

| Gate | Description | Pass Criteria |
| :--- | :--- | :--- |
| **Gate 1: Bytecode Compilation** | Compiles all `.py` files across root, `src/`, and `tests/` using `py_compile`. | 0 syntax errors across 10 source files. |
| **Gate 2: Dataset Integrity** | Validates `ModrinthDataBundle` schema, dataframes, revenue, and mapping rate. | 10/10 non-empty tables, $29.40 revenue, 100,226 downloads, $\ge 99.5\%$ mapping rate. |
| **Gate 3: Pytest Execution** | Runs the full unit and integration test suite via `pytest tests/ -v`. | 23/23 tests pass 100% green. |
| **Gate 4: Headless AppTest** | Executes `streamlit.testing.v1.AppTest` through all widget permutations. | 0 runtime exceptions across load, streamer toggle, radios, and selects. |
| **Gate 5: Subprocess Smoke Test** | Spawns local Streamlit background server on port 8599 and polls health check. | HTTP 200 OK from `/_stcore/health` within 15 seconds. |

### Verification Output:
```text
======================================================================
 MODRINTH CREATOR ANALYTICS -- 5-GATE VERIFICATION SUITE
======================================================================
Working Directory : E:\Minecraft Project\modrinth-creator-analytics
Python Executable : python.exe
Python Version    : 3.14.6

[RUNNING] Gate 1: Bytecode Compilation...
[PASS] Gate 1: Bytecode Compilation (0.05s): Successfully compiled 10 Python source files with 0 syntax errors.

[RUNNING] Gate 2: Dataset Integrity & Enrichment Check...
[PASS] Gate 2: Dataset Integrity & Enrichment Check (1.67s): 10/10 tables verified. Revenue: $29.3994 (~$29.40), Downloads: 100,226, Mapping Rate: 99.80% (>=99.5%).

[RUNNING] Gate 3: Pytest Execution (23+ Unit & App Tests)...
[PASS] Gate 3: Pytest Execution (23+ Unit & App Tests) (14.91s): Pytest suite passed: 23 passed in 13.79s.

[RUNNING] Gate 4: Headless Streamlit AppTest Verification...
[PASS] Gate 4: Headless Streamlit AppTest Verification (7.56s): Headless AppTest passed initial run and all interactive widget permutations cleanly (0 exceptions).

[RUNNING] Gate 5: Local Streamlit Subprocess Smoke Test...
[PASS] Gate 5: Local Streamlit Subprocess Smoke Test (1.74s): Streamlit server healthy at http://localhost:8599/_stcore/health (HTTP 200 OK).

======================================================================
 VERIFICATION SUMMARY BANNER
======================================================================
Gate Name                                     | Status | Duration
----------------------------------------------------------------------
Gate 1: Bytecode Compilation                  | PASS   |   0.05s
Gate 2: Dataset Integrity & Enrichment Check  | PASS   |   1.67s
Gate 3: Pytest Execution (23+ Unit & App Tests) | PASS   |  14.91s
Gate 4: Headless Streamlit AppTest Verification | PASS   |   7.56s
Gate 5: Local Streamlit Subprocess Smoke Test | PASS   |   1.74s
----------------------------------------------------------------------
Total Verification Duration                   |        |  25.93s

>>> ALL 5 GATES PASSED (100% GREEN) -- STUDIO PRODUCTION READY <<<
```

---

## 📄 License & Attribution

Distributed under the **[Dasik Source-on-Request License (DSRL v1.0)](https://rifaditya.github.io/DSRL/license.html)** (`DSRL-1.0`). See `LICENSE` for details.  
Built with pride for the Minecraft creator ecosystem by **Dasik (Rifaditya)**.
