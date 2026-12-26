def search(semantic, lexical):
    """Return confirmed properties in retrieval order."""
    try:
        candidates = semantic()
    except TimeoutError:
        candidates = lexical()
    return [row for row in candidates if row.get("available") is True]
