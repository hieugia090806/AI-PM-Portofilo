"""Run with: python -m planner [COMPLETED_CODE ...]   (given, no TODOs here)"""
import sys

from .catalog import UNITS
from .codes import is_valid_code, unit_level
from .plan import can_enrol, missing_prerequisites, total_credit_points


def main(argv):
    completed = {code.upper() for code in argv if is_valid_code(code.upper())}
    completed |= {"COS10009", "COS20007"}  # pretend these first year units are done
    print("Completed:", ", ".join(sorted(completed)))
    for code, unit in UNITS.items():
        if code in completed:
            continue
        if can_enrol(code, completed):
            status = "✅ can enrol"
        else:
            status = "❌ missing: " + ", ".join(missing_prerequisites(code, completed))
        print(f"{code} {unit['name']}   level {unit_level(code)}  {status}")
    print("Total credit points completed:", total_credit_points(completed))


if __name__ == "__main__":
    main(sys.argv[1:])
