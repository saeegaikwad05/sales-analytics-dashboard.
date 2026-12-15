import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
st.set_page_config(page_title="Sales Analytics Dashboard",page_icon="📊",layout="wide")
st.title("📊 Sales Analytics Dashboard")
st.caption("Explore revenue, profit, product mix and regional performance.")
@st.cache_data
def load_data():
    return pd.read_csv(Path(__file__).parent/"data"/"sales_data.csv",parse_dates=["order_date"])
df=load_data()
with st.sidebar:
    st.header("Filters")
    regions=st.multiselect("Region",sorted(df.region.unique()),default=sorted(df.region.unique()))
    categories=st.multiselect("Category",sorted(df.category.unique()),default=sorted(df.category.unique()))
    lo,hi=df.order_date.min().date(),df.order_date.max().date()
    dates=st.date_input("Order date range",(lo,hi),min_value=lo,max_value=hi)
    start,end=dates if len(dates)==2 else (lo,hi)
f=df[df.region.isin(regions)&df.category.isin(categories)&df.order_date.dt.date.between(start,end)]
if f.empty: st.warning("No rows match these filters."); st.stop()
rev,profit,orders=f.revenue.sum(),f.profit.sum(),f.order_id.nunique()
a,b,c,d=st.columns(4); a.metric("Revenue",f"₹{rev:,.0f}"); b.metric("Profit",f"₹{profit:,.0f}"); c.metric("Orders",f"{orders:,}"); d.metric("Profit margin",f"{profit/rev:.1%}" if rev else "—")
l,r=st.columns(2)
monthly=f.set_index("order_date").resample("MS")[["revenue","profit"]].sum().reset_index()
l.plotly_chart(px.line(monthly,x="order_date",y=["revenue","profit"],markers=True,title="Monthly revenue and profit"),use_container_width=True)
region=f.groupby("region",as_index=False).revenue.sum()
r.plotly_chart(px.bar(region,x="region",y="revenue",color="region",title="Revenue by region"),use_container_width=True)
l,r=st.columns(2)
cat=f.groupby("category",as_index=False).revenue.sum()
l.plotly_chart(px.pie(cat,names="category",values="revenue",hole=.45,title="Revenue mix"),use_container_width=True)
top=f.groupby("product",as_index=False).revenue.sum().nlargest(8,"revenue")
r.plotly_chart(px.bar(top,x="revenue",y="product",orientation="h",title="Top products"),use_container_width=True)
st.subheader("Filtered order data"); st.dataframe(f.sort_values("order_date",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download filtered CSV",f.to_csv(index=False).encode(),"filtered_sales.csv","text/csv")
