from src.health import check


def test_health_uses_requests() -> None:
    assert check().startswith("requests:")
