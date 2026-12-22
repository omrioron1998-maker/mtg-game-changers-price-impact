# Magic: The Gathering "Game Changers" — Price Analysis

Does Wizards of the Coast's **Commander "Game Changers"** designation correspond to higher card prices, and how do we separate a real status effect from market hype?

This repository combines:
1. **A reproducible cross-sectional analysis** written in Python pulling live paper pricing data from the Scryfall API.
2. **Methodological context** referencing published longitudinal Difference-in-Differences (DiD) benchmarks.

---

## 1. Reproducible Cross-Sectional Snapshot

Using `src/game_changers_snapshot.py`, I pulled all paper cards currently tagged `is:gamechanger` from the Scryfall API and compared their USD market prices against a curated control basket of 15 high-power non-Game-Changer Commander staples (e.g., *Esper Sentinel*, *Fierce Guardianship*, *Mana Drain*, *Force of Negation*).

* **Data Handling:** Missing prices are preserved as `NaN` rather than coerced to zero; prices are visualized on a log scale due to extreme right-skew.
* **Statistical Test:** Two-sided **Mann-Whitney U test** (chosen over a t-test due to severe skewness and extreme outliers).

| Group | Sample Size (n) | Median Price (USD) | Mean Price (USD) |
| :--- | :---: | :---: | :---: |
| **Game Changers** | 59 | $41.19 | $259.82 |
| **Control Staples** | 15 | $34.47 | $36.81 |

* **Result:** `U = 532.5`, **`p = 0.2288`** (not statistically significant at α = 0.05).
* **Key Takeaway:** The wide gap between the mean ($259.82) and median ($41.19) in the Game Changers cohort highlights extreme right-skew from ultra-scarce outliers. At a static point in time, Game Changers are not significantly pricier than other top-tier Commander staples.

![Price Distribution Snapshot](price_distribution_snapshot.png)

---

## 2. Why Static Snapshots Aren't Enough (Cross-Sectional vs. Causal DiD)

A cross-sectional snapshot compares current price **levels**, not price **changes** caused by an announcement. In contrast, longitudinal event studies using **Matched-Control Difference-in-Differences (DiD)** compare treated cards before and after list updates against matched controls.

Published benchmark findings from [Manamancer's Commander Game Changers analysis](https://manamancer.com/article/commander-game-changers-list-priced) reported that newly designated Game Changers outperformed matched controls gradually (+8.2% to +10.0% at 30 days; +13.2% to +15.3% at 90 days), while immediate 7-day gaps were small and unbans produced much larger legality shocks.

---

## Repository Contents

* `src/game_changers_snapshot.py` — Python script pulling Scryfall data, running the Mann-Whitney U test, and generating the plot.
* `scryfall_snapshot.csv` — Exported dataset from the snapshot run.
* `price_distribution_snapshot.png` — Log-scale boxplot comparing the two groups.
* `README.md` — Project overview and methodology notes.

## Next Steps
* Automate weekly Scryfall snapshots to build a time-series panel for a self-run DiD around future Commander Bracket updates.
