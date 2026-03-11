import streamlit as st
import pandas as pd
import numpy as np

# 1. Page Configuration
st.set_page_config(page_title="Family Syndicate Fund", layout="wide")

# 2. Header
st.title("🇸🇦 Family Syndicate ROI Engine | 1M SAR Capital")
st.markdown("Advanced Financial & Supply Chain Digital Twin for 50 Stakeholders")
st.markdown("---")

# 3. Sidebar: The Control Room
st.sidebar.header("⚙️ 1. Capital & Operations")
capital = st.sidebar.number_input("Total Investment Pool (SAR)", value=1000000)
family_members = st.sidebar.slider("Number of Stakeholders", 1, 100, 50)
fixed_costs = st.sidebar.slider("Monthly Fixed Costs", 10000, 100000, 35000)

st.sidebar.header("📈 2. Revenue Projections")
avg_order = st.sidebar.slider("Average Order Value (SAR)", 50, 1000, 250)
daily_orders = st.sidebar.slider("Daily Orders", 10, 500, 60)

st.sidebar.header("🚚 3. Supply Chain Physics")
lead_time = st.sidebar.slider("Supplier Lead Time (Days)", 1, 45, 14)

# 4. Core Math Engine
monthly_revenue = avg_order * daily_orders * 30
# Lead time penalty: Trapped capital (Holding cost)
lead_time_penalty = (lead_time / 30) * 0.05 * capital
monthly_net_profit = (monthly_revenue * 0.6) - fixed_costs - lead_time_penalty
monthly_dividend = monthly_net_profit / family_members if monthly_net_profit > 0 else 0

# 5. UI: Top Executive KPI Row
c1, c2, c3 = st.columns(3)
c1.metric("Gross Monthly Revenue", f"{monthly_revenue:,.0f} SAR")
c2.metric("Net Profit", f"{monthly_net_profit:,.0f} SAR", f"{-lead_time_penalty:,.0f} SAR Lead Time Lag")
c3.metric(f"Dividend per Stakeholder", f"{monthly_dividend:,.0f} SAR / mo")

st.markdown("---")

# 6. UI: Visualizations
st.subheader("📊 24-Month Break-Even Trajectory")
months = list(range(1, 25))
cumulative_cashflow = [(monthly_net_profit * m) - capital for m in months]
df_projection = pd.DataFrame({"Month": months, "Net Position (SAR)": cumulative_cashflow})
st.line_chart(df_projection.set_index("Month"))

st.info(f"💡 **Analyst Insight:** Reducing Lead Time to 7 days drastically improves your ROI horizon.")



# 7. Boss Level: Monte Carlo Risk Engine (1,000 Simulations)
st.markdown("---")
st.subheader("🌪️ Advanced Risk Engine: Monte Carlo Simulation (1,000 Scenarios)")
st.write("Simulating supply chain delays, order volume volatility, and cost fluctuations over 24 months.")

num_simulations = 1000
months_list = list(range(1, 25))
simulation_data = {}
success_count = 0

# Run 1,000 parallel universes
for i in range(num_simulations):
    cash = -capital
    cash_trajectory = []
    
    for m in months_list:
        # Inject Chaos (20% volatility in orders, 30% volatility in shipping)
        sim_orders = np.random.normal(daily_orders, daily_orders * 0.2) 
        sim_orders = max(0, sim_orders) # Can't have negative orders
        
        sim_lead_time = np.random.normal(lead_time, lead_time * 0.3) 
        sim_lead_time = max(1, sim_lead_time)
        
        # Calculate month with chaos
        sim_rev = avg_order * sim_orders * 30
        sim_penalty = (sim_lead_time / 30) * 0.05 * capital
        sim_profit = (sim_rev * 0.6) - fixed_costs - sim_penalty
        
        cash += sim_profit
        cash_trajectory.append(cash)
        
    # Did the family make their money back in this universe?
    if cash > 0:
        success_count += 1
        
    # Save a sample of 50 lines for the visualization
    if i < 50:
        simulation_data[f"Scenario {i}"] = cash_trajectory

# Calculate the final probability of success
prob_success = (success_count / num_simulations) * 100

# UI Display
col_mc1, col_mc2 = st.columns([1, 2])

with col_mc1:
    st.metric("Probability of Profitability", f"{prob_success:.1f}%", "Based on 1,000 parallel realities")
    
    if prob_success > 80:
        st.success("✅ High Confidence: The Syndicate capital is well-protected against volatility.")
    elif prob_success > 50:
        st.warning("⚠️ Moderate Risk: Supply chain volatility threatens the 1M SAR pool.")
    else:
        st.error("🚨 Critical Risk: This business model is too fragile for family investment.")

with col_mc2:
    df_mc = pd.DataFrame(simulation_data)
    df_mc.index = months_list
    st.line_chart(df_mc)


    # 8. Corporate Export: Automated Investor Ledger
st.markdown("---")
st.subheader("📥 Corporate Export: Automated Investor Ledger")
st.write("Generate the official dividend payout schedule for the accounting team.")

# Generate the massive data table in the background
ledger_data = []
for i in range(1, family_members + 1):
    ledger_data.append({
        "Investor ID": f"Stakeholder_{i:02d}",
        "Initial Buy-In (SAR)": round(capital / family_members, 2),
        "Monthly Dividend (SAR)": round(monthly_dividend, 2),
        "1st Year ROI Payout (SAR)": round(monthly_dividend * 12, 2),
        "Capital Status": "Protected" if monthly_dividend > 0 else "At Risk"
    })

df_ledger = pd.DataFrame(ledger_data)

# Create the UI for the Download Section
col_table, col_download = st.columns([2, 1])

with col_table:
    # Show a preview of the first 3 rows so it doesn't clutter the screen
    st.dataframe(df_ledger.head(3), use_container_width=True)
    st.caption(f"Showing preview: Top 3 of {family_members} stakeholders...")

with col_download:
    st.write("**Export Full Ledger**")
    st.info("This button generates a clean CSV file that can be opened instantly in Microsoft Excel or Google Sheets.")
    
    # The magical download button
    csv_file = df_ledger.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📊 Download Excel/CSV Report",
        data=csv_file,
        file_name="Family_Syndicate_Ledger_2026.csv",
        mime="text/csv",
    )