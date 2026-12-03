"""Synthetic data boundary; replace with parameterized Databricks queries in production."""

import numpy as np
import pandas as pd
import streamlit as st

PRACTICES = ["Corporate", "Litigation", "Finance", "Real Estate", "IP & Technology", "Labor & Employment"]
OFFICES = ["New York", "Washington, DC", "Chicago", "Los Angeles", "San Francisco", "Dallas"]
CLIENTS = [
    "Apex Health",
    "Blue Harbor Energy",
    "Crescent Bank",
    "Northstar Retail",
    "Vertex Systems",
    "Summit Holdings",
]


@st.cache_data
def load_demo_data():
    rng = np.random.default_rng(28)
    rows = []
    for practice in PRACTICES:
        base = rng.uniform(4, 10) * 1_000_000
        for month in pd.date_range("2025-01-01", periods=24, freq="MS"):
            billings = base * (1 + 0.12 * np.sin(month.month / 12 * 2 * np.pi)) * rng.uniform(0.88, 1.15)
            realization = rng.uniform(0.87, 0.96)
            collections = billings * realization * rng.uniform(0.93, 1.04)
            rows.append([month, practice, rng.choice(OFFICES), billings, collections, realization])
    finance = pd.DataFrame(rows, columns=["Month", "Practice", "Office", "Billings", "Collections", "Realization"])
    finance["Year"] = finance.Month.dt.year
    finance["Quarter"] = "Q" + finance.Month.dt.quarter.astype(str)
    finance["Profit"] = finance.Collections * finance.Realization - finance.Billings * 0.34
    matters = []
    for i in range(90):
        budget = rng.integers(300, 4800) * 1000
        matters.append(
            [
                f"M-{1001 + i}",
                rng.choice(CLIENTS),
                rng.choice(PRACTICES),
                rng.choice(OFFICES),
                budget,
                budget * rng.uniform(0.58, 1.28),
                rng.choice(["Active", "At risk", "Closed"], p=[0.68, 0.18, 0.14]),
            ]
        )
    return finance, pd.DataFrame(
        matters, columns=["Matter", "Client", "Practice", "Office", "Budget", "Fees to date", "Status"]
    )
