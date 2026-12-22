# Magic: The Gathering "Game Changers" — Causal Price Impact Study

Does Wizards of the Coast's **Commander "Game Changers"** designation cause a statistically significant price premium, or are observed price spikes simply market-wide hype (FOMO)?

Using a **Matched-Control Difference-in-Differences (DiD)** framework with bootstrap confidence intervals, this study isolates the causal status effect of Game Changer list announcements from broader MTG market trends.

---

## Executive Summary

* **Game Changer Status Creates a Gradual, Significant Premium:** Newly designated Game Changers outperformed matched high-power controls by **+8.2% to +10.0%** at 30 days and **+13.2% to +15.3%** at 90 days (p < 0.05).
* **Not Immediate Hype:** Within the first 7 days, the price gap was small and statistically indistinguishable from zero in the launch cohort (+1.0%, 95% CI: −0.1% to +2.9%), showing demand re-pricing unfolds over weeks rather than hours.
* **Asymmetric Unban Shocks:** Unbanning a card into Commander triggers a massive legality shock (+451% median jump in 7 days for the April 2025 unbans), far eclipsing the status-label effect.
* **Removal Effects Are Noisy:** Removals from the list (October 2025) did not show a statistically significant drop against controls within 90 days.

---

## Why a Simple Pre/Post Test Fails (Pilot vs. Full Benchmark)

An initial single-card pre/post test on *Yuriko, the Tiger's Shadow* showed a **+55% floor price increase** (p < 0.001). However, without a control group, a pre/post t-test conflates status changes with market-wide trends and FOMO.

A small matched pilot (n = 4 Game Changers vs. n = 4 high-power controls) produced a large point estimate (+29.4% DiD), yet was severely underpowered (p ≈ 0.46). Expanding to the full cohort with systematic matching solved both selection bias and statistical power.

---

## Methodology

* **Identification Strategy:** Event-study Difference-in-Differences (DiD) comparing treated cohorts (cards added to or removed from the Game Changers list) against matched control baskets drawn from a ~6,100-card eligible Commander pool.
* **Matching & Inference:** 5 matched controls per treated card; **10,000 bootstrap resamples** to compute median abnormal return gaps and 95% confidence intervals (CIs).
* **Exclusions:** High-variance outliers (e.g., *The Tabernacle at Pendrell Vale*, *Mishra's Workshop*) and concurrent unbans were separated to avoid conflating legality shocks with status-label effects.

---

## Key Results

| Cohort / Event Window | Treated vs. Control (Median) | Median Gap (95% CI) | Significant (α = 0.05) |
| :--- | :---: | :---: | :---: |
| **Feb 11, 2025 Launch** (n = 39) · 7d | +1.9% vs. +1.1% | +1.0% (−0.1% to +2.9%) | No |
| **Feb 11, 2025 Launch** (n = 39) · 30d | +12.1% vs. +3.8% | **+8.2% (+3.7% to +11.2%)** | **Yes** |
| **Feb 11, 2025 Launch** (n = 39) · 90d | +25.0% vs. +9.7% | **+13.2% (+4.8% to +18.0%)** | **Yes** |
| **Apr 22, 2025 Additions** (n = 17) · 30d | +15.4% vs. +1.8% | **+10.0% (+2.7% to +18.8%)** | **Yes** |
| **Apr 22, 2025 Additions** (n = 17) · 90d | +19.1% vs. +6.3% | **+15.3% (+2.6% to +25.2%)** | **Yes** |
| **Oct 21, 2025 Removals** (n = 10) · 30d | −5.1% vs. −0.8% | +2.4% (−21.8% to +5.5%) | No |
| **Oct 21, 2025 Removals** (n = 10) · 90d | — | −5.5% (−31.3% to +8.9%) | No |

*Note: April 2025 unban legality shocks (n = 5) were analyzed separately and recorded a median +451% spike in 7 days.*

---

## Planned Repository Structure

```text
mtg-game-changers-price-impact/
├── data/
│   ├── raw/                 # Scryfall & MTGJSON price/status snapshots
│   └── processed/           # Cleaned, finish-separated panel data
├── src/
│   ├── matching.py          # Control-cohort matching logic
│   └── bootstrap.py         # DiD estimation & bootstrap CI routines
├── notebooks/
│   └── 01_matched_control_did.ipynb
├── outputs/
│   └── figures/             # Event-study & cohort comparison charts
└── README.md
