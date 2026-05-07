import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Kodak vs Fujifilm Analysis", layout="wide")

st.markdown("""
    <style>
    .case-card {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 8px 15px rgba(0,0,0,0.1);
        margin-bottom: 20px;
        border-top: 5px solid #1e3c72;
        color: #1a1a1a; /* Explicit dark text */
    }
    .case-card h3 {
        color: #1e3c72 !important;
        margin-top: 0;
    }
    .case-card ul {
        color: #333333 !important;
    }
    .case-card li {
        margin-bottom: 10px;
    }
    .fail { border-top: 5px solid #d9534f; }
    .success { border-top: 5px solid #5cb85c; }
    h1, h2, h3 {
        color: #3b82f6 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📉 Kodak vs Fujifilm: A Tale of Two Responses")

st.write("""
The transition from analog to digital photography is one of the most studied examples of technological disruption. 
While both companies saw the digital wave coming, their organizational responses were vastly different.
""")

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="case-card fail"><h3>🔴 Why Kodak Failed</h3><ul>'
                '<li><b>Sunk Cost Fallacy:</b> Heavy investment in film manufacturing made them reluctant to cannibalize their own revenue.</li>'
                '<li><b>Cultural Inertia:</b> A leadership mindset rooted in the "razor and blade" model (sell cameras cheap, make money on film).</li>'
                '<li><b>Delayed Timing:</b> Although they invented the first digital camera, they delayed its launch to protect film.</li>'
                '<li><b>Inflexible Structure:</b> Rigid hierarchical structure that suppressed innovation from below.</li>'
                '</ul></div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="case-card success"><h3>🟢 Why Fujifilm Survived</h3><ul>'
                '<li><b>Diversification:</b> Leveraged film expertise (collagen, oxidation) to enter cosmetics and healthcare.</li>'
                '<li><b>"Second Foundation":</b> Under CEO Shigetaka Komori, they launched a massive restructuring program.</li>'
                '<li><b>Technological Adaptation:</b> Actively invested in LCD screen materials and high-end digital cameras.</li>'
                '<li><b>Agile Culture:</b> A willingness to abandon old business models to survive in the long term.</li>'
                '</ul></div>', unsafe_allow_html=True)

st.header("Strategic Comparison")

data = {
    'Category': ['Core Philosophy', 'Innovation Approach', 'Diversification', 'Leadership Style', 'Technology Pivot'],
    'Kodak': ['Product-Centric (Film)', 'Protective/Slow', 'Low (Mainly Imaging)', 'Conservative/Hierarchical', 'Reactive'],
    'Fujifilm': ['Capability-Centric', 'Explorative/Fast', 'High (Cosmetics, Pharma)', 'Visionary/Decisive', 'Proactive']
}

df = pd.DataFrame(data)
st.table(df)

st.header("Key Technology Management Concepts")

c1, c2, c3 = st.columns(3)

with c1:
    st.subheader("1. Disruptive Innovation")
    st.write("Clayton Christensen's theory: Kodak focused on sustaining innovation for film, while digital (the disruptor) started at the low end and eventually took over.")

with c2:
    st.subheader("2. Organizational Ambidexterity")
    st.write("The ability to *exploit* existing assets (film) while *exploring* new domains (digital/healthcare). Fujifilm was ambidextrous; Kodak was not.")

with c3:
    st.subheader("3. S-Curve Management")
    st.write("Film was at the top of its S-curve (maturity). Fujifilm successfully jumped to new S-curves, whereas Kodak tried to stretch the existing one too far.")

st.divider()
st.subheader("The Result")
st.info("Kodak filed for Chapter 11 bankruptcy in 2012. Fujifilm remains a multi-billion dollar diversified technology leader today.")
