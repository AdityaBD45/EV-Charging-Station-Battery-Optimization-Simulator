from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from models import SimulationConfig, SimulationResult
from simulator import run_simulation
from utils import parse_csv
import os

app = FastAPI(title="EV BESS Simulator", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve generated graph images as static files
os.makedirs("graphs", exist_ok=True)
app.mount("/graphs", StaticFiles(directory="graphs"), name="graphs")

# In-memory storage for uploaded CSV data
uploaded_data = {}


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "EV BESS Simulator API is running"}


@app.post("/upload-data")
async def upload_data(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are accepted.")

    contents = await file.read()
    df = parse_csv(contents)

    # Store parsed data globally (simple approach for student project)
    uploaded_data["df"] = df

    return {
        "message": "File uploaded successfully",
        "rows": len(df),
        "columns": list(df.columns),
        "preview": df.head(5).to_dict(orient="records"),
    }


@app.post("/simulate", response_model=SimulationResult)
async def simulate(config: SimulationConfig = None):
    if config is None:
        config = SimulationConfig()

    if "df" not in uploaded_data:
        raise HTTPException(
            status_code=400,
            detail="No data uploaded. Please upload a CSV file first via /upload-data."
        )

    df = uploaded_data["df"]
    result = run_simulation(df, config)
    return result
