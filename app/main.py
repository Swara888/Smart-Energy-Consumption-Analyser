import os
import shutil
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from app.preprocess import (
    load_raw_data,
    aggregate_hourly,
    calculate_cost,
    generate_insights,
)
from app.anomaly import detect_anomalies
from app.forecasting import forecast_energy, generate_appliance_report
from app.planner import smart_planner, budget_based_planner

app = FastAPI(title="Smart Energy Consumption Analyzer 95+")

# ---------------------- CORS ----------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------- Uploads ----------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

app.state.hourly = None

# ---------------------- Upload Endpoint ----------------------
@app.post("/upload")
async def upload_energy_data(file: UploadFile = File(...)):
    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    raw_df = load_raw_data(path)
    app.state.appliance_df = raw_df.copy() 
    hourly = aggregate_hourly(raw_df)
    hourly = calculate_cost(hourly)
    hourly = detect_anomalies(hourly)

    

    app.state.hourly = hourly
    insights = generate_insights(hourly)

    anomaly_summary = hourly["anomaly"].sum()

    return {
        "status": "success",
        "rows_processed": len(hourly),
        "anomalies_detected": int(anomaly_summary),
        "summary": insights["summary"],
        "problems": insights["problems"],
        "recommendations": insights["recommendations"],
        "sample": hourly.tail(5).reset_index().to_dict("records"),
    }

# ---------------------- Forecast Endpoint ----------------------
@app.get("/forecast")
def forecast():
    if app.state.hourly is None:
        return []

    return forecast_energy(app.state.hourly, hours_ahead=24)

# ---------------------- Planner Endpoint ----------------------
@app.get("/planner")
def planner():
    if app.state.hourly is None:
        return {"error": "Upload data first"}

    # Apply smart_planner (usage_level instead of clusters)
    app.state.hourly = smart_planner(app.state.hourly.dropna())

    # Return hourly data with usage levels
    return app.state.hourly.reset_index().to_dict("records")


# ---------------------- Budget Planner Endpoint ----------------------
@app.get("/budget-planner")
def budget_planner(budget: float, category: str = "total"):
    if app.state.hourly is None:
        return {"error": "Upload data first"}

    # Returns appliance-wise recommended hours and affordable usage levels
    return budget_based_planner(app.state.hourly, budget, category)


# ---------------------- Report Endpoint ----------------------
# ---------------------- Report Endpoint ----------------------
@app.get("/report")
def report():
    if not hasattr(app.state, "appliance_df") or app.state.appliance_df is None:
        return []

    raw_report = generate_appliance_report(app.state.appliance_df)

    frontend_report = [
        {
            "appliance": item["appliance"],
            "predicted_next_day_kwh": item["predicted_next_day_kwh"],
            "predicted_co2_kg": item["predicted_co2_kg"],
            "usage_cluster": item["usage_cluster"],
            "eco_score": item["eco_score"],
            "cost": item["cost"],
            "recommendation": item["recommendation"]
        }
        for item in raw_report
    ]

    return frontend_report
