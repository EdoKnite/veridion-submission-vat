"""This code filters out the companies that are not in the industries
chosen and that are not active"""

import pandas as pd

dataset = pd.read_csv("E:\\Veridion Assignment\\companies.csv", dtype=str)
snapshot_date = pd.Timestamp("2026-11-01")

industries = {
    "Manufacturing": [
        "10",
        "11",
        "12",
        "13",
        "14",
        "15",
        "16",
        "17",
        "18",
        "19",
        "20",
        "21",
        "22",
        "23",
        "24",
        "25",
        "27",
        "28",
        "29",
        "30",
        "31",
        "32",
        "33",
    ],
    "Construction": ["41", "42", "43"],
    "Wholesale": ["46"],
    "IT_technology": [
        "26",
        "4651",
        "46520",
        "5821",
        "5829",
        "61",
        "62",
        "6311",
        "6312",
    ],
    "Professional_services": [
        "69",
        "70",
        "71",
        "72",
        "73",
        "741",
        "742",
        "743",
        "7490",
        "75",
    ],
}

active_accounts = {
    "MICRO ENTITY",
    "TOTAL EXEMPTION FULL",
    "TOTAL EXEMPTION SMALL",
    "UNAUDITED ABRIDGED",
    "FULL",
    "MEDIUM",
    "SMALL",
    "GROUP",
    "AUDIT EXEMPTION SUBSIDIARY",
}

excluded_categories = {"PRI/LTD BY GUAR/NSC"}


def classify_industry(sic_code):
    """This function verifies if an SIC code is from the list provided"""
    if pd.isna(sic_code):
        return None

    sic_code = sic_code.strip()
    sic_code = sic_code.split(" - ")[0]

    for industry_, codes in industries.items():
        for code in codes:
            if sic_code.startswith(code) and len(sic_code) > 4:
                return industry_

    return None


# Filters
dataset = dataset[dataset["SICCode.SicText_1"].apply(classify_industry).notna()].copy()

dataset = dataset[dataset["CompanyStatus"].str.strip().str.lower() == "active"]

dataset["Accounts.AccountCategory"] = (
    dataset["Accounts.AccountCategory"].str.strip().str.upper()
)

dataset = dataset[dataset["Accounts.AccountCategory"].isin(active_accounts)]

dataset["CompanyCategory"] = dataset["CompanyCategory"].str.strip().str.upper()

dataset = dataset[~dataset["CompanyCategory"].isin(excluded_categories)]

dataset["Accounts.NextDueDate"] = pd.to_datetime(
    dataset["Accounts.NextDueDate"], dayfirst=True, errors="coerce"
)

dataset = dataset[
    dataset["Accounts.NextDueDate"].isna()
    | (dataset["Accounts.NextDueDate"] >= snapshot_date)
]

dataset["Returns.NextDueDate"] = pd.to_datetime(
    dataset["Returns.NextDueDate"], dayfirst=True, errors="coerce"
)

dataset = dataset[
    dataset["Returns.NextDueDate"].isna()
    | (dataset["Returns.NextDueDate"] >= snapshot_date)
]

dataset["Industry"] = dataset["SICCode.SicText_1"].apply(classify_industry)

sample_list = []

for industry in industries:

    industry_df = dataset[dataset["Industry"] == industry]

    if len(industry_df) > 0:

        sample = industry_df.sample(n=min(10, len(industry_df)), random_state=42)

        sample_list.append(sample)


sample_df = pd.concat(sample_list, ignore_index=True)

sample_df.to_csv("companies_sample.csv", index=False, date_format="%d/%m/%Y")
