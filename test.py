from main import compute_targets


def test_basic_distribution():
    schedule = {"A": 100, "B": 200, "C": 300}
    statuses = {
        "A": type("s", (), {"potential_power_output": 100})(),
        "B": type("s", (), {"potential_power_output": 200})(),
        "C": type("s", (), {"potential_power_output": 300})(),
    }

    result = compute_targets(schedule, statuses)

    # Proportional distribution should match the same ratios
    assert result == {"A": 100, "B": 200, "C": 300}


def test_with_missing_status():
    schedule = {"A": 100, "B": 200, "C": 300}
    statuses = {
        "A": type("s", (), {"potential_power_output": 100})(),
        "B": None,
        "C": type("s", (), {"potential_power_output": 300})(),
    }

    result = compute_targets(schedule, statuses)

    # Devices with missing status should get a smaller share (0 potential)
    assert result["B"] < result["C"]
    assert sum(result.values()) == sum(schedule.values())


def test_all_zero_potential():
    schedule = {"A": 100, "B": 200}
    statuses = {
        "A": type("s", (), {"potential_power_output": 0})(),
        "B": type("s", (), {"potential_power_output": 0})(),
    }
    result = compute_targets(schedule, statuses)
    # When all potentials are zero, we use the schedule itself
    assert result == schedule


def test_redistribution_fairness():
    schedule = {"A": 100, "B": 100}
    statuses = {
        "A": type("s", (), {"potential_power_output": 50})(),
        "B": type("s", (), {"potential_power_output": 150})(),
    }

    result = compute_targets(schedule, statuses)

    # B should get more power since it has more potential
    assert result["B"] > result["A"]
    assert abs(sum(result.values()) - sum(schedule.values())) <= 1
