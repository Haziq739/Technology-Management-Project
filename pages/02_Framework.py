import streamlit as st

st.set_page_config(page_title="Evaluation Framework", layout="wide")

st.title("🏗️ Disruption-Readiness Framework")

st.write("""
To avoid the 'Kodak Trap', technology managers must evaluate their organizations across eight critical dimensions. 
This framework provides a holistic view of a company's ability to withstand and capitalize on technological disruption.
""")

dimensions = [
    {
        "title": "1. Strategic Vision",
        "desc": "The clarity and longevity of the company's long-term technology roadmap.",
        "importance": "High - Guides resource allocation during uncertainty.",
        "risk": "Lack of vision leads to reactive decision-making and wasted R&D."
    },
    {
        "title": "2. Innovation Culture",
        "desc": "The internal environment's openness to experimentation and tolerance for failure.",
        "importance": "Critical - Determines how fast new ideas are generated and tested.",
        "risk": "Rigid cultures stifle disruptive ideas to protect existing products."
    },
    {
        "title": "3. Technology Adaptability",
        "desc": "The speed at which the organization can pivot its core technical capabilities.",
        "importance": "High - Essential for moving between technology S-curves.",
        "risk": "Legacy systems and technical debt can anchor a company to the past."
    },
    {
        "title": "4. Leadership Support",
        "desc": "The commitment of top-level management to transformation and change.",
        "importance": "Very High - Change requires top-down mandate and resource backing.",
        "risk": "Without support, innovation labs remain 'innovation theater' without impact."
    },
    {
        "title": "5. Knowledge Sharing",
        "desc": "The efficiency of information flow across departments and hierarchies.",
        "importance": "Medium - Prevents silos and allows for cross-pollination of ideas.",
        "risk": "Information silos hide emerging threats from decision-makers."
    },
    {
        "title": "6. Organizational Flexibility",
        "desc": "The ability to restructure teams and processes quickly in response to market shifts.",
        "importance": "High - Enables rapid response to new competitors.",
        "risk": "Bureaucracy slows down response time in fast-moving markets."
    },
    {
        "title": "7. Ecosystem Collaboration",
        "desc": "The strength of partnerships with startups, universities, and industry peers (Open Innovation).",
        "importance": "Medium - Provides access to external expertise and early warning signals.",
        "risk": "Closed innovation models miss out on external breakthroughs."
    },
    {
        "title": "8. Ethical Responsibility",
        "desc": "The consideration of societal and environmental impacts of technology adoption.",
        "importance": "Growing - Affects brand reputation and regulatory compliance.",
        "risk": "Unethical tech adoption can lead to legal battles and public backlash."
    }
]

for dim in dimensions:
    with st.expander(dim['title']):
        st.write(f"**Description:** {dim['desc']}")
        st.write(f"**Importance:** {dim['importance']}")
        st.error(f"**Risk Impact:** {dim['risk']}")
        st.write("---")
        st.write("**Scoring Scale:**")
        st.caption("1 (Very Weak) to 5 (Excellent)")

st.divider()

st.header("Scoring Logic Interpretation")
col1, col2, col3, col4 = st.columns(4)

col1.metric("80-100%", "Highly Ready", delta="Low Risk")
col2.metric("60-79%", "Moderately Ready", delta="Medium Risk", delta_color="off")
col3.metric("40-59%", "Vulnerable", delta="High Risk", delta_color="inverse")
col4.metric("<40%", "High Risk", delta="Critical", delta_color="inverse")
