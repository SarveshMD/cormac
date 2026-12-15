# rate limiter helper
def is_allowed(client_id: str, counts: dict[str, int], limit: int = 120) -> bool:
    return counts.get(client_id, 0) < limit
