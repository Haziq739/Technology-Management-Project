import streamlit as st

st.set_page_config(page_title="About Project", layout="wide")

st.title("ℹ️ About the Project")

st.markdown("""
### Project Overview
This application was developed as a final project for the **Technology Management** course. 
It explores the dynamics of technological disruption using the classic Kodak vs. Fujifilm case study 
and provides a modern framework for assessing disruption readiness.

### Key Learning Objectives
1.  **Analyze** the root causes of organizational failure during technological shifts.
2.  **Evaluate** successful adaptation strategies (Ambidexterity, Diversification).
3.  **Implement** a digital tool to support strategic decision-making.
4.  **Discuss** the ethical implications of rapid technological change.

### Tech Stack
- **Backend:** Python
- **UI Framework:** Streamlit
- **Data Visualization:** Plotly, Pandas
- **Logic:** Custom rule-based recommendation engine

---
### 🎓 Project Credits
- **Course:** Technology Management
- **Project:** Disruption Response Analyzer
- **Framework:** 8-Dimension Readiness Model
- **Date:** May 2026

*Developed for Academic Presentation Purposes.*
""", unsafe_allow_html=True)

st.sidebar.success("Thank you for exploring this project!")
