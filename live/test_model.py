from model import build

AT = "2026-12-31T02:28:00+00:00"


def sample(**kw):
    base = {"at": AT, "slots": {"lake": {"active": True, "behind_bytes": 2048}}, "writer_lag_messages": 0,
            "writer": {"last_commit": "2026-12-31T02:27:59+00:00"},
            "freshness": {"changelog": 1.0, "orders": 2.0, "payments": 2.0, "customers": 3.0}, "errors": []}
    base.update(kw)
    return base


def test_healthy():
    m = build(sample())
    assert not m["incident"] and m["cause"] is None
    assert m["headline"].startswith("All 3 tables are current")
    assert all(s["w"] == "Healthy" for s in m["stages"])


def test_catalog_down_points_at_writer_and_names_the_catalog():
    m = build(sample(writer_lag_messages=41200, errors=["lake: OperationalError: connection to 127.0.0.1:15433 refused"],
                     freshness={"changelog": 840, "orders": 840, "payments": 840, "customers": 840}))
    assert m["cause"] == "writer"
    assert "catalog database" in m["headline"] and m["headline"].startswith("All 3 tables are 14 min behind")
    by = {s["id"]: s["w"] for s in m["stages"]}
    assert by == {"postgres": "Healthy", "capture": "Healthy", "kafka": "Holding", "writer": "Stuck", "mirrors": "Waiting"}


def test_stalled_writer_without_errors():
    m = build(sample(writer_lag_messages=900, writer={"last_commit": "2026-12-31T02:26:00+00:00"},
                     freshness={"changelog": 120, "orders": 120, "payments": 120, "customers": 120}))
    assert m["cause"] == "writer" and "hasn't committed for 2 min" in m["headline"]


def test_capture_down_makes_everything_after_it_wait():
    m = build(sample(slots={"lake": {"active": False, "behind_bytes": 5 << 20}},
                     freshness={"changelog": 60, "orders": 60, "payments": 60, "customers": 60}))
    assert m["cause"] == "capture"
    assert [s["w"] for s in m["stages"]] == ["Healthy", "Stuck", "Waiting", "Waiting", "Waiting"]


def test_mirrors_behind_while_changelog_current():
    m = build(sample(freshness={"changelog": 1.0, "orders": 90, "payments": 90, "customers": 90}))
    assert m["cause"] == "mirrors" and "mirrors" in m["headline"]


def test_postgres_down_is_the_cause_even_if_others_complain():
    m = build(sample(errors=["source: OperationalError: connection refused", "capture: URLError: refused"]))
    assert m["cause"] == "postgres"


def test_metrics_endpoint_down_is_not_a_stuck_capture():
    m = build(sample(errors=["capture: URLError: <urlopen error [Errno 111] Connection refused>"]))
    assert m["cause"] is None and not m["incident"]


def test_estimated_freshness_says_at_least():
    m = build(sample(estimated=True, writer_lag_messages=None, errors=["lake: OperationalError: port 15433 refused"],
                     freshness={"changelog": 90, "orders": 90, "payments": 90, "customers": 90}))
    assert "at least 2 min behind" in m["headline"] and "catalog database" in m["headline"]
    kafka = next(s for s in m["stages"] if s["id"] == "kafka")
    assert kafka["v"] == "unknown" and kafka["w"] == "Holding"
