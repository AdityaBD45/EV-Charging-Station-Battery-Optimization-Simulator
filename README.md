# EV Charging Station Battery Optimization Simulator

A mini research project simulating Battery Energy Storage Systems (BESS) for highway EV fast charging stations.

---

## Project Concept

Fast charging stations (100–350 kW per vehicle) can overload the local grid during peak hours.  
A **Battery Energy Storage System (BESS)** smooths demand:

- If charging **demand > grid limit** → battery **discharges** to cover the gap  
- If charging **demand < grid limit** → battery **recharges** from surplus grid capacity

This simulation models this behavior over a 24-hour period.

---

## Folder Structure

```
ev-bess-simulator/
├── backend/
│   ├── main.py          # FastAPI app + endpoints
│   ├── simulator.py     # Core simulation logic + graph generation
│   ├── models.py        # Pydantic data models
│   └── utils.py         # CSV parsing helper
├── frontend/
│   ├── package.json
│   └── src/
│       ├── App.js
│       └── components/
│           ├── UploadForm.jsx
│           ├── ResultSummary.jsx
│           └── GraphDashboard.jsx
├── data/
│   └── sample_traffic.csv
├── graphs/              # Generated graph images
└── README.md
```

---

## Setup & Run

### Backend

```bash
cd backend
pip install fastapi uvicorn pandas matplotlib numpy python-multipart
uvicorn main:app --reload
```

API runs at: http://localhost:8000  
API docs at: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm start
```

Frontend runs at: http://localhost:3000

---

## Dataset Format

Upload a CSV with exactly 24 rows (one per hour):

```csv
hour,ev_arrivals
0,2
1,1
...
23,3
```

A sample file is provided at `data/sample_traffic.csv`.

---

## Simulation Parameters (configurable in UI)

| Parameter | Default | Description |
|---|---|---|
| Grid Limit | 800 kW | Maximum power from grid |
| Battery Capacity | 2000 kWh | Total battery storage |
| Initial SOC | 50% | Starting battery charge |
| Charger Power | 120 kW/EV | Power per fast charger |

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/upload-data` | Upload CSV file |
| POST | `/simulate` | Run simulation with config |
| GET | `/graphs/{file}` | Serve generated graph images |

---

## Output

**Result metrics:**
- Peak charging demand (kW)
- Grid limit (kW)
- Battery buffer required (kWh)
- Peak hour
- Total energy served (kWh)

**Graphs generated:**
1. EV Arrivals over 24 hours
2. Charging Demand vs Grid Usage
3. Battery State of Charge + charge/discharge per hour

---

## Technology Stack

| Layer | Tech |
|---|---|
| Frontend | React, Axios |
| Backend | FastAPI, Python |
| Simulation | Pandas, NumPy |
| Graphs | Matplotlib |
