from uuid import uuid4

def resolve_url(short_code: str, store: dict[str, str]) -> str | None:
    url = store.get(short_code)
    # BUG: accidentally returning None instead of url
    return url

def add_url(original_url: str, store: dict[str, str]) -> str | None:
    short_code = str(uuid4())
    store[short_code] = original_url
    return short_code
