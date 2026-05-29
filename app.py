import streamlit as st
from calculations import calculate_taxed_income, calculate_tax
from typing import cast
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

import constants as const


def two_person_value_input(label1, label2, default_value, key, min_value=0, step=1):
    # Choose annual or monthly
    income_type = st.radio("Income Type", ["Annual", "Monthly"], key=key)
    # Allow user to input income data for two people
    person1_input = st.number_input(
        label1,
        value=default_value,
        min_value=min_value,
        step=step,
        key=f"{key}_person1",
    )
    person2_input = st.number_input(
        label2,
        value=default_value,
        min_value=min_value,
        step=step,
        key=f"{key}_person2",
    )
    total_input = person1_input + person2_input
    if income_type == "Annual":
        st.write(f"#### Total Monthly: ${total_input / 12:.2f}")
        st.write(f"#### Total Annual: ${total_input}")
    else:
        st.write(f"#### Total Monthly: ${total_input}")
        st.write(f"#### Total Annual: ${total_input * 12}")

    return person1_input, person2_input


def get_annual_leftover_income(post_tax_income1, post_tax_income2, expense_df):
    total_expenses = 0
    for index, row in expense_df.iterrows():
        if row["Frequency"] == "Monthly":
            total_expenses += row["Amount"] * 12
        else:
            total_expenses += row["Amount"]
    leftover_income = post_tax_income1 + post_tax_income2 - total_expenses
    return leftover_income


# def df_on_change():
#     # df_editor comes with {'edited_rows': {}, 'added_rows':[], and "deleted_rows":[]}
#     # Need to handle each one to update the table
#     state = st.session_state["df_editor"]
#     for index, updates in state["edited_rows"].items():
#         st.session_state["expense_df"].loc[
#             st.session_state["expense_df"].index == index, "edited"
#         ] = True
#         for key, value in updates.items():
#             st.session_state["expense_df"].loc[
#                 st.session_state["expense_df"].index == index, key
#             ] = value
#         # Update the result column based on the input column
#         st.session_state["expense_df"].loc[
#             st.session_state["expense_df"].index == index, "result"
#         ] = (
#             st.session_state["expense_df"].loc[
#                 st.session_state["expense_df"].index == index, "input"
#             ]
#             * 3
#         )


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
col1, col2, col3 = st.columns(3)
top_left_cell = col1.container(border=True, height="stretch", vertical_alignment="top")
with top_left_cell:
    st.header("Pre-Tax Income")
    person1_pretax_income, person2_pretax_income = two_person_value_input(
        "Person 1 Pre-Tax Income",
        "Person 2 Pre-Tax Income",
        125000,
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
        0,
        step=1000,
        key=2,
    )

top_right_cell = col3.container(border=True, height="stretch", vertical_alignment="top")
with top_right_cell:
    st.header(
        "Pre-Tax Deductions",
        help="Include contributions to health insurance, HSA, FSA, etc.",
    )
    person1_deductions, person2_deductions = two_person_value_input(
        "Person 1 Pre-Tax Deductions",
        "Person 2 Pre-Tax Deductions",
        0,
        step=500,
        key=3,
    )
taxable_income1 = calculate_taxed_income(
    person1_pretax_income,
    person1_pretax_invest,
    person1_deductions,
    state,
    filing_status,
)
taxable_income2 = calculate_taxed_income(
    person2_pretax_income,
    person2_pretax_invest,
    person2_deductions,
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
r2c1, r2c2 = st.columns(2)
with r2c1.container(border=True, vertical_alignment="top"):
    inner_col1, inner_col2 = st.columns(2)
    with inner_col1.container(border=True, vertical_alignment="top", height="stretch"):
        st.header("Taxable Income")
        st.write(f"##### Person 1 Taxable Income: ${taxable_income1:.2f}")
        st.write(f"##### Person 2 Taxable Income: ${taxable_income2:.2f}")

    with inner_col2.container(border=True, vertical_alignment="top", height="stretch"):
        st.header("Tax Owed")
        st.write(f"##### Person 1 Tax Owed: ${tax1:.2f}")
        st.write(f"##### Person 2 Tax Owed: ${tax2:.2f}")

    st.header("Post-Tax Income")
    inner_col3, inner_col4 = st.columns(2, border=True)
    post_tax_income1 = person1_pretax_income - tax1 - person1_pretax_invest

    outer_container = st.container(
        border=True, height="stretch", vertical_alignment="top"
    )
    with outer_container:
        with inner_col3.container(
            border=False, vertical_alignment="top", height="stretch"
        ):
            st.write("#### Person 1 Post-Tax Income")
            st.write(f"##### Annually: ${post_tax_income1:.2f}")
            st.write(f"##### Monthly: ${post_tax_income1 / 12:.2f}")
        post_tax_income2 = person2_pretax_income - tax2 - person2_pretax_invest
        with inner_col4.container(
            border=False, vertical_alignment="bottom", height="stretch"
        ):
            st.write("#### Person 2 Post-Tax Income")
            st.write(f"##### Annually: ${post_tax_income2:.2f}")
            st.write(f"##### Monthly: ${post_tax_income2 / 12:.2f}")
        inner_last_row = st.columns(2)
        with inner_last_row[0].container(
            border=False, vertical_alignment="top", height="stretch"
        ):
            st.write("#### Total Post-Tax Income")
            st.write(f"##### Annually: ${(post_tax_income1 + post_tax_income2):.2f}")
            st.write(
                f"##### Monthly: ${(post_tax_income1 + post_tax_income2) / 12:.2f}"
            )


col1, col2 = st.columns(2)

columns = ["Expense", "Category", "Frequency", "Amount"]
with r2c2.container(border=True, height="stretch", vertical_alignment="top"):
    st.header("Post-Tax Expenses")

    # Table with columns for expense name, category (needs, wants, savings), amount, and frequency (annually, monthly)
    # st.write(
    #     "Add your expenses in the table below. Use the 'Need', 'Want', and 'Saving' categories to classify your expenses."
    # )
    # st.write(
    #     "For example, rent would be a 'Need', dining out would be a 'Want', and contributions to a savings account would be 'Saving'."
    # )
    # st.write(
    #     "The 'Frequency' column allows you to specify whether the expense is monthly or annual. This will help you understand your cash flow better."
    # )

    if "expense_df" not in st.session_state.keys():
        st.session_state.expense_df = pd.DataFrame(
            columns=columns,
            data=[
                ["Rent", "Need", "Monthly", 3150],
                ["Groceries", "Need", "Monthly", 500],
                ["Dining Out", "Want", "Monthly", 250],
                ["Wifi", "Need", "Monthly", 65],
                ["Electric", "Need", "Monthly", 100],
                ["Health Insurance", "Need", "Monthly", 400],
                ["Car Insurance", "Need", "Monthly", 135],
                ["BJJ", "Want", "Monthly", 160],
                ["Solid Core", "Want", "Monthly", 250],
                ["Roth IRA", "Saving", "Monthly", 625],
                ["Roth IRA", "Saving", "Monthly", 625],
                ["Fun", "Want", "Monthly", 500],
            ],
        )
    # st.write(st.session_state.items())
    st.session_state.expense_df = st.data_editor(
        st.session_state.expense_df,
        num_rows="dynamic",
        key="df_editor",
        column_config={
            "Expense": st.column_config.TextColumn("Expense", width=10, required=True),
            "Category": st.column_config.SelectboxColumn(
                "Category",
                help="The category of the app",
                width=10,
                options=[
                    "Want",
                    "Need",
                    "Saving",
                ],
                default="Need",
                required=True,
            ),
            "Frequency": st.column_config.SelectboxColumn(
                "Frequency",
                help="Frequency of the expense",
                width=1,
                options=[
                    "Monthly",
                    "Annually",
                ],
                default="Monthly",
                required=True,
            ),
            "Amount": st.column_config.NumberColumn("Amount", width=1, required=True),
        },
        # on_change=df_on_change,
    )
    left_over = get_annual_leftover_income(
        post_tax_income1, post_tax_income2, st.session_state.expense_df
    )

# Useful charts and visualizations

st.header("Expense Breakdown")
outer_container = st.container(border=True, height="stretch", vertical_alignment="top")
with outer_container:
    col1, col2 = st.columns(2)
    category_totals = pd.DataFrame()
    with col1.container(border=True, height="stretch", vertical_alignment="top"):
        expense_freq = st.radio(
            "Frequency", ["Annual", "Monthly"], key="expense_frequency"
        )

        if not st.session_state.expense_df.empty:
            plotting_df = st.session_state.expense_df.copy().reset_index()
            # Add pre-tax investments into plotting_df as "Pre-Tax Investments" category

            pretax_rows = pd.DataFrame(
                [
                    {
                        "Category": "Pre-Tax Saving",
                        "Expense": "Pre-Tax Investments",
                        "Frequency": "Annually",
                        "Amount": person1_pretax_invest + person2_pretax_invest,
                    },
                    {
                        "Expense": "Pre-Tax Deductions",
                        "Category": "Pre-Tax Deductions",
                        "Frequency": "Annually",
                        "Amount": person1_deductions + person2_deductions,
                    },
                ]
            )
            plotting_df = pd.concat(
                [plotting_df, pretax_rows],
            ).reset_index()

            if expense_freq == "Annual":
                plotting_df["Amount"] = plotting_df.apply(
                    lambda row: row["Amount"] * 12
                    if row["Frequency"] == "Monthly"
                    else row["Amount"],
                    axis=1,
                )
            elif expense_freq == "Monthly":
                plotting_df["Amount"] = plotting_df.apply(
                    lambda row: row["Amount"] / 12
                    if row["Frequency"] == "Annual"
                    else row["Amount"],
                    axis=1,
                )

            category_totals = pd.DataFrame(
                plotting_df.groupby("Category")["Amount"].sum()
            )
            category_table_df = category_totals.copy()
            category_table_df.loc["Total Expenses"] = category_totals["Amount"].sum()
            st.write(category_table_df)

            # Find left over, which is post_tax_income + pretax_investements + pretax_deductions - total expenses
            total_spending = (
                post_tax_income1
                + post_tax_income2
                + person1_pretax_invest
                + person2_pretax_invest
                + person1_deductions
                + person2_deductions
                - category_totals["Amount"].sum()
            )
            st.write("#### Cushion: ${:.2f}".format(total_spending))

    with col2.container(border=False, height="stretch", vertical_alignment="top"):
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
