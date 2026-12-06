"""Day 08: Grade analytics with NumPy (Phase 1 milestone).

scores: (students, units) float array, np.nan = not attempted. credits: (units,) credit points.
Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

GRADES = np.array(["N", "P", "C", "D", "HD"])


def missing_count_per_unit(scores):
    """How many students have no score (nan) in each unit: shape (units,)."""
    # TODO: np.isnan
    raise NotImplementedError("TODO: implement this")


def fill_with_unit_mean(scores):
    """A copy where each nan is replaced by its unit's mean (np.nanmean along axis 0), rounded to 1 decimal."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def weighted_average(scores, credits):
    """Each student's credit-weighted average (WAM) over the units they attempted, rounded to 2.

    WAM = sum(score * credit) / sum(credit), ignoring nan scores (and their credits).
    """
    # TODO: mask = ~np.isnan(scores); use np.where to replace nan by 0
    raise NotImplementedError("TODO: implement this")


def z_scores(scores):
    """Standardise each unit (column): (x - nanmean) / nanstd, rounded to 3. nan stays nan."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def letter_grades(wam):
    """Swinburne grades for an array of WAMs: HD >= 80, D >= 70, C >= 60, P >= 50, else N.
    Use np.select (or np.digitize with GRADES). Returns an array of strings."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ranks(wam):
    """Rank of each student, 1 = highest WAM (use argsort twice, or argsort of -wam)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def grade_distribution(wam):
    """Counts of N, P, C, D, HD (in that order) with np.histogram and bins [0, 50, 60, 70, 80, 100.01]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def pass_rate_per_unit(scores):
    """% of students with a score who scored >= 50, per unit, rounded to 1 (nan scores are not counted at all)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def percentile_report(wam):
    """Dict {'p25', 'p50', 'p75', 'p90'} of the WAMs, each rounded to 2."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = np.random.default_rng(8)
    s = np.clip(rng.normal(68, 12, (10, 4)), 0, 100).round(1)
    s[2, 1] = np.nan
    w = weighted_average(s, np.array([12.5, 12.5, 25, 12.5]))
    print(w, letter_grades(w), ranks(w), sep="\n")
