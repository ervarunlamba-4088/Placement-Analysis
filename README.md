# College Placement Data Analytics (2018–2026)

An end-to-end data analytics project that extracts, cleans, analyzes, and visualizes
8 years of real campus placement records (official PDFs) from a college, covering
company-wise recruitment, branch-wise hiring, and CTC (salary) trends.


## 🚀 Live Demo
https://placement-analysis-dashboard.streamlit.app/

## Project Structure

```
placement_project/
├── data/
│   ├── raw/
│   │   └── pdfs/                      # Original source PDFs (one per batch year)
│   │       ├── placements_2018-19.pdf
│   │       ├── placements_2019-20.pdf
│   │       ├── placements_2020-21.pdf
│   │       ├── placements_2021-22.pdf
│   │       ├── placements_2022-23.pdf
│   │       ├── placements_2023-24.pdf
│   │       ├── placements_2024-25.pdf
│   │       └── placements_2025-26.pdf
│   ├── interim/
│   │   └── text/                      # Layout-preserved text extracted from each PDF
│   │                                    (kept for transparency/debugging the parser)
│   └── processed/
│       ├── placements_master.csv      # Clean combined dataset, ALL years (740 rows)
│       └── yearly/                    # Same data, split into one CSV per year
│           ├── placements_2018-19.csv
│           ├── placements_2019-20.csv
│           ├── placements_2020-21.csv
│           ├── placements_2021-22.csv
│           ├── placements_2022-23.csv
│           ├── placements_2023-24.csv
│           ├── placements_2024-25.csv
│           └── placements_2025-26.csv
├── notebooks/
│   ├── 01_yearly_trend.py             # Chart: total students placed per year
│   ├── 02_branch_trend.py             # Chart: branch-wise placements over years
│   ├── 03_ctc_trend.py                # Chart: avg/median/max CTC per year
│   ├── 04_top_recruiters.py           # Chart: top 10 recruiters by volume
│   └── 05_top_ctc.py                  # Chart: top 10 highest CTC offers
├── charts/                            # PNG output from the notebooks/ scripts
├── dashboard/
│   └── app.py                         # Interactive Streamlit dashboard
├── requirements.txt
└── README.md
```

## Dataset

| Column | Description |
|---|---|
| `Year` | Batch year, e.g. `2024-25` |
| `Company` | Recruiting company/firm name |
| `Comp` | Students placed from Computer Engineering |
| `ETC` | Students placed from Electronics & Telecommunication |
| `IT` | Students placed from Information Technology |
| `Mech` | Students placed from Mechanical Engineering |
| `Total_Placed` | Total students placed by that company that year |
| `CTC_Lakh` | Compensation offered, in Rs. Lakhs per annum |

**Coverage:** 740 company-year records, 8 batch years (2018-19 to 2025-26).

**Known data-quality notes** (documented, not hidden):
- No "total eligible/appeared" student count exists in the source PDFs, so this
  dataset supports placement *volume* and *CTC trend* analysis, but not a true
  placement *percentage* (that would need separate batch-strength data).
- 7 rows have a department-count sum that doesn't exactly match the printed
  Total column — verified against the original PDFs, these are genuine data-entry
  inconsistencies in the source documents, not parsing errors.
- Company names are not fully standardized across years (e.g. "TCS Ninja",
  "TCS Digital", "TCS Prime" are kept as separate rows since they are distinct
  hiring drives; `notebooks/04_top_recruiters.py` applies light grouping for a
  fairer "top recruiter" ranking).

## How to Run (from scratch)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```



### 3. Generate the EDA charts
```bash
cd notebooks
py 01_yearly_trend.py
py 02_branch_trend.py
py 03_ctc_trend.py
py 04_top_recruiters.py
py 05_top_ctc.py
```
Charts are saved to `charts/`.

### 4. Launch the interactive dashboard
```bash
streamlit run dashboard/app.py
```

## Key Findings

- **Salary jump in 2021-22**: average CTC nearly doubled vs. the prior year
  (₹8.6L → ₹13.5L), driven by a wave of high-paying tech offers (Amazon Dublin
  ₹112L, Uber ₹60L) — consistent with the global post-pandemic tech hiring boom.
- **Computer Engineering dominates volume** in 6 of the last 8 years; E&TC leads
  in 2018-19 and 2025-26.
- **ZS Associates and TCS (Ninja/Digital/Prime combined)** are the most
  consistent large-volume recruiters across the full 8-year span.
- **2025-26 has the widest recruiter base** (110 companies) despite a moderate
  total placement count — suggesting diversification across more, smaller
  hiring drives rather than fewer mega-recruiters.

## Tech Stack

Python (pandas), Matplotlib, Streamlit + Plotly (dashboard)
