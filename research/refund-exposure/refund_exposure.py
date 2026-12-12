"""SCOR AI field note 01. Python 3.9+, standard library only. Synthetic data."""
import csv
import sys

TIERS = (20, 200, 2000)
COUNTS = (9000, 900, 100)
ERRORS = {"small": (100, 0, 0), "proportional": (90, 9, 1), "large": (0, 0, 100)}
THRESHOLD = 250


def measure(distribution, gate, catch):
    """Count the dollar value of incorrect approvals, ignoring recovery and fees."""
    assert sum(distribution) == 100
    gross = reviewed = flagged = total = 0
    for amount, count, wrong in zip(TIERS, COUNTS, distribution):
        assert 0 <= wrong <= count
        for index in range(count):
            total += 1
            is_wrong = index < wrong
            needs_review = amount > gate
            reviewed += needs_review
            gross += amount * is_wrong
            flagged += amount * is_wrong * needs_review
    assert total == 10_000
    return reviewed, gross, round(gross - catch * flagged, 2)


def rows():
    for name, wrong in ERRORS.items():
        for gate in (100, THRESHOLD, 2000):
            for catch in (0.0, 0.9, 1.0):
                yield (name, gate, catch, *measure(wrong, gate, catch))


if __name__ == "__main__":
    assert [measure(e, THRESHOLD, 1) for e in ERRORS.values()] == [
        (100, 2000, 2000), (100, 5600, 3600), (100, 200000, 0)]
    assert measure(ERRORS["large"], THRESHOLD, 0.9)[2] == 20000
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("placement", "threshold_usd", "review_recall", "review_count",
                     "incorrect_value_usd", "expected_remaining_usd"))
    writer.writerows(rows())
