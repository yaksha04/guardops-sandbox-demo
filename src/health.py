"""Tiny health check used by the GuardOps sandbox demo."""

import requests


def check(url: str = "https://example.com/health") -> str:
    """Return the URL the health check would call."""
    return f"{requests.__name__}:{url}"
