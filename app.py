import streamlit as st
from calculations import calculate_taxed_income, calculate_tax
from typing import cast
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

import constants as const


def two_person_value_input(label1, label2, total_label, key, min_value=0, step=1):
    # Choose annual or monthly
    income_type = st.radio("Income Type", ["Annual", "Monthly"], key=key)
    # Allow user to input income data for two people
    person1_input = st.number_input(
        label1, min_value=min_value, step=step, key=f"{key}_person1"
    )
    person2_input = st.number_input(
        label2, min_value=min_value, step=step, key=f"{key}_person2"
    )
    total_input = person1_input + person2_input
    if income_type == "Annual":
        st.write(f"#### Total Monthly: ${total_input / 12:.2f}")
        st.write(f"#### Total Annual: ${total_input}")
    else:
        st.write(f"#### Total Monthly: ${total_input}")
        st.write(f"#### Total Annual: ${total_input * 12}")

    return person1_input, person2_input


st.set_page_config(page_title="Personal Finance Dashboard", layout="wide")
st.title("Personal Finance Dashboard")
st.write("---")

# Section to select state and filing status
r1c1, r1c2 = st.columns(2)
with r1c1.container(
    width="stretch",
    border=True,
    height="stretch",
    vertical_alignment="top",
    horizontal_alignment="left",
):
    filing_status_labels: dict[str, const.FilingStatus] = {
        "Single": "single",
        "Married": "married",
    }
    selected_label = st.selectbox(
        "Select Filing Status",
        list(filing_status_labels.keys()),
    )
    filing_status = cast(
        const.FilingStatus,
        filing_status_labels[selected_label],
    )
with r1c2.container(
    width="stretch", border=True, height="stretch", vertical_alignment="top"
):
    state_options: list[const.TaxState] = cast(
        list[const.TaxState],
        const.STATE_ABBREVIATIONS,
    )
    state = st.selectbox(
        "Select State",
        state_options,
    )

st.write("---")
col1, col2, col3, col4 = st.columns(4)
top_left_cell = col1.container(border=True, height="stretch", vertical_alignment="top")
with top_left_cell:
    st.header("Pre-Tax Income")
    person1_pretax_income, person2_pretax_income = two_person_value_input(
        "Person 1 Pre-Tax Income",
        "Person 2 Pre-Tax Income",
        "Pre-Tax Income",
        step=2500,
        key=1,
    )


top_middle_cell = col2.container(
    border=True, height="stretch", vertical_alignment="top"
)
with top_middle_cell:
    st.header(
        "Pre-Tax Investments",
        help="Include contributions to 401(k), Traditional IRA, etc.",
    )
    person1_pretax_invest, person2_pretax_invest = two_person_value_input(
        "Person 1 Pre-Tax Investments",
        "Person 2 Pre-Tax Investments",
        "Pre-Tax Investments",
        step=1000,
        key=2,
    )

top_right_cell = col3.container(border=True, height="stretch", vertical_alignment="top")
with top_right_cell:
    st.header(
        "Pre-Tax Deductions",
        help="Include contributions to health insurance, HSA, FSA, etc.",
    )
    two_person_value_input(
        "Person 1 Pre-Tax Deductions",
        "Person 2 Pre-Tax Deductions",
        "Pre-Tax Deductions",
        step=500,
        key=3,
    )
taxable_income1 = calculate_taxed_income(
    person1_pretax_income,
    person1_pretax_invest,
    0,
    state,
    filing_status,
)
taxable_income2 = calculate_taxed_income(
    person2_pretax_income,
    person2_pretax_invest,
    0,
    state,
    filing_status,
)
state_bracketed_tax1, state_tax1 = calculate_tax(taxable_income1, filing_status, state)
state_bracketed_tax2, state_tax2 = calculate_tax(taxable_income2, filing_status, state)
federal_bracketed_tax1, federal_tax1 = calculate_tax(
    taxable_income1, filing_status, "federal"
)
federal_bracketed_tax2, federal_tax2 = calculate_tax(
    taxable_income2, filing_status, "federal"
)
tax1 = state_tax1 + federal_tax1
tax2 = state_tax2 + federal_tax2
with col4.container(border=True, height="stretch", vertical_alignment="top"):
    st.header("Taxable Income")
    st.write(f"##### Person 1 Taxable Income: ${taxable_income1:.2f}")
    st.write(f"##### Person 2 Taxable Income: ${taxable_income2:.2f}")

    st.write("---")

    st.header("Tax Owed")
    st.write(f"##### Person 1 Tax Owed: ${tax1:.2f}")
    st.write(f"##### Person 2 Tax Owed: ${tax2:.2f}")

    st.write("---")

    post_tax_income1 = person1_pretax_income - tax1 - person1_pretax_invest
    post_tax_income2 = person2_pretax_income - tax2 - person2_pretax_invest
    st.header("Post-Tax Income")
    st.write(f"#### Person 1 Post-Tax Income: ${post_tax_income1:.2f}")
    st.write(f"#### Person 2 Post-Tax Income: ${post_tax_income2:.2f}")


col1, col2 = st.columns(2)
with col1.container(border=True, height="stretch", vertical_alignment="top"):
    st.header("Expenses")

    # Table with columns for expense name, category (needs, wants, savings), amount, and frequency (annually, monthly)
    st.write(
        "Add your expenses in the table below. Use the 'Needs', 'Wants', and 'Savings' categories to classify your expenses."
    )
    st.write(
        "For example, rent would be a 'Need', dining out would be a 'Want', and contributions to a savings account would be 'Savings'."
    )
    st.write(
        "The 'Frequency' column allows you to specify whether the expense is monthly or annual. This will help you understand your cash flow better."
    )
    expenses = st.data_editor(
        pd.DataFrame(
            columns=["Expense Name", "Category", "Amount", "Frequency"],
            data=[
                ["Rent", "Needs", 1500, "Monthly"],
                ["Groceries", "Needs", 400, "Monthly"],
                ["Dining Out", "Wants", 200, "Monthly"],
                ["Gym Membership", "Wants", 50, "Monthly"],
                ["Savings Account Contribution", "Savings", 500, "Monthly"],
            ],
        ),
        num_rows="dynamic",
    )

# Useful charts and visualizations
with col2.container(border=True, height="stretch", vertical_alignment="top"):
    st.header("Expense Breakdown")
    if not expenses.empty:
        category_totals = expenses.groupby("Category")["Amount"].sum()
        st.write(category_totals)
        # fig1, ax1 = plt.subplots()
        # ax1.pie(
        #     np.array(category_totals),
        #     labels=["Needs", "Wants", "Savings"],
        #     autopct="%1.1f%%",
        #     startangle=90,
        # )
        # ax1.axis("equal")
        category_totals.plot.pie(
            y="Amount",
            autopct="%1.1f%%",
        )
        st.pyplot(plt.gcf())
        # st.pyplot(fig1)
