import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os
from models import SimulationConfig, HourlyResult, SimulationResult

GRAPHS_DIR = "graphs"
os.makedirs(GRAPHS_DIR, exist_ok=True)


def run_simulation(df: pd.DataFrame, config: SimulationConfig) -> SimulationResult:
    hours = df["hour"].tolist()
    arrivals = df["ev_arrivals"].tolist()

    battery_soc = config.battery_capacity * config.initial_soc  # kWh

    hourly_results = []
    max_demand = 0.0
    total_energy_charged = 0.0

    for i, (hour, ev_count) in enumerate(zip(hours, arrivals)):
        demand = ev_count * config.charging_power  # kW

        if demand > config.grid_limit:
            needed = demand - config.grid_limit
            discharge = min(needed, battery_soc)  # can't discharge more than available
            battery_soc -= discharge
            charge = 0.0
            grid_usage = config.grid_limit
        else:
            discharge = 0.0
            available_charge = config.grid_limit - demand
            charge = min(available_charge, config.battery_capacity - battery_soc)
            battery_soc += charge
            grid_usage = demand

        total_energy_charged += demand

        hourly_results.append(HourlyResult(
            hour=hour,
            ev_arrivals=ev_count,
            charging_demand=round(demand, 2),
            grid_usage=round(grid_usage, 2),
            battery_discharge=round(discharge, 2),
            battery_charge=round(charge, 2),
            battery_soc=round(battery_soc, 2),
        ))

        if demand > max_demand:
            max_demand = demand

    peak_hour = int(df.loc[df["ev_arrivals"].idxmax(), "hour"])
    battery_required = max(0.0, max_demand - config.grid_limit)

    graph_paths = _generate_graphs(hourly_results, config)

    return SimulationResult(
        max_demand=round(max_demand, 2),
        grid_limit=config.grid_limit,
        battery_required=round(battery_required, 2),
        peak_hour=peak_hour,
        total_energy_charged=round(total_energy_charged, 2),
        hourly_results=hourly_results,
        graphs=graph_paths,
    )


def _generate_graphs(results: list, config: SimulationConfig) -> list:
    hours = [r.hour for r in results]
    arrivals = [r.ev_arrivals for r in results]
    demand = [r.charging_demand for r in results]
    grid_usage = [r.grid_usage for r in results]
    soc = [r.battery_soc for r in results]
    discharge = [r.battery_discharge for r in results]
    charge = [r.battery_charge for r in results]

    style = {
        "bg": "#0f1117",
        "panel": "#1a1d2e",
        "grid": "#2a2d3e",
        "accent1": "#00d4ff",
        "accent2": "#ff6b6b",
        "accent3": "#51cf66",
        "accent4": "#ffd43b",
        "text": "#e0e0e0",
        "subtext": "#888",
    }

    def apply_style(fig, ax_list):
        fig.patch.set_facecolor(style["bg"])
        for ax in ax_list:
            ax.set_facecolor(style["panel"])
            ax.tick_params(colors=style["text"], labelsize=9)
            ax.xaxis.label.set_color(style["text"])
            ax.yaxis.label.set_color(style["text"])
            ax.title.set_color(style["text"])
            for spine in ax.spines.values():
                spine.set_edgecolor(style["grid"])
            ax.grid(True, color=style["grid"], linestyle="--", alpha=0.5)

    # --- Graph 1: EV Arrivals ---
    fig1, ax1 = plt.subplots(figsize=(10, 4))
    apply_style(fig1, [ax1])
    ax1.bar(hours, arrivals, color=style["accent1"], alpha=0.85, width=0.7)
    ax1.set_xlabel("Hour of Day")
    ax1.set_ylabel("EV Arrivals")
    ax1.set_title("EV Arrivals Over 24 Hours")
    ax1.set_xticks(hours)
    fig1.tight_layout()
    p1 = os.path.join(GRAPHS_DIR, "arrivals.png")
    fig1.savefig(p1, dpi=120, bbox_inches="tight")
    plt.close(fig1)

    # --- Graph 2: Demand vs Grid Limit ---
    fig2, ax2 = plt.subplots(figsize=(10, 4))
    apply_style(fig2, [ax2])
    ax2.plot(hours, demand, color=style["accent2"], linewidth=2.5, label="Charging Demand (kW)")
    ax2.plot(hours, grid_usage, color=style["accent3"], linewidth=2, linestyle="--", label="Grid Usage (kW)")
    ax2.axhline(y=config.grid_limit, color=style["accent4"], linewidth=1.5, linestyle=":", label=f"Grid Limit ({config.grid_limit} kW)")
    ax2.fill_between(hours, grid_usage, demand, where=[d > g for d, g in zip(demand, grid_usage)],
                     alpha=0.2, color=style["accent2"], label="Battery Covers Gap")
    ax2.set_xlabel("Hour of Day")
    ax2.set_ylabel("Power (kW)")
    ax2.set_title("Charging Demand vs Grid Usage")
    ax2.set_xticks(hours)
    ax2.legend(facecolor=style["panel"], edgecolor=style["grid"], labelcolor=style["text"], fontsize=8)
    fig2.tight_layout()
    p2 = os.path.join(GRAPHS_DIR, "demand.png")
    fig2.savefig(p2, dpi=120, bbox_inches="tight")
    plt.close(fig2)

    # --- Graph 3: Battery SOC + charge/discharge ---
    fig3, (ax3, ax4) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    apply_style(fig3, [ax3, ax4])
    ax3.plot(hours, soc, color=style["accent3"], linewidth=2.5)
    ax3.fill_between(hours, soc, alpha=0.15, color=style["accent3"])
    ax3.axhline(y=config.battery_capacity, color=style["subtext"], linewidth=1, linestyle=":")
    ax3.set_ylabel("Battery SOC (kWh)")
    ax3.set_title("Battery State of Charge Over 24 Hours")

    ax4.bar(hours, discharge, color=style["accent2"], alpha=0.8, label="Discharge (kWh)", width=0.4, align="edge")
    ax4.bar([h - 0.4 for h in hours], charge, color=style["accent1"], alpha=0.8, label="Charge (kWh)", width=0.4, align="edge")
    ax4.set_xlabel("Hour of Day")
    ax4.set_ylabel("Energy (kWh)")
    ax4.set_title("Battery Charge / Discharge per Hour")
    ax4.set_xticks(hours)
    ax4.legend(facecolor=style["panel"], edgecolor=style["grid"], labelcolor=style["text"], fontsize=8)

    fig3.tight_layout()
    p3 = os.path.join(GRAPHS_DIR, "battery.png")
    fig3.savefig(p3, dpi=120, bbox_inches="tight")
    plt.close(fig3)

    return [p1, p2, p3]
