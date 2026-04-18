"""
US-Iran War 2026 — Data Analysis & Visualization
Generates interactive HTML charts using Plotly
Run: python scripts/analyze.py
"""

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import os

CHARTS_DIR = os.path.join(os.path.dirname(__file__), "../charts")
DATA_DIR   = os.path.join(os.path.dirname(__file__), "../data")
os.makedirs(CHARTS_DIR, exist_ok=True)

COLORS = {
    "US/Coalition": "#1a6fb5",
    "Iran":         "#c0392b",
    "Third Party":  "#7f8c8d",
    "accent":       "#f39c12",
    "bg":           "#0d1117",
    "grid":         "#21262d",
    "text":         "#c9d1d9",
}

LAYOUT_BASE = dict(
    paper_bgcolor=COLORS["bg"],
    plot_bgcolor =COLORS["bg"],
    font=dict(color=COLORS["text"], family="'Courier New', monospace"),
    title_font=dict(size=18, color="#ffffff"),
    legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor=COLORS["grid"]),
    margin=dict(t=80, b=60, l=60, r=40),
)


# ── 1. CASUALTIES ────────────────────────────────────────────────────────────
def chart_casualties():
    df = pd.read_csv(f"{DATA_DIR}/casualties.csv")
    df["killed"] = pd.to_numeric(df["killed"], errors="coerce")

    fig = px.bar(
        df.sort_values("killed", ascending=True),
        x="killed", y="country",
        color="side",
        orientation="h",
        color_discrete_map=COLORS,
        title="Confirmed Deaths by Country — 2026 Iran War",
        labels={"killed": "Confirmed Killed", "country": ""},
        text="killed",
    )
    fig.update_traces(textposition="outside", textfont_size=11)
    fig.update_layout(**LAYOUT_BASE,
        xaxis=dict(gridcolor=COLORS["grid"]),
        yaxis=dict(gridcolor=COLORS["grid"]),
    )
    fig.write_html(f"{CHARTS_DIR}/01_casualties.html")
    print("✓ chart saved: 01_casualties.html")


# ── 2. AIRCRAFT LOSSES ───────────────────────────────────────────────────────
def chart_aircraft():
    df = pd.read_csv(f"{DATA_DIR}/aircraft_losses.csv")
    df["date"] = pd.to_datetime(df["date"])

    # Aggregate by side and loss_type
    summary = df.groupby(["side", "loss_type"])["quantity"].sum().reset_index()

    fig = px.bar(
        summary,
        x="loss_type", y="quantity",
        color="side",
        barmode="group",
        color_discrete_map=COLORS,
        title="Aircraft Losses by Type — US/Coalition vs Iran",
        labels={"quantity": "Aircraft Lost", "loss_type": "Loss Category"},
        text="quantity",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(**LAYOUT_BASE,
        xaxis=dict(gridcolor=COLORS["grid"], tickangle=-20),
        yaxis=dict(gridcolor=COLORS["grid"]),
    )
    fig.write_html(f"{CHARTS_DIR}/02_aircraft_losses.html")
    print("✓ chart saved: 02_aircraft_losses.html")


# ── 3. AIRCRAFT LOSSES OVER TIME ─────────────────────────────────────────────
def chart_aircraft_timeline():
    df = pd.read_csv(f"{DATA_DIR}/aircraft_losses.csv")
    df["date"] = pd.to_datetime(df["date"])
    daily = df.groupby(["date", "side"])["quantity"].sum().reset_index()

    # Cumulative sum per side
    sides = []
    for side, grp in daily.groupby("side"):
        grp = grp.sort_values("date").copy()
        grp["cumulative"] = grp["quantity"].cumsum()
        sides.append(grp)
    cum = pd.concat(sides)

    fig = px.line(
        cum, x="date", y="cumulative", color="side",
        color_discrete_map=COLORS,
        markers=True,
        title="Cumulative Aircraft Losses Over Time",
        labels={"cumulative": "Total Aircraft Lost", "date": "Date"},
    )
    fig.update_traces(line_width=2.5)
    fig.update_layout(**LAYOUT_BASE,
        xaxis=dict(gridcolor=COLORS["grid"]),
        yaxis=dict(gridcolor=COLORS["grid"]),
    )
    fig.write_html(f"{CHARTS_DIR}/03_aircraft_timeline.html")
    print("✓ chart saved: 03_aircraft_timeline.html")


# ── 4. NAVAL LOSSES ──────────────────────────────────────────────────────────
def chart_naval():
    df = pd.read_csv(f"{DATA_DIR}/naval_losses.csv")
    df["date"] = pd.to_datetime(df["date"])

    status_counts = df.groupby(["side", "status"]).size().reset_index(name="count")

    fig = px.bar(
        status_counts,
        x="side", y="count", color="status",
        barmode="stack",
        title="Naval Losses by Side and Status",
        labels={"count": "Vessels", "side": ""},
        color_discrete_sequence=px.colors.qualitative.Bold,
        text="count",
    )
    fig.update_traces(textposition="inside", textfont_size=12)
    fig.update_layout(**LAYOUT_BASE,
        xaxis=dict(gridcolor=COLORS["grid"]),
        yaxis=dict(gridcolor=COLORS["grid"]),
    )
    fig.write_html(f"{CHARTS_DIR}/04_naval_losses.html")
    print("✓ chart saved: 04_naval_losses.html")


# ── 5. OIL PRICE TIMELINE ────────────────────────────────────────────────────
def chart_oil_price():
    df = pd.read_csv(f"{DATA_DIR}/economic_impact.csv")
    df["date"] = pd.to_datetime(df["date"])

    oil = df[df["metric"] == "Brent Crude Price"].copy()
    oil["value"] = pd.to_numeric(oil["value"])

    # Key events to annotate
    events = [
        ("2026-02-28", "War begins"),
        ("2026-03-04", "Strait closed"),
        ("2026-03-08", ">$100/bbl"),
        ("2026-04-02", "Peak $128"),
        ("2026-04-08", "Ceasefire"),
    ]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=oil["date"], y=oil["value"],
        mode="lines+markers",
        line=dict(color=COLORS["accent"], width=3),
        marker=dict(size=8),
        name="Brent Crude (USD/bbl)",
        fill="tozeroy",
        fillcolor="rgba(243,156,18,0.1)",
    ))

    for ev_date, ev_label in events:
        ev_price = oil.loc[oil["date"] == ev_date, "value"]
        if not ev_price.empty:
            fig.add_annotation(
                x=ev_date, y=ev_price.values[0],
                text=ev_label,
                showarrow=True, arrowhead=2,
                arrowcolor=COLORS["text"],
                font=dict(size=10, color=COLORS["text"]),
                bgcolor="rgba(0,0,0,0.6)",
                ay=-40,
            )

    fig.add_hline(y=100, line_dash="dash", line_color="#e74c3c",
                  annotation_text="$100 threshold", annotation_position="bottom right")
    fig.update_layout(**LAYOUT_BASE,
        title="Brent Crude Oil Price — Feb–Apr 2026",
        xaxis=dict(gridcolor=COLORS["grid"], title="Date"),
        yaxis=dict(gridcolor=COLORS["grid"], title="USD per Barrel"),
    )
    fig.write_html(f"{CHARTS_DIR}/05_oil_price.html")
    print("✓ chart saved: 05_oil_price.html")


# ── 6. STRAIT THROUGHPUT ─────────────────────────────────────────────────────
def chart_strait():
    df = pd.read_csv(f"{DATA_DIR}/economic_impact.csv")
    df["date"] = pd.to_datetime(df["date"])

    strait = df[df["metric"] == "Strait of Hormuz Throughput"].copy()
    strait["value"] = pd.to_numeric(strait["value"]) / 1_000_000  # convert to millions

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=strait["date"], y=strait["value"],
        marker_color=[COLORS["accent"] if v < 10 else COLORS["US/Coalition"]
                      for v in strait["value"]],
        name="bpd (millions)",
    ))
    fig.add_hline(y=20, line_dash="dot", line_color=COLORS["US/Coalition"],
                  annotation_text="Pre-war normal (20M bpd)",
                  annotation_position="top left")

    fig.update_layout(**LAYOUT_BASE,
        title="Strait of Hormuz Oil Throughput — Million Barrels/Day",
        xaxis=dict(gridcolor=COLORS["grid"], title="Date"),
        yaxis=dict(gridcolor=COLORS["grid"], title="Million Barrels per Day"),
    )
    fig.write_html(f"{CHARTS_DIR}/06_strait_throughput.html")
    print("✓ chart saved: 06_strait_throughput.html")


# ── 7. US WAR COSTS ──────────────────────────────────────────────────────────
def chart_us_costs():
    cost_data = {
        "Estimate": [
            "First 100 hours (CSIS)",
            "First 6 days (Pentagon)",
            "Direct Cost Low\n(Penn Wharton)",
            "Direct Cost High\n(Penn Wharton)",
            "Full Economic\nImpact (Penn Wharton)",
        ],
        "USD_Billions": [3.7, 11.3, 40, 95, 210],
    }
    df = pd.DataFrame(cost_data)

    fig = px.bar(
        df, x="Estimate", y="USD_Billions",
        color="USD_Billions",
        color_continuous_scale=["#1a6fb5", "#c0392b"],
        title="US War Cost Estimates — Operation Epic Fury",
        labels={"USD_Billions": "USD (Billions)", "Estimate": ""},
        text=df["USD_Billions"].apply(lambda x: f"${x}B"),
    )
    fig.update_traces(textposition="outside", textfont_size=12)
    fig.update_coloraxes(showscale=False)
    fig.update_layout(**LAYOUT_BASE,
        xaxis=dict(gridcolor=COLORS["grid"], tickangle=-15),
        yaxis=dict(gridcolor=COLORS["grid"]),
    )
    fig.write_html(f"{CHARTS_DIR}/07_us_war_costs.html")
    print("✓ chart saved: 07_us_war_costs.html")


# ── 8. INFRASTRUCTURE DAMAGE BY CATEGORY ────────────────────────────────────
def chart_infrastructure():
    df = pd.read_csv(f"{DATA_DIR}/infrastructure_damage.csv")

    counts = df.groupby(["target_type", "attacking_side"]).size().reset_index(name="count")

    fig = px.bar(
        counts.sort_values("count", ascending=True),
        x="count", y="target_type",
        color="attacking_side",
        orientation="h",
        color_discrete_map=COLORS,
        barmode="group",
        title="Infrastructure Targets by Category and Attacking Side",
        labels={"count": "Number of Strikes", "target_type": ""},
        text="count",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(**LAYOUT_BASE,
        xaxis=dict(gridcolor=COLORS["grid"]),
        yaxis=dict(gridcolor=COLORS["grid"]),
        height=500,
    )
    fig.write_html(f"{CHARTS_DIR}/08_infrastructure.html")
    print("✓ chart saved: 08_infrastructure.html")


# ── 9. COMBINED MILITARY LOSSES OVERVIEW ────────────────────────────────────
def chart_military_summary():
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Aircraft Lost by Side", "Naval Vessels by Side"),
        specs=[[{"type": "pie"}, {"type": "pie"}]],
    )

    aircraft_df = pd.read_csv(f"{DATA_DIR}/aircraft_losses.csv")
    ac_by_side = aircraft_df.groupby("side")["quantity"].sum()

    naval_df = pd.read_csv(f"{DATA_DIR}/naval_losses.csv")
    nv_by_side = naval_df.groupby("side").size()

    fig.add_trace(go.Pie(
        labels=ac_by_side.index,
        values=ac_by_side.values,
        marker_colors=[COLORS.get(s, "#aaaaaa") for s in ac_by_side.index],
        hole=0.4,
        name="Aircraft",
        textinfo="label+percent+value",
    ), row=1, col=1)

    fig.add_trace(go.Pie(
        labels=nv_by_side.index,
        values=nv_by_side.values,
        marker_colors=[COLORS.get(s, "#aaaaaa") for s in nv_by_side.index],
        hole=0.4,
        name="Naval",
        textinfo="label+percent+value",
    ), row=1, col=2)

    fig.update_layout(**LAYOUT_BASE,
        title_text="Combined Military Equipment Losses — Aircraft & Naval",
    )
    fig.write_html(f"{CHARTS_DIR}/09_military_summary.html")
    print("✓ chart saved: 09_military_summary.html")


# ── RUN ALL ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n🔍 US-Iran War 2026 — Generating Charts\n" + "="*45)
    chart_casualties()
    chart_aircraft()
    chart_aircraft_timeline()
    chart_naval()
    chart_oil_price()
    chart_strait()
    chart_us_costs()
    chart_infrastructure()
    chart_military_summary()
    print(f"\n✅ All charts saved to /charts/")
