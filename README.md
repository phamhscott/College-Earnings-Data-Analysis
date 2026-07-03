# Does Where You Go to College Pay Off?

### Quantifying the effect of institutional characteristics on post-graduation earnings

A data science project analyzing **2,594 institution–major combinations** from the U.S. Department of
Education's [College Scorecard](https://collegescorecard.ed.gov/data/) to measure how a college's
**selectivity** (admission rate) and **breadth** (number of programs offered) relate to graduates'
median earnings — and how those relationships change by field of study and over time.

**[Explore the interactive visualizations →](https://phamhscott.github.io/College-Earnings-Data-Analysis/)**
&nbsp;·&nbsp;  [Full report notebook](03-FinalProject.ipynb)
&nbsp;·&nbsp;  [Video walkthrough](https://youtu.be/4DCYzYQBLUI)

---

## Research question

> How are institutional **selectivity** (admission rate) and **breadth of academic programs**
> (number of distinct undergraduate majors) associated with median earnings up to five years after
> graduation, and how do these relationships vary across major categories?

## Key findings

| # | Finding | Evidence |
|---|---------|----------|
| 1 | **STEM majors earn significantly more** than Non-STEM at every interval, and the gap widens over time. | Welch's t-test: t = 8.3 (1yr) → 16.4 (5yr), all *p* < 10⁻¹⁵ |
| 2 | **Selectivity's effect compounds.** It barely matters at year 1 but grows steadily stronger. | Pearson r = −0.002 (1yr) → −0.174 (4yr) → −0.210 (5yr), *p* < 10⁻²⁶ |
| 3 | **Program breadth correlates positively** with earnings — strongest in Business, Sciences & Humanities. | Correlation strengthens over time; field-dependent |
| 4 | **Field of study conditions everything.** Health & Education outcomes are nearly flat across institutions. | Professional certification standardizes pay |

The takeaway: college choice matters, but its effect is **conditional and temporally dynamic** — *major
choice* drives early earnings more than institutional prestige, while selectivity's advantages accrue
gradually and only in certain fields.

## Interactive visualizations

All figures are interactive Plotly charts (click legends to isolate categories, hover for
institution-level detail, pan/zoom). Best viewed on the **[project site](https://phamhscott.github.io/College-Earnings-Data-Analysis/)**:

| Visualization | Description |
|---------------|-------------|
| [Selectivity vs 5-Year Earnings](https://phamhscott.github.io/College-Earnings-Data-Analysis/Selectivity_5YEarnings_Scatter.html) | Bubble scatter with OLS trendlines, sized by breadth |
| [STEM vs Non-STEM Earnings](https://phamhscott.github.io/College-Earnings-Data-Analysis/STEM_Earnings_Comparison.html) | Distribution comparison across three time periods |
| [Earnings by Major Category](https://phamhscott.github.io/College-Earnings-Data-Analysis/Major_Earning_Dist_Box.html) | Box plots for every major category over time |
| [Selectivity ↔ Earnings correlation](https://phamhscott.github.io/College-Earnings-Data-Analysis/Corr_Adm_Earn.html) | Correlation by major and time horizon |
| [Breadth ↔ Earnings correlation](https://phamhscott.github.io/College-Earnings-Data-Analysis/Corr_Breadth_Earn.html) | Program count vs earnings, by major |
| [3D Analysis (interactive)](https://phamhscott.github.io/College-Earnings-Data-Analysis/3D_Analysis.html) | Rotatable 3D scatter with toggleable regression planes |

## Data

| | |
|---|---|
| **Source** | U.S. Dept. of Education College Scorecard — Field of Study + Institution datasets |
| **Cohorts** | 2014–15 & 2015–16 graduates; earnings measured 2019–21 |
| **Raw scale** | 229,188 program-institution rows × 174 vars, merged with 6,554 institutions × 3,306 vars |
| **Cleaned dataset** | 2,594 rows × 15 columns, no missing values, one representative major category per institution |
| **Unit of observation** | Institution × Major Category |

Key steps: filter to bachelor's programs (`CREDLEV=3`), map CIP codes to major categories and
STEM/Non-STEM, engineer a program-count breadth proxy, merge on `UNITID`, and validate. Full wrangling
in [`01-DataCheckpoint.ipynb`](01-DataCheckpoint.ipynb).

## Methods

- **Exploratory analysis** with interactive Plotly (scatter, box, grouped-bar correlation, 3D)
- **Hypothesis testing** — one-sided Pearson correlation (selectivity ↔ earnings) and Welch's
  t-tests (STEM vs Non-STEM), run separately at 1, 4 and 5 years
- **Linear regression** modeling for the 3D selectivity × breadth × earnings surfaces

## Repository structure

```
├── 00-ProjectProposal.ipynb    Initial proposal & background research
├── 01-DataCheckpoint.ipynb     Data collection, cleaning & wrangling
├── 02-EDACheckpoint.ipynb      Exploratory data analysis
├── 03-FinalProject.ipynb       Final report — abstract → results → discussion
├── modules/get_data.py         Reusable data-download helper
├── results/                    Plot-generation code + exported HTML figures
├── docs/                       GitHub Pages site (visualization gallery)
└── data/                       Local data directories (raw data git-ignored)
```

## Reproducing the analysis

```bash
git clone https://github.com/phamhscott/College-Earnings-Data-Analysis.git
cd College-Earnings-Data-Analysis
pip install pandas numpy seaborn plotly scipy statsmodels scikit-learn tqdm

# Download the raw College Scorecard data into data/00-raw/ (see 01-DataCheckpoint.ipynb),
# then run the notebooks in numeric order.
jupyter notebook
```

Raw data is intentionally git-ignored (GitHub's file-size limits); the notebooks document how to
fetch it from the College Scorecard.

## Limitations

This is a **cross-sectional, correlational** study — no causal claims. Earnings reflect only
**federally-aided students** (under-representing wealthy private institutions), small programs are
privacy-suppressed, and the 2014–16 cohorts predate recent labor-market shifts. Unmeasured
confounders (geography, individual ability, family background) remain. See the
[final notebook](03-FinalProject.ipynb) for the full discussion.

## Team

A UC San Diego COGS 108 group project.

- **Scott Pham** — Data curation, background research, software, visualization
- **Rosey Gutierrez** — Analysis, conceptualization, methodology, writing
- **Nathan Joseph** — Ethics, visualization, writing, experimental investigation
- **Jose Felix** — Background research, project administration, writing
- **Shengbin Sun** — Background research, data analytics, EDA, proposal writing

---

<sub>Data courtesy of the U.S. Department of Education College Scorecard. Educational project; findings
should not be read as guidance for individual college decisions.</sub>
