import React, { useState } from "react";
import axios from "axios";
import UploadForm from "./components/UploadForm";
import ResultSummary from "./components/ResultSummary";
import GraphDashboard from "./components/GraphDashboard";
import "./App.css";

export default function App() {
  const [result, setResult] = useState(null);
  const [isSimulating, setIsSimulating] = useState(false);
  const [error, setError] = useState("");
  const [uploaded, setUploaded] = useState(false);

  const handleSimulate = async (config) => {
    setIsSimulating(true);
    setError("");
    setResult(null);
    try {
      const res = await axios.post("/simulate", config);
      setResult(res.data);
    } catch (e) {
      setError(e.response?.data?.detail || "Simulation failed. Check backend.");
    } finally {
      setIsSimulating(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <div className="header-inner">
          <div className="logo-badge">BESS</div>
          <div>
            <h1 className="title">EV Charging Station</h1>
            <p className="subtitle">Battery Energy Storage Optimization Simulator</p>
          </div>
        </div>
        <div className="header-pills">
          <span className="pill">FastAPI Backend</span>
          <span className="pill">Python Simulation</span>
          <span className="pill">Matplotlib Graphs</span>
        </div>
      </header>

      <main className="main">
        <UploadForm
          onUploaded={() => setUploaded(true)}
          onSimulate={handleSimulate}
          isSimulating={isSimulating}
        />

        {error && (
          <div className="card error-card">
            <p>⚠ {error}</p>
          </div>
        )}

        {isSimulating && (
          <div className="card loading-card">
            <div className="spinner" />
            <p>Running simulation…</p>
          </div>
        )}

        {result && (
          <>
            <ResultSummary result={result} />
            <GraphDashboard graphs={result.graphs} />
          </>
        )}
      </main>

      <footer className="footer">
        <p>Mini Research Project — EV BESS Optimization · Built with React + FastAPI</p>
      </footer>
    </div>
  );
}
