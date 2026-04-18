# 🔴 2026 Iran War — Data Analytics Project

<div align="center">

![Status](https://img.shields.io/badge/Conflict-Active-red?style=for-the-badge)
![Last Updated](https://img.shields.io/badge/Updated-April%2018%2C%202026-2196f3?style=for-the-badge)
![Data Type](https://img.shields.io/badge/Data-Open%20Source%20Intelligence-555?style=for-the-badge)
![License](https://img.shields.io/badge/Use-Research%20%26%20Education-green?style=for-the-badge)

**Conflict analytics tracking military losses, economic impact, and key events of Operation Epic Fury**
*February 28 – April 2026 · US–Israel vs Iran*

[📊 View Dashboard](#-dashboard) · [📁 Datasets](#-datasets) · [📈 Key Stats](#-key-statistics) · [🤝 Contribute](#-contributing)

</div>

---

## 📊 Dashboard

Open **`charts/dashboard.html`** in any browser — fully interactive, no installation required.

**6 tabs · 13 charts · live data tables:**

| Tab | Contents |
|---|---|
| **Casualties** | Deaths by country, side distribution, killed vs injured |
| **Aircraft Losses** | By side, loss type, cumulative timeline |
| **Naval Losses** | Ship status by side, Iranian vessel class breakdown, full register |
| **Economic Impact** | Brent crude price, Strait throughput, US war costs, commodity table |
| **Infrastructure** | Strikes by target category and country |
| **Timeline** | Chronological key events Jun 2025 – Apr 2026 |

---

## 📁 Datasets

```
us-iran-war-2026/
│
├── data/
│   ├── casualties.csv            # Deaths & injuries by country/side
│   ├── aircraft_losses.csv       # 26 confirmed loss events with dates
│   ├── naval_losses.csv          # 14 naval incidents — sinkings, damage
│   ├── economic_impact.csv       # Oil prices, Hormuz throughput, war costs
│   ├── infrastructure_damage.csv # 24 infrastructure strikes by both sides
│   └── timeline.csv              # 24 key events spanning Jun 2025–Apr 2026
│
├── charts/
│   └── dashboard.html            # Interactive dashboard (Chart.js, self-contained)
│
├── scripts/
│   └── analyze.py                # Python script → Plotly HTML charts
│
├── .github/
│   └── ISSUE_TEMPLATE/           # Data correction & new data templates
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📈 Key Statistics

> *As of April 18, 2026 — conflict ongoing, figures subject to revision*

### Human Casualties

| Country | Side | Killed | Injured |
|---|---|---|---|
| 🇮🇷 Iran | Iran | **2,076+** | 700+ |
| 🇺🇸 United States | US/Coalition | **13+** | 140+ |
| 🇮🇱 Israel | US/Coalition | **26+** | 120+ |
| 🇮🇶 Iraq (PMF) | Third Party | **118** | 200+ |
| Gulf States | Third Party | **28** | 29+ |

### Military Equipment

| Category | US/Coalition | Iran |
|---|---|---|
| Aircraft destroyed/lost | **38+** | **26+** |
| Ships sunk | 0 (1 non-combat damage) | **10+** |
| Drones lost | **24+ MQ-9 Reapers** | Multiple Shaheds |
| AWACS destroyed | **1 E-3 Sentry** | — |
| Frigates sunk | — | **4** |

### Economic Impact

| Metric | Value |
|---|---|
| Brent crude pre-war | $72.48 / barrel |
| Brent crude peak | **$128 / barrel** (Apr 2, 2026) |
| Monthly price gain March | **+55%** — largest in history |
| Strait of Hormuz throughput | **−81%** (20M → 3.8M bpd) |
| US war cost first 6 days | **$11.3 billion** (Pentagon) |
| US economic impact estimate | **up to $210 billion** (Penn Wharton) |
| Global GDP impact Q2 2026 | **−2.9% annualized** (Dallas Fed) |
| Gulf food imports disrupted | **70%** |

---

## 🗂️ Data Dictionaries

<details>
<summary><strong>casualties.csv</strong></summary>

| Field | Type | Description |
|---|---|---|
| `country` | string | Country where casualties occurred |
| `side` | string | Iran · US/Coalition · Third Party |
| `killed` | integer | Confirmed fatalities |
| `injured` | string | Confirmed injuries |
| `notes` | string | Source context and caveats |

</details>

<details>
<summary><strong>aircraft_losses.csv</strong></summary>

| Field | Type | Description |
|---|---|---|
| `date` | YYYY-MM-DD | Date of incident |
| `side` | string | US/Coalition · Iran · UAE |
| `aircraft_type` | string | Full aircraft designation |
| `quantity` | integer | Number of aircraft in this event |
| `loss_type` | string | Shot down · Destroyed on ground · Crashed · Damaged |
| `location` | string | Geographic location of loss |
| `notes` | string | Confirmation source and context |

</details>

<details>
<summary><strong>naval_losses.csv</strong></summary>

| Field | Type | Description |
|---|---|---|
| `date` | YYYY-MM-DD | Date of incident |
| `side` | string | Iran · US/Coalition · Third Party |
| `vessel_name` | string | Ship name |
| `vessel_class` | string | Vessel class/type |
| `status` | string | Sunk · Sinking · Damaged · Struck |
| `location` | string | Where incident occurred |
| `notes` | string | Notable context |

</details>

<details>
<summary><strong>economic_impact.csv</strong></summary>

| Field | Type | Description |
|---|---|---|
| `date` | YYYY-MM-DD | Date of data point |
| `metric` | string | Indicator name |
| `value` | numeric | Value |
| `unit` | string | Unit of measurement |
| `notes` | string | Source institution |

</details>

<details>
<summary><strong>infrastructure_damage.csv</strong></summary>

| Field | Type | Description |
|---|---|---|
| `date` | YYYY-MM-DD | Date of strike |
| `attacking_side` | string | Who conducted the strike |
| `target_country` | string | Country where target is located |
| `target_name` | string | Facility or site name |
| `target_type` | string | Nuclear · Naval base · US military base · Airport · etc. |
| `status` | string | Destroyed · Damaged · Threatened |
| `notes` | string | Confirmation source |

</details>

<details>
<summary><strong>timeline.csv</strong></summary>

| Field | Type | Description |
|---|---|---|
| `date` | YYYY-MM-DD | Event date |
| `event` | string | Short event description |
| `category` | string | Military · Economic · Diplomatic · Political |
| `significance` | string | Why this event matters |

</details>

---

## 🛠️ Usage

### Option A — View Dashboard (no install)
```bash
open charts/dashboard.html
```

### Option B — Python Analysis
```bash
pip install -r requirements.txt
python scripts/analyze.py
```

### Option C — Load data in Python
```python
import pandas as pd

casualties     = pd.read_csv('data/casualties.csv')
aircraft       = pd.read_csv('data/aircraft_losses.csv', parse_dates=['date'])
naval          = pd.read_csv('data/naval_losses.csv', parse_dates=['date'])
economic       = pd.read_csv('data/economic_impact.csv', parse_dates=['date'])
infrastructure = pd.read_csv('data/infrastructure_damage.csv', parse_dates=['date'])
timeline       = pd.read_csv('data/timeline.csv', parse_dates=['date'])

# Example: all US aircraft losses
us_losses = aircraft[aircraft['side'] == 'US/Coalition']
print(us_losses[['date','aircraft_type','quantity','loss_type']])

# Example: oil price trajectory
oil = economic[economic['metric'] == 'Brent Crude Price'][['date','value']]
print(oil)
```

---

## 📚 Sources

| Source | URL | Used For |
|---|---|---|
| Wikipedia — 2026 Iran War | [link](https://en.wikipedia.org/wiki/2026_Iran_war) | Chronology, casualties |
| Wikipedia — Aviation Shootdowns | [link](https://en.wikipedia.org/wiki/List_of_aviation_shootdowns_and_accidents_during_the_2026_Iran_war) | Aircraft losses |
| Wikipedia — Economic Impact | [link](https://en.wikipedia.org/wiki/Economic_impact_of_the_2026_Iran_war) | Economic data |
| Wikipedia — Strait of Hormuz Crisis | [link](https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis) | Throughput data |
| Al Jazeera — Death Toll Tracker | [link](https://www.aljazeera.com/news/2026/3/1/us-israel-attacks-on-iran-death-toll-and-injuries-live-tracker) | Casualty figures |
| Atlantic Council — Assets Tracker | [link](https://www.atlanticcouncil.org/commentary/trackers-and-data-visualizations/tracking-us-military-assets-in-the-iran-war/) | US military equipment |
| CSIS Analysis | [link](https://www.csis.org/analysis/who-winning-iran-war) | Strategic assessment |
| Brookings Institution | [link](https://www.brookings.edu/articles/after-the-strike-the-danger-of-war-in-iran/) | Leadership analysis |
| Dallas Fed | [link](https://www.dallasfed.org/research/economics/2026/0320) | GDP / oil modeling |
| Congress.gov CRS Report | [link](https://www.congress.gov/crs-product/R45281) | Hormuz commodities |
| Military Times | [link](https://www.militarytimes.com/news/your-military/2026/03/01/9-iranian-naval-ships-have-been-destroyed-and-sunk-trump-says/) | Naval losses |
| Middle East Monitor | [link](https://www.middleeastmonitor.com/20260407-factbox-iran-war-us-military-aircraft-damage-and-losses/) | Aircraft losses |
| Eurasian Times | [link](https://www.eurasiantimes.com/heavy-losses-for-u-s-only-uavs-for-israel/) | Air asset analysis |

---

## ⚠️ Data Caveats

- **Conflict is ongoing** — all figures subject to upward revision
- Iranian civilian/military casualty breakdown unverified due to restricted media access
- Equipment losses are OSINT-based — only visually confirmed or officially admitted losses included
- Some Iranian-claimed US shootdowns (including F-35s) are **disputed by CENTCOM**
- Economic figures are estimates from financial institutions and may be revised

---

## 🤝 Contributing

1. Use an issue template — [Data Correction](../../issues/new?template=data_correction.md) or [New Data](../../issues/new?template=new_data.md)
2. Cite your source — URL or full citation required for every data point
3. Use ISO 8601 dates — `YYYY-MM-DD` format only
4. Mark unverified claims — add `[UNVERIFIED]` in the `notes` field
5. One PR per dataset — don't mix changes across multiple CSV files

---

<div align="center">
<sub>
Last updated: April 18, 2026 &nbsp;·&nbsp;
Sources: Wikipedia · CSIS · Brookings · Atlantic Council · Al Jazeera · Congress.gov · Dallas Fed
<br>Conflict ongoing — all figures subject to change · For research and educational purposes only
</sub>
</div>
