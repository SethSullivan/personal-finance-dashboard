from calculations import calculate_tax
from constants import (
    STATE_ABBREVIATIONS,
    TaxState,
    FilingStatus,
    TAX_BRACKETS,
    STANDARD_DEDUCTION,
)


def test_function():
    assert 1 + 1 == 2
    assert 2 * 2 == 4
    assert 10 / 2 == 5
    assert 5 - 3 == 2


def test_bracket1_federal_tax():
    income = TAX_BRACKETS["federal"]["single"][0][1]  # 12400
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert total_tax == income * TAX_BRACKETS["federal"]["single"][0][2]  # 10%
    assert (
        bracketed_tax["0.1"] == income * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10%
    assert len(bracketed_tax) == 2

    income = TAX_BRACKETS["federal"]["single"][1][1]  # 50400
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert (
        bracketed_tax["0.1"]
        == TAX_BRACKETS["federal"]["single"][0][1]
        * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10% on first 12400
    assert (
        bracketed_tax["0.12"]
        == (income - TAX_BRACKETS["federal"]["single"][0][1])
        * TAX_BRACKETS["federal"]["single"][1][2]
    )  # 12% on amount over 12400
    assert len(bracketed_tax) == 3

    income = TAX_BRACKETS["federal"]["single"][2][1]  # 105700
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert (
        bracketed_tax["0.1"]
        == TAX_BRACKETS["federal"]["single"][0][1]
        * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10% on first 12400
    assert (
        bracketed_tax["0.12"]
        == (
            TAX_BRACKETS["federal"]["single"][1][1]
            - TAX_BRACKETS["federal"]["single"][0][1]
        )
        * TAX_BRACKETS["federal"]["single"][1][2]
    )  # 12% on amount between 12400 and 50400
    assert (
        bracketed_tax["0.22"]
        == (income - TAX_BRACKETS["federal"]["single"][1][1])
        * TAX_BRACKETS["federal"]["single"][2][2]
    )  # 22% on amount over 50400
    assert len(bracketed_tax) == 4

    income = TAX_BRACKETS["federal"]["single"][3][1]  # 201775
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert (
        bracketed_tax["0.1"]
        == TAX_BRACKETS["federal"]["single"][0][1]
        * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10% on first 12400
    assert (
        bracketed_tax["0.12"]
        == (
            TAX_BRACKETS["federal"]["single"][1][1]
            - TAX_BRACKETS["federal"]["single"][0][1]
        )
        * TAX_BRACKETS["federal"]["single"][1][2]
    )  # 12% on amount between 12400 and 50400
    assert (
        bracketed_tax["0.22"]
        == (
            TAX_BRACKETS["federal"]["single"][2][1]
            - TAX_BRACKETS["federal"]["single"][1][1]
        )
        * TAX_BRACKETS["federal"]["single"][2][2]
    )  # 22% on amount between 50400 and 105700
    assert (
        bracketed_tax["0.24"]
        == (income - TAX_BRACKETS["federal"]["single"][2][1])
        * TAX_BRACKETS["federal"]["single"][3][2]
    )  # 24% on amount over 105700
    assert len(bracketed_tax) == 5

    income = TAX_BRACKETS["federal"]["single"][4][1]  # 256225
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert (
        bracketed_tax["0.1"]
        == TAX_BRACKETS["federal"]["single"][0][1]
        * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10% on first 12400
    assert (
        bracketed_tax["0.12"]
        == (
            TAX_BRACKETS["federal"]["single"][1][1]
            - TAX_BRACKETS["federal"]["single"][0][1]
        )
        * TAX_BRACKETS["federal"]["single"][1][2]
    )  # 12% on amount between 12400 and 50400
    assert (
        bracketed_tax["0.22"]
        == (
            TAX_BRACKETS["federal"]["single"][2][1]
            - TAX_BRACKETS["federal"]["single"][1][1]
        )
        * TAX_BRACKETS["federal"]["single"][2][2]
    )  # 22% on amount between 50400 and 105700
    assert (
        bracketed_tax["0.24"]
        == (
            TAX_BRACKETS["federal"]["single"][3][1]
            - TAX_BRACKETS["federal"]["single"][2][1]
        )
        * TAX_BRACKETS["federal"]["single"][3][2]
    )  # 24% on amount between 105700 and 201775
    assert (
        bracketed_tax["0.32"]
        == (income - TAX_BRACKETS["federal"]["single"][3][1])
        * TAX_BRACKETS["federal"]["single"][4][2]
    )  # 32% on amount over 201775
    assert len(bracketed_tax) == 6

    income = TAX_BRACKETS["federal"]["single"][5][1]  # 640600
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert (
        bracketed_tax["0.1"]
        == TAX_BRACKETS["federal"]["single"][0][1]
        * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10% on first 12400
    assert (
        bracketed_tax["0.12"]
        == (
            TAX_BRACKETS["federal"]["single"][1][1]
            - TAX_BRACKETS["federal"]["single"][0][1]
        )
        * TAX_BRACKETS["federal"]["single"][1][2]
    )  # 12% on amount between 12400 and 50400
    assert (
        bracketed_tax["0.22"]
        == (
            TAX_BRACKETS["federal"]["single"][2][1]
            - TAX_BRACKETS["federal"]["single"][1][1]
        )
        * TAX_BRACKETS["federal"]["single"][2][2]
    )  # 22% on amount between 50400 and 105700
    assert (
        bracketed_tax["0.24"]
        == (
            TAX_BRACKETS["federal"]["single"][3][1]
            - TAX_BRACKETS["federal"]["single"][2][1]
        )
        * TAX_BRACKETS["federal"]["single"][3][2]
    )  # 24% on amount between 105700 and 201775
    assert (
        bracketed_tax["0.32"]
        == (
            TAX_BRACKETS["federal"]["single"][4][1]
            - TAX_BRACKETS["federal"]["single"][3][1]
        )
        * TAX_BRACKETS["federal"]["single"][4][2]
    )  # 32% on amount between 201775 and 256225
    assert (
        bracketed_tax["0.35"]
        == (income - TAX_BRACKETS["federal"]["single"][4][1])
        * TAX_BRACKETS["federal"]["single"][5][2]
    )  # 35% on amount between 256225 and 640600
    assert len(bracketed_tax) == 7


def test_intermediate_bracket_income_federal_tax():
    income = 30000
    taxable_income = income
    bracketed_tax, total_tax = calculate_tax(taxable_income, "single", "federal")
    assert (
        bracketed_tax["0.1"]
        == TAX_BRACKETS["federal"]["single"][0][1]
        * TAX_BRACKETS["federal"]["single"][0][2]
    )  # 10% on first 12400
    assert (
        bracketed_tax["0.12"]
        == (income - TAX_BRACKETS["federal"]["single"][0][1])
        * TAX_BRACKETS["federal"]["single"][1][2]
    )  # 12% on amount over 12400
    assert len(bracketed_tax) == 2
    assert total_tax == bracketed_tax["0.1"] + bracketed_tax["0.12"]
