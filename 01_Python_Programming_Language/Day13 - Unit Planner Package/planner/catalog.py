"""Unit catalog data (given, no TODOs here).

Each unit: code -> {"name": str, "credit_points": float, "prerequisites": list of codes}
"""

UNITS = {
    "COS10009": {"name": "Introduction to Programming", "credit_points": 12.5, "prerequisites": []},
    "COS20007": {"name": "Object Oriented Programming", "credit_points": 12.5, "prerequisites": ["COS10009"]},
    "INF10025": {"name": "Data Management and Analytics", "credit_points": 12.5, "prerequisites": []},
    "COS30082": {"name": "Applied Machine Learning", "credit_points": 12.5,
                 "prerequisites": ["COS20007", "INF10025"]},
    "COS40005": {"name": "Computing Technology Project A", "credit_points": 12.5,
                 "prerequisites": ["COS30082"]},
    "COS40007": {"name": "Artificial Intelligence for Engineering", "credit_points": 12.5,
                 "prerequisites": ["COS30082"]},
}
