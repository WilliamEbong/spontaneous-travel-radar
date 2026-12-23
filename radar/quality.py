"""Which scan is good enough, and which of two is better. Standard library only: GitHub's health job installs nothing."""

MIN_COVERAGE_PCT = 80


def real_answers(health: dict) -> int:
    """Google's error-status page is counted as an answer by the collector, but it carries no fares."""
    return health.get("queries_answered", 0) - health.get("error_status_answers", 0)


def healthy(health: dict) -> bool:
    planned = health.get("queries_planned", 0)
    return not health.get("blocked") and planned > 0 and 100 * real_answers(health) >= MIN_COVERAGE_PCT * planned


def rank(latest: dict) -> tuple:
    """Sorts published scans: the newer day, then a scan of every city, then a healthy one, then the most answers."""
    health = latest["health"]
    return (latest["scan_date"], bool(health.get("full")), healthy(health),
            real_answers(health) / max(1, health.get("queries_planned", 0)))
