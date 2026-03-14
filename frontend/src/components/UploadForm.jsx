import React, { useState, useRef } from "react";
import axios from "axios";

export default function UploadForm({ onUploaded, onSimulate, isSimulating }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadDone, setUploadDone] = useState(false);
  const [error, setError] = useState("");
  const [config, setConfig] = useState({
    grid_limit: 800,
    battery_capacity: 2000,
    initial_soc: 0.5,
    charging_power: 120,
  });
  const fileRef = useRef();

  const handleFile = (e) => {
    setFile(e.target.files[0]);
    setUploadDone(false);
    setError("");
  };

  const handleUpload = async () => {
    if (!file) return setError("Please select a CSV file first.");
    setUploading(true);
    setError("");
    const form = new FormData();
    form.append("file", file);
    try {
      await axios.post("/upload-data", form);
      setUploadDone(true);
      onUploaded();
    } catch (e) {
      setError(e.response?.data?.detail || "Upload failed.");
    } finally {
      setUploading(false);
    }
  };

  const handleCfg = (k, v) =>
    setConfig((prev) => ({ ...prev, [k]: parseFloat(v) }));

  return (
    <div className="card">
      <h2 className="section-title">
        <span className="tag">01</span> Dataset & Configuration
      </h2>

      {/* File upload */}
      <div className="upload-zone" onClick={() => fileRef.current.click()}>
        <input ref={fileRef} type="file" accept=".csv" onChange={handleFile} hidden />
        {file ? (
          <p className="file-name">📄 {file.name}</p>
        ) : (
          <>
            <p className="upload-icon">⬆</p>
            <p>Click to upload CSV  <span className="hint">(hour, ev_arrivals)</span></p>
          </>
        )}
      </div>

      {/* Config grid */}
      <div className="config-grid">
        {[
          { label: "Grid Limit (kW)", key: "grid_limit" },
          { label: "Battery Capacity (kWh)", key: "battery_capacity" },
          { label: "Initial SOC (0–1)", key: "initial_soc", step: 0.05, min: 0, max: 1 },
          { label: "Charger Power (kW/EV)", key: "charging_power" },
        ].map(({ label, key, step = 1, min = 0, max }) => (
          <label key={key} className="cfg-field">
            <span>{label}</span>
            <input
              type="number"
              value={config[key]}
              step={step}
              min={min}
              max={max}
              onChange={(e) => handleCfg(key, e.target.value)}
            />
          </label>
        ))}
      </div>

      {error && <p className="error-msg">{error}</p>}

      <div className="btn-row">
        <button className="btn-secondary" onClick={handleUpload} disabled={uploading}>
          {uploading ? "Uploading…" : "Upload Data"}
        </button>
        <button
          className="btn-primary"
          onClick={() => onSimulate(config)}
          disabled={!uploadDone || isSimulating}
        >
          {isSimulating ? "Running…" : "▶ Run Simulation"}
        </button>
      </div>

      {uploadDone && <p className="success-msg">✓ File ready. Run simulation when ready.</p>}
    </div>
  );
}
