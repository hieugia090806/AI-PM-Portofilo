"""Functions about study plans. Uses relative imports from the same package."""
# TODO: import UNITS from .catalog and unit_level from .codes
pass


def missing_prerequisites(code, completed):
    """Return a sorted list of prerequisites of code that are not in completed."""
    # TODO: UNITS[code] raises KeyError for unknown units, which is what we want
    raise NotImplementedError("TODO: implement this")


def can_enrol(code, completed):
    """True if no prerequisite is missing and code is not already completed."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def total_credit_points(completed):
    """Return the sum of credit points of the completed units."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def units_by_level(codes):
    """Return {level: sorted list of codes}, with levels in ascending order."""
    # TODO
    raise NotImplementedError("TODO: implement this")
