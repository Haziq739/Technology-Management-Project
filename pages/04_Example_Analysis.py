import streamlit as st
import pandas as pd
from utils.logic import calculate_metrics, get_recommendations, create_radar_chart, create_gauge_chart

st.set_page_config(page_title="Example Analysis: Tesla", layout="wide")

st.title("⚡ Real-World Analysis: Tesla Inc.")

st.write("""
In this section, we apply our Disruption-Readiness Framework to **Tesla**, 
the company that famously disrupted the traditional internal combustion engine (ICE) automotive industry.
""")

# Sample Scores for Tesla
tesla_dimensions = [
    "Strategic Vision",
    "Innovation Culture",
    "Technology Adaptability",
    "Leadership Support",
    "Knowledge Sharing",
    "Organizational Flexibility",
    "Ecosystem Collaboration",
    "Ethical Responsibility"
]
tesla_scores = [5, 5, 5, 5, 4, 4, 3, 3] # High readiness, some ethical/ecosystem challenges

metrics = calculate_metrics(tesla_scores)

col1, col2 = st.columns([1, 1])

with col1:
    st.plotly_chart(create_gauge_chart(metrics['percentage']), width='stretch')
    st.subheader("Why These Scores?")
    st.write("""
    - **Strategic Vision (5/5):** Clear goal of accelerating the world's transition to sustainable energy.
    - **Innovation Culture (5/5):** 'First principles' thinking and aggressive R&D.
    - **Technology Adaptability (5/5):** Over-the-air (OTA) updates and vertical integration of batteries.
    - **Leadership Support (5/5):** Elon Musk is a visionary (though controversial) leader deeply committed to tech.
    """)

with col2:
    st.plotly_chart(create_radar_chart(tesla_scores, tesla_dimensions), width='stretch')
    st.write("""
    - **Knowledge Sharing (4/5):** Highly integrated but sometimes siloed by high-pressure environments.
    - **Organizational Flexibility (4/5):** Ability to redesign parts (like microchips) during supply chain crises.
    - **Ecosystem Collaboration (3/5):** Tendency to do everything in-house (vertical integration) rather than partnering.
    - **Ethical Responsibility (3/5):** Concerns over autopilot safety and supply chain labor (cobalt mining).
    """)

st.divider()

st.header("Strategic Lessons from Tesla")
l1, l2, l3 = st.columns(3)

with l1:
    st.markdown("### 1. Vertical Integration")
    st.write("By owning the battery tech and the software, Tesla avoids the 'dependency trap' that slowed down traditional automakers.")

with l2:
    st.markdown("### 2. Software-First Mindset")
    st.write("Tesla treats cars like computers on wheels. This allows them to pivot faster than manufacturers using legacy mechanical designs.")

with l3:
    st.markdown("### 3. High Risk, High Reward")
    st.write("Tesla's readiness comes from its willingness to fail fast—a trait many established firms lack.")
