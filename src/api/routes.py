from fastapi import APIRouter
from ..analysis.anomaly_detector import detect_anomalies_chats
from ..visualization.charts import generate_activity_charts

router = APIRouter()

@router.get("/anomaly")
def anomaly_detection():
    """Detect anomalies in local chat data."""
    try:
        anomalies = detect_anomalies_chats()
        return {"anomalies": anomalies}
    except Exception as e:
        return {"error": str(e)}


@router.get("/chart")
def chart(charts: str = Query("line")):  # default chart is line
    chart_types = charts.split(",")  # support multiple charts like charts=line,bar
    paths = []

    for chart_type in chart_types:
        path = generate_activity_charts(chart_type)  # pass chart type to your function
        paths.append(path)

    return JSONResponse({"charts": paths})