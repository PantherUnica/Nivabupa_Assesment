"""Q2: route the inbox. Muskan Chandani, BE22B031. Standard library only.

Run: python BE22B031_Muskan_Chandani.py   (runs the tests, then prints results at each threshold)
Do not run with python -O: that strips the assert-based tests.
"""
import csv
import io

CATEGORIES = ("CLAIM", "REFUND", "POLICY_CHANGE")

# Launch policy: minimum confidence per predicted category. None = always manual.
LAUNCH_POLICY = {"CLAIM": 0.75, "REFUND": None, "POLICY_CHANGE": 0.70}

SAMPLE = """email_id,subject,true_category,predicted_category,confidence
E01,Claim rejected for my mother's surgery,CLAIM,CLAIM,0.97
E02,Status of my cashless claim,CLAIM,CLAIM,0.93
E03,Why was my claim only partly settled?,CLAIM,CLAIM,0.91
E04,Documents sent but claim still pending,CLAIM,CLAIM,0.88
E05,Hospital says claim not approved yet,CLAIM,CLAIM,0.84
E06,Need my claim settlement letter,CLAIM,CLAIM,0.76
E07,Update bank account for claim payout,CLAIM,POLICY_CHANGE,0.62
E08,Premium refund after cancelling policy,REFUND,REFUND,0.95
E09,Refund the amount deducted from my claim,CLAIM,REFUND,0.92
E10,Paid premium twice please refund,REFUND,REFUND,0.89
E11,When will I get my claim reimbursement?,CLAIM,REFUND,0.86
E12,Refund not received after free-look cancellation,REFUND,REFUND,0.81
E13,Amount debited twice from my account,REFUND,CLAIM,0.71
E14,Refund of extra premium after age correction,REFUND,REFUND,0.80
E15,Change nominee to my wife,POLICY_CHANGE,POLICY_CHANGE,0.94
E16,Update address on my policy,POLICY_CHANGE,POLICY_CHANGE,0.90
E17,Increase sum insured at renewal,POLICY_CHANGE,POLICY_CHANGE,0.83
E18,I want to cancel my policy,POLICY_CHANGE,REFUND,0.78
E19,Correct spelling of my name on policy,POLICY_CHANGE,POLICY_CHANGE,0.74
E20,Intimation for planned knee surgery,CLAIM,CLAIM,0.68
E21,Refund after removing a member from policy,REFUND,POLICY_CHANGE,0.65
E22,Add my newborn to the family floater,POLICY_CHANGE,POLICY_CHANGE,0.58
E23,Settled claim amount is wrong,CLAIM,CLAIM,
E24,Auto-debit happened after cancellation,REFUND,CLAIM,0.55
"""


def parse_confidence(value):
    """Return the confidence as a float in [0, 1], or None if blank or invalid."""
    try:
        confidence = float(value)
    except (TypeError, ValueError):
        return None
    return confidence if 0.0 <= confidence <= 1.0 else None  # NaN fails both checks


def route_by_category(rows, thresholds):
    """Route each email using the threshold for its predicted category.

    An email is auto-routed when its confidence is at or above that threshold.
    Blank or invalid confidence, an unknown category, or a None threshold
    sends it to the manual queue. A misroute is only counted when auto-routed.
    A threshold outside 0 to 1 (or NaN) raises ValueError.
    """
    for category, threshold in thresholds.items():
        if threshold is not None and not 0.0 <= threshold <= 1.0:  # also rejects NaN
            raise ValueError(f"{category} threshold must be between 0 and 1, got {threshold}")
    result = {
        "auto_routed": 0,
        "wrong_team": 0,
        "manual_queue": 0,
        "by_predicted": {c: {"auto_routed": 0, "correct": 0} for c in thresholds},
    }
    for row in rows:
        predicted = row["predicted_category"]
        confidence = parse_confidence(row["confidence"])
        threshold = thresholds.get(predicted)
        if confidence is None or threshold is None or confidence < threshold:
            result["manual_queue"] += 1
            continue
        result["auto_routed"] += 1
        team = result["by_predicted"][predicted]
        team["auto_routed"] += 1
        if predicted == row["true_category"]:
            team["correct"] += 1
        else:
            result["wrong_team"] += 1
    return result


def route(rows, threshold):
    """Route every email with one confidence threshold for all categories."""
    return route_by_category(rows, dict.fromkeys(CATEGORIES, threshold))


def run_tests():
    def email(true, predicted, confidence):
        return {"true_category": true, "predicted_category": predicted,
                "confidence": confidence}

    # Test 1: confidence equal to the threshold must auto-route (">=" not ">").
    r = route([email("REFUND", "REFUND", "0.80")], 0.8)
    assert r["auto_routed"] == 1 and r["manual_queue"] == 0, r

    # Test 2: blank confidence must go manual, even at threshold 0.
    r = route([email("CLAIM", "CLAIM", "")], 0.0)
    assert r["manual_queue"] == 1 and r["auto_routed"] == 0, r

    # Non-numeric, NaN and out-of-range confidence go manual.
    bad = [email("CLAIM", "CLAIM", v) for v in ("high", "nan", "1.5", None)]
    assert route(bad, 0.0)["manual_queue"] == 4

    # Empty input: all zeros, every category still listed.
    r = route([], 0.5)
    assert (r["auto_routed"], r["wrong_team"], r["manual_queue"]) == (0, 0, 0)
    assert set(r["by_predicted"]) == set(CATEGORIES)

    # Grouped by predicted category; wrong counted only when auto-routed.
    r = route([email("CLAIM", "REFUND", "0.9"), email("CLAIM", "REFUND", "0.1")], 0.5)
    assert r["by_predicted"]["REFUND"] == {"auto_routed": 1, "correct": 0}
    assert r["by_predicted"]["CLAIM"] == {"auto_routed": 0, "correct": 0}
    assert (r["wrong_team"], r["manual_queue"]) == (1, 1)

    # Unknown category, and a category switched off in the policy, go manual.
    assert route([email("CLAIM", "OTHER", "0.99")], 0.5)["manual_queue"] == 1
    r = route_by_category([email("REFUND", "REFUND", "1.0")], LAUNCH_POLICY)
    assert r["manual_queue"] == 1

    # A new category added only to the policy is counted, not a crash.
    r = route_by_category([email("COMPLAINT", "COMPLAINT", "0.9")], {"COMPLAINT": 0.8})
    assert r["by_predicted"]["COMPLAINT"] == {"auto_routed": 1, "correct": 1}

    # An invalid threshold is rejected, in route and in a policy.
    for t in (float("nan"), -0.1, 1.1):
        try:
            route_by_category([], {"CLAIM": t})
        except ValueError:
            continue
        raise AssertionError(f"threshold {t} was accepted")


def report(label, result):
    print(f"{label}: auto_routed={result['auto_routed']} "
          f"wrong_team={result['wrong_team']} manual_queue={result['manual_queue']}")
    for category, team in result["by_predicted"].items():
        print(f"    {category:<13} auto_routed={team['auto_routed']:>2}  "
              f"correct={team['correct']:>2}")


def main():
    run_tests()
    print("All tests passed.\n")
    rows = list(csv.DictReader(io.StringIO(SAMPLE)))
    for threshold in (0.6, 0.7, 0.8, 0.9):
        result = route(rows, threshold)
        assert result["auto_routed"] + result["manual_queue"] == len(rows)
        report(f"threshold {threshold}", result)
    report("launch policy (CLAIM 0.75, POLICY_CHANGE 0.70, REFUND manual)",
           route_by_category(rows, LAUNCH_POLICY))


if __name__ == "__main__":
    main()
