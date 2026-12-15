def get_redis_key(short_code: str) -> str:
    return f"url:{short_code}"
