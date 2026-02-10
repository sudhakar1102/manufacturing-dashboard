import streamlit as st
import pandas as pd
import plotly.express as px
import snowflake.connector

st.set_page_config(page_title="Manufacturing KPIs", layout="wide")
st.title("🌲 Poplar Manufacturing Dashboard")

@st.cache_data(ttl=600)
def load_data():
    conn = snowflake.connector.connect(
        user=st.secrets["snowflake"]["user"],
        password=st.secrets["snowflake"]["password"],
        account=st.secrets["snowflake"]["account"],
        warehouse=st.secrets["snowflake"]["warehouse"],
        database=st.secrets["snowflake"]["database"],
        schema=st.secrets["snowflake"]["schema"],
        role=st.secrets["snowflake"]["role"]
    )

    df = pd.read_sql("SELECT * FROM ANALYTICS.VW_PRODUCTION_KPI", conn)
    conn.close()
    return df

df = load_data()

plant = st.selectbox("Plant", df["PLANT_NAME"].unique())
product = st.selectbox("Product Type", df["PRODUCT_TYPE"].unique())

fdf = df[(df["PLANT_NAME"] == plant) & (df["PRODUCT_TYPE"] == product)]

c1, c2, c3 = st.columns(3)
c1.metric("Produced Qty", int(fdf["PRODUCED_QTY"].sum()))
c2.metric("FPY %", f"{fdf['FPY_PERCENT'].mean():.2f}%")
c3.metric("Energy / Unit", f"{fdf['ENERGY_PER_UNIT'].mean():.2f}")

fig = px.line(fdf, x="DATE", y="PRODUCED_QTY")
st.plotly_chart(fig, use_container_width=True)
