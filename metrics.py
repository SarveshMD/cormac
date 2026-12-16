METRICS = {"requests_total": 0}

def record_request() -> None:
    METRICS["requests_total"] += 1

def get_metrics_summary() -> dict[str, int]:
    return dict(METRICS)

def delete_metrics() -> None:
    METRICS["requests_total"] = 0
