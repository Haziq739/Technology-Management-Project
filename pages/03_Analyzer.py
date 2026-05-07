import streamlit as st
import pandas as pd
from utils.logic import calculate_metrics, get_recommendations, create_radar_chart, create_gauge_chart

st.set_page_config(page_title="Company Analyzer", layout="wide")

st.title("🔍 Disruption-Readiness Analyzer")

st.sidebar.header("Input Parameters")
company_name = st.sidebar.text_input("Company Name", "Example Corp")
industry = st.sidebar.selectbox("Industry", ["Technology", "Automotive", "Healthcare", "Finance", "Retail", "Manufacturing"])

st.write(f"Analyze the disruption readiness of **{company_name}** in the **{industry}** sector.")

dimensions = [
    "Strategic Vision",
    "Innovation Culture",
    "Technology Adaptability",
    "Leadership Support",
    "Knowledge Sharing",
    "Organizational Flexibility",
    "Ecosystem Collaboration",
    "Ethical Responsibility"
]

scores = []
with st.sidebar:
    st.divider()
    st.subheader("Dimension Scores (1-5)")
    for dim in dimensions:
        score = st.slider(dim, 1, 5, 3)
        scores.append(score)

# Calculations
metrics = calculate_metrics(scores)
recs = get_recommendations(scores, dimensions)

# Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.plotly_chart(create_gauge_chart(metrics['percentage']), width='stretch')
    
    st.subheader("KPI Summary")
    k1, k2, k3 = st.columns(3)
    k1.metric("Total Score", f"{metrics['total']}/40")
    k2.metric("Category", metrics['category'])
    k3.metric("Risk Level", f"{metrics['risk_pct']:.1f}%")

with col2:
    st.plotly_chart(create_radar_chart(scores, dimensions), width='stretch')

st.divider()

# Detailed Results
res_col1, res_col2 = st.columns([2, 1])

with res_col1:
    st.header("Strategic Recommendations")
    for r in recs:
        st.info(f"💡 {r}")

with res_col2:
    st.header("Score Breakdown")
    df = pd.DataFrame({
        "Dimension": dimensions,
        "Score": scores
    })
    st.dataframe(df, hide_index=True, width='stretch')

# Risk Heatmap (Bar Chart)
st.header("Risk Distribution per Dimension")
df_risk = pd.DataFrame({
    "Dimension": dimensions,
    "Risk Level": [5 - s for s in scores]
})
import plotly.express as px
fig_risk = px.bar(df_risk, x="Dimension", y="Risk Level", 
                 color="Risk Level", color_continuous_scale="Reds",
                 title="Higher bar = Higher Risk")
st.plotly_chart(fig_risk, width='stretch')

st.success("Analysis complete. You can take a screenshot for your report.")
