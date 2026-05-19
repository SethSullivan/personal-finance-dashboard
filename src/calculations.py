import constants as const


def calculate_taxed_income(
    pretax_income,
    pretax_invest,
    pretax_deductions,
    state: const.TaxState,
    filing_status: const.FilingStatus,
):
    taxable_income = (
        pretax_income
        - pretax_invest
        - pretax_deductions
        - const.STANDARD_DEDUCTION[state][filing_status]
        - const.STANDARD_DEDUCTION["federal"][filing_status]
    )
    return max(0, taxable_income)


def calculate_tax(income, filing_status, state: const.TaxState):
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
