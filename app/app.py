import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="J&K Startup Forecast Dashboard", layout="wide")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("data/incubators_forecasted.csv")
    df["Year"] = df["Year"].astype(int)
    df["Startups_Incubated"] = pd.to_numeric(df["Startups_Incubated"], errors="coerce")
    return df

df = load_data()

# Title
st.title("🚀 J&K Startup Incubator Forecast Dashboard")
st.markdown("Visualize **actual** and **forecasted** startup incubation trends (2015–2030) across Jammu & Kashmir.")

# Sidebar Filters
with st.sidebar:
    st.header("🔍 Filters")
    selected_incubator = st.selectbox("Choose Incubator", ["All"] + sorted(df["Incubator_Name"].unique()))
    selected_trend = st.selectbox("Choose Trend", ["All"] + sorted(df["Trend_Classification"].dropna().unique()))
    year_min, year_max = st.slider("Select Year Range", min_value=int(df["Year"].min()), max_value=int(df["Year"].max()), value=(2015, 2030))

# Apply Filters
filtered_df = df.copy()
if selected_incubator != "All":
    filtered_df = filtered_df[filtered_df["Incubator_Name"] == selected_incubator]
if selected_trend != "All":
    filtered_df = filtered_df[filtered_df["Trend_Classification"] == selected_trend]
filtered_df = filtered_df[(filtered_df["Year"] >= year_min) & (filtered_df["Year"] <= year_max)]

# Metrics
col1, col2, col3 = st.columns(3)
actual_avg = filtered_df[filtered_df["Type"] == "Actual"]["Startups_Incubated"].mean()
forecast_sum = filtered_df[filtered_df["Type"] == "Forecast"]["Startups_Incubated"].sum()
trend_summary = filtered_df["Trend_Classification"].value_counts().idxmax() if not filtered_df.empty else "N/A"

col1.metric("📈 Avg Actual Startups", f"{actual_avg:.1f}" if not pd.isna(actual_avg) else "N/A")
col2.metric("🔮 Forecasted (2025–2030)", int(forecast_sum) if forecast_sum > 0 else "N/A")
col3.metric("📊 Trend Summary", trend_summary)

with st.sidebar:
    st.markdown("🔍 **Funding Tracker Search**")
    search_term = st.text_input("Search by Incubator, Sector, or Year")

# Line Chart
st.markdown("### 📈 Startup Trends Over Time")
fig = px.line(
    filtered_df,
    x="Year",
    y="Startups_Incubated",
    color="Type",
    line_dash="Type",
    markers=True,
    title=f"Startups Incubated ({selected_incubator if selected_incubator != 'All' else 'All'})",
    color_discrete_map={"Actual": "#00cc96", "Forecast": "#636efa"}
)
fig.update_layout(height=500)
st.plotly_chart(fig, use_container_width=True)

# Heatmap
if not filtered_df.empty:
    st.markdown("### 🔥 Trend Heatmap (All Years)")
    pivot = filtered_df.pivot_table(index="Incubator_Name", columns="Year", values="Startups_Incubated", fill_value=0)
    fig_heat = px.imshow(pivot, aspect="auto", color_continuous_scale="YlGnBu", title="Incubator-wise Yearly Startups")
    st.plotly_chart(fig_heat, use_container_width=True)

# Trend Classification Summary
if "Trend_Classification" in filtered_df.columns:
    st.markdown("### 🔍 Trend Classification Summary")
    trend_counts = filtered_df.groupby("Trend_Classification")["Incubator_Name"].nunique().reset_index()
    trend_counts.columns = ["Trend", "Number of Incubators"]
    fig_bar = px.bar(trend_counts, x="Trend", y="Number of Incubators", color="Trend",
                     color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig_bar, use_container_width=True)

# Collapsible Data Table
with st.expander("📋 Show Filtered Data Table"):
    st.dataframe(filtered_df.sort_values(by=["Incubator_Name", "Year"]), use_container_width=True)
# --- 📍 Map of Incubation Centres ---
st.markdown("### 🗺️ Map of Incubation Centres in J&K")

try:
    map_df = pd.read_csv("data/incubation_centres_map.csv")
    
    # Validate required columns
    if not {"centre_name", "latitude", "longitude"}.issubset(map_df.columns):
        st.warning("⚠️ 'centre_name', 'latitude', or 'longitude' column missing in map CSV.")
    else:
        map_fig = px.scatter_mapbox(
            map_df,
            lat="latitude",
            lon="longitude",
            hover_name="centre_name",
            zoom=7,
            color_discrete_sequence=["#30336b"],
            height=450
        )
        map_fig.update_layout(mapbox_style="open-street-map")
        map_fig.update_layout(margin={"r":0, "t":0, "l":0, "b":0})
        st.plotly_chart(map_fig, use_container_width=True)

except FileNotFoundError:
    st.error("❌ File not found: 'data/incubation_centres_map.csv'")
except Exception as e:
    st.error(f"⚠️ Error rendering map: {e}")

# Download CSV
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download Filtered Data", csv, file_name="filtered_startup_data.csv", mime="text/csv")

# Footer
st.markdown("---")
st.caption("📊 Dashboard developed by  SKUAST-K SKIIE 💡")
