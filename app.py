import calendar
from datetime import date

import pandas as pd
import streamlit as st


st.set_page_config(page_title="ShopImpact | Carbon Tracker", page_icon="🌿", layout="wide")

# Illustrative demo estimates: kg CO₂e per ₹1,000 spent.
# These values are for demonstrating the app and are not verified product data.
CATALOG = [
    {"Sector": "Apparel", "Category": "Acrylic Knitwear", "Factor": 4.00,
     "Alt_Name": "Organic Hemp / Cotton", "Alt_Factor": 0.90},
    {"Sector": "Apparel", "Category": "Fast Fashion Denim", "Factor": 3.80,
     "Alt_Name": "Thrifted / Recycled Denim", "Alt_Factor": 0.45},
    {"Sector": "Electronics", "Category": "New Smartphone", "Factor": 5.20,
     "Alt_Name": "Certified Refurbished Phone", "Alt_Factor": 1.10},
    {"Sector": "Food & Grocery", "Category": "Imported Packaged Snacks", "Factor": 2.90,
     "Alt_Name": "Local Bulk Whole Foods", "Alt_Factor": 0.65},
    {"Sector": "Personal Care", "Category": "Synthetic Cosmetics", "Factor": 2.10,
     "Alt_Name": "Refillable Plant-Based", "Alt_Factor": 0.50},
]
df_catalog = pd.DataFrame(CATALOG)

if "ledger" not in st.session_state:
    st.session_state.ledger = []

st.markdown("""
<style>
.stApp { background: #1C1C1C; color: #F5F0E6; }
[data-testid="stHeader"] { background: #1C1C1C; }
[data-testid="stMarkdownContainer"], label, p, h1, h2, h3, small { color: #F5F0E6; }
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
 background: #800020; color: #FFF8E8; border: 1px solid #800020; border-radius: 8px;
}
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
 background: #650019; color: #FFF8E8;
}
[data-testid="stMetricValue"], [data-testid="stMetricLabel"] { color: #F5F0E6; }
</style>
""", unsafe_allow_html=True)

st.title("🌿 ShopImpact")
st.caption("A small purchase journal for exploring estimated shopping impact.")

# Sidebar purchase entry. The factors are stored per ₹1,000, so the calculation
# below scales the total price to thousands before multiplying by the factor.
st.sidebar.header("🛒 Add a purchase")
monthly_quota = st.sidebar.slider("Monthly carbon guide (kg CO₂e)", 10, 200, 60)
with st.sidebar.form("purchase_form", clear_on_submit=True):
    sector = st.selectbox("Sector", df_catalog["Sector"].drop_duplicates().tolist())
    filtered = df_catalog[df_catalog["Sector"] == sector]
    category = st.selectbox("Product category", filtered["Category"].tolist())
    brand = st.text_input("Brand or item", placeholder="e.g. Everyday jacket")
    unit_price = st.number_input("Unit price (₹)", min_value=50, value=1500, step=50)
    quantity = st.number_input("Quantity", min_value=1, value=1, step=1)
    purchase_date = st.date_input("Purchase date", value=date.today())
    submitted = st.form_submit_button("＋ Save purchase", use_container_width=True)

    if submitted:
        item = df_catalog[df_catalog["Category"] == category].iloc[0]
        spend = unit_price * quantity
        co2 = (spend / 1000) * item["Factor"]
        alt_co2 = (spend / 1000) * item["Alt_Factor"]
        st.session_state.ledger.append({
            "Date": purchase_date,
            "Sector": sector,
            "Category": category,
            "Item": brand.strip() or category,
            "Spend (₹)": spend,
            "CO₂e (kg)": round(co2, 2),
            "Alternative idea": item["Alt_Name"],
            "Potential difference (kg)": round(max(0, co2 - alt_co2), 2),
        })

ledger = pd.DataFrame(st.session_state.ledger)
today = date.today()
if ledger.empty:
    month_log = ledger
else:
    month_log = ledger[ledger["Date"].apply(lambda d: d.year == today.year and d.month == today.month)]

st.subheader(f"Your snapshot · {calendar.month_name[today.month]}")
monthly_spend = month_log["Spend (₹)"].sum() if not month_log.empty else 0
monthly_co2 = month_log["CO₂e (kg)"].sum() if not month_log.empty else 0
monthly_alternative = month_log["Potential difference (kg)"].sum() if not month_log.empty else 0
left, remaining, right, count = st.columns(4)
left.metric("Monthly spending", f"₹{monthly_spend:,.0f}", f"{len(month_log)} purchases")
remaining.metric("Estimated footprint", f"{monthly_co2:.2f} kg", f"{monthly_quota - monthly_co2:.2f} kg under guide")
right.metric("Potential difference", f"{monthly_alternative:.2f} kg", "using listed alternatives")
count.metric("Items logged", str(len(month_log)))

st.progress(min(monthly_co2 / monthly_quota, 1.0), text="Monthly guide used")
st.caption("All footprint figures use illustrative demo emission factors, not product-specific measurements.")

st.divider()
tab_impact, tab_log, tab_factors = st.tabs(["📊 By category", "🧾 Purchase journal", "📚 Demo factors"])
with tab_impact:
    st.subheader("Estimated CO₂e by category")
    if month_log.empty:
        st.info("Log a purchase in the sidebar to see your monthly category view.")
    else:
        st.bar_chart(month_log.groupby("Category")["CO₂e (kg)"].sum())
with tab_log:
    st.subheader("Your session journal")
    if ledger.empty:
        st.info("No purchases saved in this session yet.")
    else:
        st.dataframe(ledger.sort_values("Date", ascending=False), use_container_width=True, hide_index=True)
        csv_data = ledger.to_csv(index=False).encode("utf-8")
        st.download_button("Download journal CSV", csv_data, "shopimpact_journal.csv", "text/csv")
with tab_factors:
    st.subheader("Illustrative reference factors")
    st.caption("Values are demo assumptions in kg CO₂e per ₹1,000 spent. Clothing uses 4.00 per ₹1,000 (equivalent to 0.004 per ₹).")
    st.dataframe(df_catalog, use_container_width=True, hide_index=True)
