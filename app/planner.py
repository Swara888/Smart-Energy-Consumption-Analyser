import pandas as pd

RATE_PER_KWH = 6  # electricity cost per kWh

# ------------------------
# SMART PLANNER
# ------------------------
def smart_planner(hourly: pd.DataFrame) -> pd.DataFrame:
    df = hourly.copy()
    
    if "datetime" not in df.columns:
        df = df.reset_index()
    df["datetime"] = pd.to_datetime(df["datetime"])
    
    # Night usage feature (optional, can be used for insights later)
    df["night_usage"] = df["datetime"].dt.hour.apply(lambda h: 1 if h >= 22 or h <= 6 else 0)
    
    # Usage Level (Low / Medium / High)
    avg_kwh = df["total_kwh"].mean()
    df["usage_level"] = df["total_kwh"].apply(
        lambda x: "Low" if x < avg_kwh * 0.7 else ("High" if x > avg_kwh * 1.3 else "Medium")
    )
    
    return df


# ------------------------
# BUDGET-BASED PLANNER
# ------------------------
def budget_based_planner(df: pd.DataFrame, budget: float, category: str = "total"):
    data = df.copy()

    # Convert kWh → cost
    data["kitchen_cost"] = data["kitchen_kwh"] * RATE_PER_KWH
    data["laundry_cost"] = data["laundry_kwh"] * RATE_PER_KWH
    data["HVAC_lights_cost"] = data["HVAC_lights_kwh"] * RATE_PER_KWH
    data["other_cost"] = data["other_kwh"] * RATE_PER_KWH
    data["total_cost"] = data["total_kwh"] * RATE_PER_KWH

    cost_map = {
        "kitchen": "kitchen_cost",
        "laundry": "laundry_cost",
        "HVAC_lights": "HVAC_lights_cost",
        "other": "other_cost",
        "total": "total_cost"
    }

    cost_col = cost_map.get(category, "total_cost")

    # Sort Low usage first
    usage_order = {"Low": 0, "Medium": 1, "High": 2}
    data["priority"] = data["usage_level"].map(usage_order)
    data = data.sort_values(["priority", cost_col])

    remaining = budget
    selected = []
    for _, row in data.iterrows():
        if remaining >= row[cost_col]:
            remaining -= row[cost_col]
            selected.append(row)
        else:
            break

    result = pd.DataFrame(selected)

    # Calculate appliance-wise recommended hours
    appliance_watts = {"kitchen": 1.0, "laundry": 0.5, "HVAC_lights": 1.5, "other": 0.3}
    recommended_hours = {}
    if not result.empty:
        for app in appliance_watts:
            total_kwh = result[f"{app}_kwh"].sum()
            recommended_hours[app] = round(total_kwh / appliance_watts[app], 2)

    # Affordable usage levels
    affordable_levels = data.groupby("usage_level")["total_kwh"].sum().to_dict()

    return {
        "budget": budget,
        "category": category,
        "hours_allowed": len(result),
        "total_cost": round(budget - remaining, 2),
        "remaining_budget": round(remaining, 2),
        "recommended_hours_per_appliance": recommended_hours,
        "affordable_usage_levels": {level: round(kwh, 2) for level, kwh in affordable_levels.items()}
    }
