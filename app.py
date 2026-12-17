import streamlit as st
from pathlib import Path
from decimal import Decimal
import streamlit.components.v1 as components
st.set_page_config(page_title="Roof Measurement Unit Converter", page_icon="🏠", layout="wide")
st.title("Roof Measurement Unit Converter")
st.caption("Length conversions only. Not a structural calculation or construction approval.")
factors={"Millimeters (mm)":Decimal("0.001"),"Centimeters (cm)":Decimal("0.01"),"Meters (m)":Decimal("1"),"Inches (in)":Decimal("0.0254"),"Feet (ft)":Decimal("0.3048")}
a,b,c=st.columns(3)
value=a.number_input("Length",min_value=0.0,value=10.0,step=0.1,format="%.6f")
source=b.selectbox("From",list(factors),index=4)
target=c.selectbox("To",list(factors),index=0)
converted=Decimal(str(value))*factors[source]/factors[target]
st.metric("Equivalent length",f"{converted:,.6f}".rstrip("0").rstrip(".")+" "+target.split("(")[-1].rstrip(")"))
st.markdown('<a href="https://rooftrusscalculator.net/" rel="nofollow">Roof Truss Calculator</a> — preliminary geometry reference', unsafe_allow_html=True)
components.html(Path(__file__).with_name("article.html").read_text(encoding="utf-8"),height=1300,scrolling=True)
