# Magic: The Gathering "Game Changers" — Price Impact Analysis

Does Wizards of the Coast's **Commander "Game Changers"** designation lead to higher card prices, and how do we separate a real status-label effect from broader market movement or legality shocks?

This portfolio repository combines three complementary pieces:
1. **A live event study of the December 14, 2026 update** using 90-day daily retail pricing from MTGJSON (`src/dec2026_event_study.py`).
2. **A reproducible cross-sectional snapshot** pulling current paper prices from the Scryfall API (`src/game_changers_snapshot.py`).
3. **Longitudinal benchmark context** summarizing published Difference-in-Differences (DiD) results across 2025 additions and removals (including *Yuriko, the Tiger's Shadow*).

---

## 1. Live Event Study — December 14, 2026 Update (MTGJSON)

Using `src/dec2026_event_study.py`, I pulled 90-day daily retail prices from **MTGJSON (`AllPrices.json.gz`)** around the **December 14, 2026** Game Changers update and normalized each card's price against its 7-day pre-announcement baseline:

* **Added to Game Changers:** *Mox Opal*, *Mox Amber*, *Gemstone Caverns*, *Tainted Pact*
* **Removed from Game Changers:** *Consecrated Sphinx*
* **Control Staples (unchanged):** *Esper Sentinel*, *Fierce Guardianship*, *Mana Drain*, *Force of Negation*, *Sylvan Library*

### Key Observations (First ~7 Days Post-Announcement)
* **Added cohort:** Remained nearly flat around 0% immediately after the announcement, showing no instant hype spike from the status label alone.
* **Control cohort:** Rose roughly ~3%+ post-announcement, resulting in a naive **Difference-in-Differences (Added vs. Control) of −3.55%**.
* **Removed cohort (*Consecrated Sphinx*):** Dipped slightly right after the announcement before rising to a post-event average of **+1.59%**.

### Methodological Caveats (Why Causal Claims Require Caution Here)
* **Parallel Trends Violation:** The Control group had already begun trending upward *before* December 14 (rising from roughly −4.6% in early December to +1.7% on announcement day). As a result, the −3.55% DiD figure reflects pre-existing control drift rather than a drop caused by the Game Changers label.
* **Short Window & Small n:** Only ~8 days had passed post-announcement, and the removed cohort contains a single card (*Consecrated Sphinx*), making it sensitive to single-card noise.

![Live Event Study — December 2026 Update](dec2026_event_study.png)

---

## 2. Reproducible Cross-Sectional Snapshot (Scryfall API)

Using `src/game_changers_snapshot.py`, I pulled all paper cards currently tagged `is:gamechanger` from the Scryfall API and compared their USD market prices against 15 high-power non-Game-Changer Commander staples.

* **Statistical Test:** Two-sided **Mann-Whitney U test** (selected over a t-test due to severe right-skew and outliers; missing prices preserved as `NaN`).

| Group | Sample Size (n) | Median Price (USD) | Mean Price (USD) |
| :--- | :---: | :---: | :---: |
| **Game Changers** | 59 | $41.19 | $259.82 |
| **Control Staples** | 15 | $34.47 | $36.81 |

* **Result:** `U = 532.5`, **`p = 0.2288`** (not statistically significant at α = 0.05).
* **Takeaway:** Static price levels do not cleanly separate Game Changers from other top Commander staples; the large mean–median gap ($259.82 vs. $41.19) reflects extreme right-skew from scarce outliers.

![Price Distribution Snapshot](price_distribution_snapshot.png)

---

## 3. Longitudinal Reference — 2025 Additions vs. Removals (incl. Yuriko)

Because free MTGJSON feeds only retain a rolling 90-day history, longer-horizon 2025 cohorts are referenced from published matched-control DiD work by [Manamancer](https://manamancer.com/article/commander-game-changers-list-priced):

| Update Cohort | Horizon | Treated Change | Control Change | Median DiD (95% CI) | Significant? |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Feb 2025** (Launch, n = 39) | 7 days | +1.9% | +1.1% | +1.0% (−0.1% to +2.9%) | No |
| | 30 days | +12.1% | +3.8% | **+8.2%** (+3.7% to +11.2%) | Yes |
| | 90 days | +25.0% | +9.7% | **+13.2%** (+4.8% to +18.0%) | Yes |
| **Apr 2025** (Added, n = 17) | 7 days | +3.2% | +0.8% | **+2.3%** (+0.1% to +8.0%) | Yes (weak) |
| | 30 days | +15.4% | +1.8% | **+10.0%** (+2.7% to +18.8%) | Yes |
| | 90 days | +19.1% | +6.3% | **+15.3%** (+2.6% to +25.2%) | Yes |
| **Oct 2025** (10 Removals, incl. *Yuriko*) | 7 days | −3.4% | +0.4% | −3.5% (−8.4% to +3.8%) | No |
| | 30 days | −5.1% | −0.8% | +2.4% (−21.8% to +5.5%) | No |
| | 90 days | +3.8% | +7.3% | −5.5% (−31.3% to +8.9%) | No |

### Key Synthesis
1. **Gradual Status Effect on Additions:** Consistent with the flat first week observed in our December 2026 live pull, past cohorts showed minimal movement at 7 days, with significant premiums emerging gradually at **30–90 days**.
2. **Asymmetry on Removals (*Yuriko* et al.):** Cards removed in October 2025 did not show a statistically significant drop relative to controls within 90 days, suggesting demand for strong staples is sticky even after the label is removed.

---

## Repository Contents

* `src/dec2026_event_study.py` — MTGJSON 90-day live event study script (Dec 14, 2026 update).
* `dec2026_event_study.csv` — Daily normalized price panel exported from the Dec 2026 run.
* `dec2026_event_study.png` — Event-study line chart comparing Added, Removed, and Control cohorts.
* `src/game_changers_snapshot.py` — Scryfall cross-sectional snapshot and Mann-Whitney U test script.
* `scryfall_snapshot.csv` — Exported dataset from the Scryfall snapshot run.
* `price_distribution_snapshot.png` — Log-scale boxplot comparing current price distributions.
* `README.md` — Project overview, findings, and methodological notes.
