import streamlit as st

st.set_page_config(page_title="Ethics & Limitations", layout="wide")

st.title("⚖️ Ethics & Limitations in Tech Analysis")

st.write("""
Every technology management tool, including this analyzer, has boundaries. 
Understanding these is crucial for professional decision-making.
""")

col1, col2 = st.columns(2)

with col1:
    st.header("Critical Limitations")
    st.warning("⚠️ **Subjective Scoring:** The results depend on the user's perception of a company. Different managers might score the same company differently.")
    st.warning("⚠️ **Information Gap:** External analysts often lack access to internal R&D data or 'closed-door' leadership strategies.")
    st.warning("⚠️ **Static Snapshot:** Disruption readiness is dynamic. A company that is ready today might become rigid tomorrow (Success Trap).")
    st.warning("⚠️ **Oversimplification:** 8 dimensions cannot capture the full complexity of a multi-national corporation.")

with col2:
    st.header("Ethical Considerations")
    st.info("🛡️ **Algorithmic Bias:** Automated recommendations can sometimes favor aggressive growth over sustainable/ethical practices.")
    st.info("🛡️ **Impact on Jobs:** Disruption often leads to job displacement. Technology managers have an ethical duty to plan for workforce reskilling.")
    st.info("🛡️ **Data Privacy:** Using the analyzer on competitors requires ethical boundaries regarding corporate espionage and data usage.")
    st.info("🛡️ **Responsible Innovation:** Innovation shouldn't come at the cost of societal safety or environmental health.")

st.divider()

st.subheader("Professional Disclaimer")
st.caption("""
This tool is for educational and strategic support purposes. 
Final technology management decisions should involve multidisciplinary teams, 
extensive market research, and risk assessment audits.
""")
