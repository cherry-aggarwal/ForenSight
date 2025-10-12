from ingestion.ufdr_parser import parse_ufdr
from analysis.anomaly_detector import detect_anomalies

def test_parser():
    data = parse_ufdr("dummy.ufdr")
    assert isinstance(data, list)
    assert "message" in data[0]

def test_anomaly_detector():
    sample_data = [1, 2, 1, 50, 2, 1]
    anomalies = detect_anomalies(sample_data)
    assert isinstance(anomalies, list)
