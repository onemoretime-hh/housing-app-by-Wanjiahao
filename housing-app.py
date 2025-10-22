import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("California Housing Data (1990) by Wan jiahao")
df = pd.read_csv("housing.csv")
df["total_bedrooms"].fillna(df["total_bedrooms"].median(), inplace=True)

st.sidebar.title("Filter Options")


location_filter = st.sidebar.multiselect(
    "Select Location Type",
    options=df["ocean_proximity"].unique(),
    default=df["ocean_proximity"].unique()
)

income_filter = st.sidebar.radio(
    "Select Income Level",
    options=["Low (≤2.5)", "Medium (>2.5 & <4.5)", "High (>4.5)"],
    index=0 
)

df_filtered = df[df["ocean_proximity"].isin(location_filter)]
if income_filter == "Low (≤2.5)":
    df_filtered = df_filtered[df_filtered["median_income"] <= 2.5]
elif income_filter == "Medium (>2.5 & <4.5)":
    df_filtered = df_filtered[(df_filtered["median_income"] > 2.5) & (df_filtered["median_income"] < 4.5)]
else:
    df_filtered = df_filtered[df_filtered["median_income"] > 4.5]

min_price = st.slider(
    "Minimal Median House Price",
    min_value=0,
    max_value=500001,
    value=200000,
    help="拖动滑块筛选房屋中位价不低于该值的区域"
)
df_final = df_filtered[df_filtered["median_house_value"] >= min_price]

st.subheader("Housing Location Map")
st.map(df_final[["latitude", "longitude"]])
st.subheader("Median House Value Distribution")
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(
    df_final["median_house_value"], 
    bins=30, 
    edgecolor="black",
    alpha=0.7
)
ax.set_xlabel("Median House Value (USD)", fontsize=12)
ax.set_ylabel("Number of Houses", fontsize=12)
ax.set_title("Distribution of Median House Value (Filtered)", fontsize=14, fontweight="bold")
st.pyplot(fig)

with st.expander("View Filtered Data"):
    st.dataframe(df_final[["median_house_value", "ocean_proximity"]].head(100))