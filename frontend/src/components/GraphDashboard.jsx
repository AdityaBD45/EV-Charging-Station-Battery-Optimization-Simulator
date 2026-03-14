import React from "react";

const GRAPH_LABELS = {
  "graphs/arrivals.png": "EV Arrivals Over 24 Hours",
  "graphs/demand.png": "Charging Demand vs Grid Usage",
  "graphs/battery.png": "Battery State of Charge",
};

export default function GraphDashboard({ graphs }) {
  if (!graphs || graphs.length === 0) return null;

  return (
    <div className="card">
      <h2 className="section-title">
        <span className="tag">03</span> Graphs
      </h2>
      <div className="graphs-grid">
        {graphs.map((path) => {
          const label = GRAPH_LABELS[path] || path;
          const url = `http://localhost:8000/${path}`;
          return (
            <div className="graph-panel" key={path}>
              <p className="graph-label">{label}</p>
              <img
                src={url}
                alt={label}
                className="graph-img"
                onError={(e) => { e.target.style.display = "none"; }}
              />
            </div>
          );
        })}
      </div>
    </div>
  );
}
