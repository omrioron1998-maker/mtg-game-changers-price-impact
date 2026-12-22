import time
from pathlib import Path
import requests
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

HEADERS = {"User-Agent": "MTG-GameChangers-Study/1.0"}
SCRYFALL_SEARCH = "https://api.scryfall.com/cards/search"
SCRYFALL_NAMED = "https://api.scryfall.com/cards/named"

CONTROL_CARDS = [
    "Esper Sentinel",
    "Fierce Guardianship",
    "Deflecting Swat",
    "Deadly Rollick",
    "Mana Drain",
    "Force of Negation",
    "Anointed Procession",
    "Parallel Lives",
    "Doubling Season",
    "Sylvan Library",
    "Toxic Deluge",
    "Farewell",
    "Heroic Intervention",
    "Swan Song",
    "An Offer You Can't Refuse",
]

def fetch_game_changers():
    cards = []
    url = SCRYFALL_SEARCH
    params = {"q": "is:gamechanger game:paper", "unique": "cards"}
    while url:
        r = requests.get(url, params=params, headers=HEADERS, timeout=20)
        r.raise_for_status()
        data = r.json()
        cards.extend(data.get("data", []))
        url = data.get("next_page") if data.get("has_more") else None
        params = None
        time.sleep(0.1)
    return cards

def fetch_controls(names):
    cards = []
    for name in names:
        r = requests.get(SCRYFALL_NAMED, params={"exact": name}, headers=HEADERS, timeout=20)
        if r.status_code == 200:
            cards.append(r.json())
        time.sleep(0.1)
    return cards

def to_dataframe(cards, group_label):
    rows = []
    for c in cards:
        price_str = (c.get("prices") or {}).get("usd")
        price = float(price_str) if price_str is not None else None
        rows.append({
            "name": c.get("name"),
            "group": group_label,
            "usd_price": price,
            "edhrec_rank": c.get("edhrec_rank"),
            "reserved": c.get("reserved", False),
            "set": c.get("set"),
            "collector_number": c.get("collector_number"),
        })
    return pd.DataFrame(rows)

def main():
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    Path("outputs/figures").mkdir(parents=True, exist_ok=True)

    df_gc = to_dataframe(fetch_game_changers(), "Game Changer")
    df_ctrl = to_dataframe(fetch_controls(CONTROL_CARDS), "Control")
    df = pd.concat([df_gc, df_ctrl], ignore_index=True)

    # שמירת קובץ הנתונים הגולמי-מעובד (שומרים על חוסרים כ-NaN ולא כ-0)
    df.to_csv("data/processed/scryfall_snapshot.csv", index=False)

    clean = df.dropna(subset=["usd_price"]).copy()
    gc_prices = clean.loc[clean["group"] == "Game Changer", "usd_price"]
    ctrl_prices = clean.loc[clean["group"] == "Control", "usd_price"]

    u_stat, p_val = stats.mannwhitneyu(gc_prices, ctrl_prices, alternative="two-sided")

    print(f"Game Changers (n={len(gc_prices)}): median=${gc_prices.median():.2f}, mean=${gc_prices.mean():.2f}")
    print(f"Controls      (n={len(ctrl_prices)}): median=${ctrl_prices.median():.2f}, mean=${ctrl_prices.mean():.2f}")
    print(f"Mann-Whitney U={u_stat:.1f}, p={p_val:.4f}")

    # גרף השוואת התפלגות מחירים (סקאלה לוגריתמית בגלל זנב ארוך)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.boxplot(
        [gc_prices, ctrl_prices],
        tick_labels=[f"Game Changers\n(n={len(gc_prices)})", f"Control Staples\n(n={len(ctrl_prices)})"],
        showfliers=True,
    )
    ax.set_yscale("log")
    ax.set_ylabel("Price (USD, log scale)")
    ax.set_title(f"MTG Commander Snapshot: Game Changers vs. Controls (p={p_val:.3f})")
    plt.tight_layout()
    plt.savefig("outputs/figures/price_distribution_snapshot.png", dpi=150)
    print("Saved CSV and chart successfully.")

if __name__ == "__main__":
    main()
