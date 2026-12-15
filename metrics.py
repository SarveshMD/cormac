METRICS = {"requests_total": 0}

def record_request() -> None:
    METRICS["requests_total"] += 1
