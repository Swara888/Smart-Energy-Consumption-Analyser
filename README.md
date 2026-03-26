# Smart Energy Consumption Analyzer

**AI-Powered Energy Monitoring & Forecasting System**

---

## 📌 Project Overview
The **Smart Energy Consumption Analyzer** is a Python-based system designed to monitor, analyze, and optimize energy consumption. It leverages **machine learning, anomaly detection, and predictive analytics** to help households or organizations understand usage patterns, detect anomalies, and plan efficient energy strategies.

This project demonstrates **data preprocessing, ML-based forecasting, anomaly detection**, and **FastAPI backend integration**, making it resume-ready for AI/ML, backend, or data engineering roles.

---

## 🎯 Problem Statement
- Energy consumption data is often **raw and unstructured**, making it difficult to interpret.  
- Users lack visibility into **high-cost appliances** or peak usage times.  
- **Anomalies** (unexpected spikes) can go unnoticed, leading to inefficiency.  
- **Budgeting and planning** energy usage is often manual or unavailable.

---

## ✅ Solution
- Load and clean energy datasets automatically.  
- Aggregate energy usage hourly and calculate **costs per appliance**.  
- Detect anomalies using **Isolation Forest**.  
- Forecast next 24-hour energy consumption using **Linear Regression**.  
- Provide **appliance-wise reports, usage clusters, eco-scores**, and recommendations.  
- Offer **smart planning and budget-based optimization**.  
- Expose functionality via a **FastAPI backend** with endpoints for upload, forecast, report, and planner.

---

## 🧩 Key Features
- **Anomaly Detection:** Identify unusual energy spikes.  
- **Hourly Energy Forecast:** Predict next-day consumption.  
- **Appliance-wise Analysis:** Cost, eco-score, and recommendations.  
- **Smart Planner:** Categorize usage into Low / Medium / High.  
- **Budget-Based Planner:** Suggest appliance-wise energy consumption based on budget.  
- **Real-Time Insights:** Detect night-time wastage, peak hours, and high-cost appliances.  
- **FastAPI Backend:** Upload data, forecast, plan, and generate reports via API endpoints.

---

## 🛠️ Tech Stack
- **Language:** Python 3  
- **Framework:** FastAPI  
- **Libraries:** pandas, numpy, scikit-learn, uvicorn  
- **Concepts:**  
  - Data preprocessing & aggregation  
  - Anomaly detection (Isolation Forest)  
  - Linear regression for energy prediction  
  - Cost calculation & appliance-level analytics  
  - Backend API development & CORS handling

---

## ⚙️ API Endpoints

| Endpoint           | Method | Description                                         |
|-------------------|--------|-----------------------------------------------------|
| `/upload`          | POST   | Upload energy dataset & receive processed insights |
| `/forecast`        | GET    | Get next 24-hour energy forecast                    |
| `/report`          | GET    | Get appliance-wise report with recommendations     |
| `/planner`         | GET    | Get hourly usage categorized as Low/Medium/High    |
| `/budget-planner`  | GET    | Get budget-based appliance recommendations         |

---

## 📂 Project Structure

mart-Energy-Consumption-Analyser/
├── app/
│ ├── anomaly.py # Anomaly detection using Isolation Forest
│ ├── forecasting.py # Appliance-wise report & energy forecast
│ ├── planner.py # Smart planner & budget-based recommendations
│ ├── preprocess.py # Data loading, aggregation, cost calculation, insights
│ ├── main.py # FastAPI app and endpoints
├── uploads/ # Uploaded energy CSV files
├── energy_data.csv # Sample dataset
├── requirements.txt # Python dependencies
└── README.md


---

## ▶️ How to Run
1. **Clone the repository:**
```bash
git clone <repo_link>
cd Smart-Energy-Consumption-Analyser
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run FastAPI server:**
```bash
uvicorn app.main:app --reload
```

4. Access API docs: http://127.0.0.1:8000/docs

5. Upload dataset via /upload endpoint to generate insights and reports.


## Testing & Validation
Hourly aggregation and cost calculation ensure reliable inputs.
Anomaly detection highlights unexpected spikes.
Appliance-wise forecast validated using historical data.
Budget and smart planners provide actionable recommendations.
Modules designed for unit testing.

##  Future Enhancements
Real-time monitoring dashboard with visualization.
Support IoT energy meters for live data ingestion.
Advanced ML models (LSTM, ensemble methods).
Automated alerts for anomalies or high usage.

## Learning Outcomes
End-to-end energy data pipeline from raw data to actionable insights.
Anomaly detection, forecasting, and planning with Python ML libraries.
Backend development with FastAPI, including file uploads and CORS.
Modular, testable, and maintainable code suitable for production.

## Data Flow Diagram

Raw CSV Data
     │
     ▼
Data Preprocessing & Aggregation
     │
     ▼
Anomaly Detection (Isolation Forest)
     │
     ▼
Forecasting (Linear Regression)
     │
     ▼
Smart Planner & Budget Recommendations
     │
     ▼
Appliance-wise Reports & Insights
