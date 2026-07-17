"""
Interactive placement analytics dashboard.

Run with:
    streamlit run dashboard/app.py
"""
import os
import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "placements_master.csv")

st.set_page_config(page_title="Placement Analytics", layout="wide", page_icon="🎓")


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    return df


df = load_data()

# ---------------- Sidebar filters ----------------
st.sidebar.title("Filters")
years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect("Batch Year", years, default=years)

branches = ["Comp", "ETC", "IT", "Mech"]
selected_branches = st.sidebar.multiselect("Branch", branches, default=branches)

min_ctc, max_ctc = float(df["CTC_Lakh"].min()), float(df["CTC_Lakh"].max())
ctc_range = st.sidebar.slider("CTC range (Lakhs)", min_ctc, max_ctc, (min_ctc, max_ctc))

filtered = df[
    df["Year"].isin(selected_years)
    & (df["CTC_Lakh"] >= ctc_range[0])
    & (df["CTC_Lakh"] <= ctc_range[1])
].copy()
filtered["Total_Selected_Branches"] = filtered[selected_branches].sum(axis=1)

# ---------------- Header + KPIs ----------------
st.title("🎓 College Placement Analytics (2018–2026)")
st.caption("Company-wise campus recruitment data across 8 batch years.")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Students Placed", int(filtered["Total_Selected_Branches"].sum()))
k2.metric("Companies (in selection)", filtered["Company"].nunique())
k3.metric("Average CTC (Lakh)", f"{filtered['CTC_Lakh'].mean():.2f}")
k4.metric("Highest CTC (Lakh)", f"{filtered['CTC_Lakh'].max():.2f}")

st.divider()

# ---------------- Row 1: Yearly trend + Branch trend ----------------
c1, c2 = st.columns(2)

with c1:
    yearly = filtered.groupby("Year")["Total_Selected_Branches"].sum().reindex(years).dropna()
    fig1 = px.bar(yearly, x=yearly.index, y=yearly.values,
                  labels={"x": "Year", "y": "Students Placed"},
                  title="Total Students Placed by Year")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    branch_yearly = filtered.groupby("Year")[selected_branches].sum().reindex(years).dropna()
    fig2 = px.line(branch_yearly, x=branch_yearly.index, y=selected_branches, markers=True,
                    labels={"x": "Year", "value": "Students Placed", "variable": "Branch"},
                    title="Branch-wise Placements Over the Years")
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- Row 2: CTC trend + Top recruiters ----------------
c3, c4 = st.columns(2)

with c3:
    ctc_stats = filtered.groupby("Year")["CTC_Lakh"].agg(["mean", "median", "max"]).reindex(years).dropna()
    fig3 = px.line(ctc_stats, x=ctc_stats.index, y=["mean", "median"], markers=True,
                    labels={"x": "Year", "value": "CTC (Lakh)", "variable": "Metric"},
                    title="CTC Trend by Year")
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    top_recruiters = (filtered.groupby("Company")["Total_Selected_Branches"]
                       .sum().sort_values(ascending=False).head(10))
    fig4 = px.bar(top_recruiters, x=top_recruiters.values, y=top_recruiters.index,
                  orientation="h", labels={"x": "Students Placed", "y": "Company"},
                  title="Top 10 Recruiters by Volume")
    fig4.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig4, use_container_width=True)

# ---------------- Row 3: Top CTC offers ----------------
top_ctc = filtered.sort_values("CTC_Lakh", ascending=False).drop_duplicates("Company").head(10)
fig5 = px.bar(top_ctc.sort_values("CTC_Lakh"), x="CTC_Lakh", y="Company", orientation="h",
              color="Year", labels={"CTC_Lakh": "CTC (Lakh)"},
              title="Top 10 Highest CTC Offers")
st.plotly_chart(fig5, use_container_width=True)

# ---------------- Raw data table ----------------
st.divider()
st.subheader("Browse the data")
st.dataframe(filtered.drop(columns=["Total_Selected_Branches"]), use_container_width=True)

st.download_button(
    "Download filtered data as CSV",
    filtered.drop(columns=["Total_Selected_Branches"]).to_csv(index=False),
    file_name="placements_filtered.csv",
    mime="text/csv",
)
