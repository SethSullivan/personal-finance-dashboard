import streamlit as st
import pandas as pd
from calculations import calculate_taxed_income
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
with r1c1:
    filing_status = st.selectbox(
        "Select Filing Status",
        ["Single", "Married"],
    )
with r1c2:
    state = st.selectbox(
        "Select State",
        const.STATE_ABBREVIATIONS,
    )
col1, col2, col3 = st.columns(3)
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

bottom_left_cell = col1.container(
    border=True, height="stretch", vertical_alignment="top"
)
taxable_income1 = calculate_taxed_income(
    person1_pretax_income,
    person1_pretax_invest,
    0,
    "DE",
    "single",
)
taxable_income2 = calculate_taxed_income(
    person2_pretax_income,
    person2_pretax_invest,
    0,
    "DE",
    "single",
)
with bottom_left_cell:
    st.header("Post-Tax Income")
