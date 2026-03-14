import React from "react";

export default function ResultSummary({ result }) {
  if (!result) return null;

  const metrics = [
    {
      label: "Peak Demand",
      value: `${result.max_demand.toLocaleString()} kW`,
      icon: "⚡",
      color: "#ff6b6b",
    },
    {
      label: "Grid Limit",
      value: `${result.grid_limit.toLocaleString()} kW`,
      icon: "🔌",
      color: "#00d4ff",
    },
    {
      label: "Battery Buffer Needed",
      value: `${result.battery_required.toLocaleString()} kWh`,
      icon: "🔋",
      color: "#51cf66",
    },
    {
      label: "Peak Hour",
      value: `${result.peak_hour}:00`,
      icon: "🕐",
      color: "#ffd43b",
    },
    {
      label: "Total Energy Served",
      value: `${result.total_energy_charged.toLocaleString()} kWh`,
      icon: "📊",
      color: "#cc5de8",
    },
  ];

  return (
    <div className="card">
      <h2 className="section-title">
        <span className="tag">02</span> Simulation Results
      </h2>
      <div className="metrics-grid">
        {metrics.map((m) => (
          <div className="metric-card" key={m.label} style={{ borderColor: m.color }}>
            <div className="metric-icon">{m.icon}</div>
            <div className="metric-value" style={{ color: m.color }}>{m.value}</div>
            <div className="metric-label">{m.label}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
