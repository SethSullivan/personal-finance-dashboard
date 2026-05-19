from typing import Literal, get_args

TaxState = Literal[
    "federal",
    "AL",
    "AK",
    "AZ",
    "AR",
    "CA",
    "CO",
    "CT",
    "DE",
    "FL",
    "GA",
    "HI",
    "ID",
    "IL",
    "IN",
    "IA",
    "KS",
    "KY",
    "LA",
    "ME",
    "MD",
    "MA",
    "MI",
    "MN",
    "MS",
    "MO",
    "MT",
    "NE",
    "NV",
    "NH",
    "NJ",
    "NM",
    "NY",
    "NC",
    "ND",
    "OH",
    "OK",
    "OR",
    "PA",
    "RI",
    "SC",
    "SD",
    "TN",
    "TX",
    "UT",
    "VT",
    "VA",
    "WA",
    "WV",
    "WI",
    "WY",
]
FilingStatus = Literal["single", "married"]

# Exclude "federal" from state abbreviations
STATE_ABBREVIATIONS = list(get_args(TaxState))[1:]
STATE_ABBREVIATIONS = ["DE"]  # For testing purposes, only include DE

TAX_BRACKETS = {
    "federal": {
        "single": [
            (0, 12400, 0.10),
            (12400, 50400, 0.12),
            (50400, 105700, 0.22),
            (105700, 201775, 0.24),
            (201775, 256225, 0.32),
            (256225, 640600, 0.35),
            (640600, float("inf"), 0.37),
        ],
        "married": [
            (0, 23850, 0.10),
            (23850, 96950, 0.12),
            (96950, 206700, 0.22),
            (206700, 394600, 0.24),
            (394600, 501050, 0.32),
            (501050, 751600, 0.35),
            (751600, float("inf"), 0.37),
        ],
    },
    "DE": {
        "single": [
            (0, 2000, 0.022),
            (2001, 5000, 0.039),
            (5001, 10000, 0.048),
            (10001, 20000, 0.052),
            (20001, 25000, 0.055),
            (25001, float("inf"), 0.066),
        ],
        "married": [
            (0, 2000, 0.022),
            (2001, 5000, 0.039),
            (5001, 10000, 0.048),
            (10001, 20000, 0.052),
            (20001, 25000, 0.055),
            (25001, float("inf"), 0.066),
        ],
    },
}

STANDARD_DEDUCTION = {
    "federal": {
        "single": 15750,
        "married": 32200,
    },
    "DE": {
        "single": 3250,
        "married": 6500,
    },
}
