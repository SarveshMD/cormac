def resolve_url(short_code: str, store: dict[str, str]) -> str | None:
    url = store.get(short_code)
    # BUG: accidentally returning None instead of url
    return None
