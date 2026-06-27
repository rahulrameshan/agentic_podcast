def test_dependency_imports() -> None:
    import agents
    import bs4
    import fastapi
    import feedparser
    import httpx
    import markdownify
    import mcp
    import pydantic
    import structlog

    assert agents
    assert bs4
    assert fastapi
    assert feedparser
    assert httpx
    assert markdownify
    assert mcp
    assert pydantic
    assert structlog
