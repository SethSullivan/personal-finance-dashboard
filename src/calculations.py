from __future__ import annotations
import constants as const
from typing import Literal
from numbers import Number


class JointMoney:
    def __init__(self, person1: float, person2: float, frequency: str):
        self.person1 = person1
        self.person2 = person2
        self.frequency = frequency

    @property
    def total_monthly(self):
        return self.person1_monthly + self.person2_monthly

    @property
    def total_annual(self):
        return self.person1_annual + self.person2_annual

    @property
    def person1_monthly(self):
        return self.person1 / 12 if self.frequency == "Annual" else self.person1

    @property
    def person2_monthly(self):
        return self.person2 / 12 if self.frequency == "Annual" else self.person2

    @property
    def person1_annual(self):
        return self.person1 if self.frequency == "Annual" else self.person1 * 12

    @property
    def person2_annual(self):
        return self.person2 if self.frequency == "Annual" else self.person2 * 12

    def __sub__(self, other: "JointMoney" | Number) -> "JointMoney":
        if isinstance(other, JointMoney):
            assert self.frequency == other.frequency, (
                "Frequencies must match for subtraction"
            )
            return JointMoney(
                self.person1 - other.person1,
                self.person2 - other.person2,
                self.frequency,
            )
        elif isinstance(other, Number):
            return JointMoney(
                self.person1 - other, self.person2 - other, self.frequency
            )
        else:
            raise TypeError(
                f"Unsupported operand type(s) for +: 'JointMoney' and '{type(other).__name__}'"
            )

    def __add__(self, other: "JointMoney" | Number) -> "JointMoney":
        if isinstance(other, JointMoney):
            assert self.frequency == other.frequency, (
                "Frequencies must match for addition"
            )
            return JointMoney(
                self.person1 + other.person1,
                self.person2 + other.person2,
                self.frequency,
            )
        elif isinstance(other, Number):
            return JointMoney(
                self.person1 + other, self.person2 + other, self.frequency
            )
        else:
            raise TypeError(
                f"Unsupported operand type(s) for +: 'JointMoney' and '{type(other).__name__}'"
            )


def calculate_taxed_income(
    pretax_income: JointMoney,
    pretax_invest: JointMoney,
    pretax_deductions: JointMoney,
    state: const.TaxState,
    filing_status: const.FilingStatus,
) -> JointMoney:
    taxable_income = (
        pretax_income
        - pretax_invest
        - pretax_deductions
        - const.STANDARD_DEDUCTION[state][filing_status]
        - const.STANDARD_DEDUCTION["federal"][filing_status]
    )
    return taxable_income


# TODO Make this more accurate (social security, city, medicare, etc.)
def calculate_tax(
    income: float,
    filing_status: Literal["single", "married"],
    state: const.TaxState,
) -> tuple[dict[str, float], float]:
    bracketed_tax = {}
    for bracket in const.TAX_BRACKETS[state][filing_status]:
        if income >= bracket[1]:
            # b1 - b0 is the amount of income in that bracket,
            # b2 is the tax rate for that bracket
            bracketed_tax[str(bracket[2])] = (bracket[1] - bracket[0]) * bracket[2]
        else:
            bracketed_tax[str(bracket[2])] = (income - bracket[0]) * bracket[2]
            break
    tax = sum(bracketed_tax.values())
    return bracketed_tax, tax


def get_annual_leftover_income(post_tax_income1, post_tax_income2, expense_df):
    total_expenses = 0
    for index, row in expense_df.iterrows():
        if row["Frequency"] == "Monthly":
            total_expenses += row["Amount"] * 12
        else:
            total_expenses += row["Amount"]
    leftover_income = post_tax_income1 + post_tax_income2 - total_expenses
    return leftover_income
