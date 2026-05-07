import streamlit as st

st.set_page_config(
    page_title="Disruption Response Analyzer",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for a premium look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .hero-section {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: white;
        padding: 3rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 8px 15px rgba(0,0,0,0.1);
        height: 100%;
        border-left: 5px solid #1e3c72;
        color: #1a1a1a; /* Explicit dark text */
    }
    .card h3 {
        color: #1e3c72 !important;
        margin-top: 0;
    }
    .card p {
        color: #444444 !important;
    }
    h1, h2, h3 {
        color: #3b82f6 !important; /* Vibrant blue for better contrast */
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    # Sidebar
    st.sidebar.title("🛠️ Project Menu")
    st.sidebar.info("Navigate through the project sections using the sidebar.")

    # Hero Section
    st.markdown('<div class="hero-section"><h1>Disruption Response Analyzer</h1><p>Strategic Technology Management Decision Support Tool</p></div>', unsafe_allow_html=True)

    # Intro Section
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("What is Technological Disruption?")
        st.write("""
        Technological disruption occurs when a new technology or business model enters an industry and fundamentally changes the way business is conducted, 
        often rendering established market leaders obsolete. 
        
        The classic example is the shift from **Film Photography** to **Digital Imaging**, where Kodak struggled while Fujifilm thrived.
        """)
        
        st.subheader("Why This Analyzer?")
        st.write("""
        This tool is designed for Technology Managers to evaluate a company's readiness for upcoming technological shifts. 
        By analyzing 8 core dimensions of disruption-readiness, it provides a data-driven score and strategic recommendations 
        to ensure organizational longevity.
        """)

    with col2:
        st.info("📊 Strategic Analysis Mode: Ready")

    st.divider()

    # Features / Workflow
    st.header("Project Features")
    f1, f2, f3, f4 = st.columns(4)
    
    with f1:
        st.markdown('<div class="card"><h3>Case Analysis</h3><p>Detailed comparison of Kodak and Fujifilm\'s response to digital photography.</p></div>', unsafe_allow_html=True)
    with f2:
        st.markdown('<div class="card"><h3>8-D Framework</h3><p>Comprehensive framework evaluating Strategy, Culture, and Adaptability.</p></div>', unsafe_allow_html=True)
    with f3:
        st.markdown('<div class="card"><h3>Live Analyzer</h3><p>Interactive tool to score any company and visualize its risk profile.</p></div>', unsafe_allow_html=True)
    with f4:
        st.markdown('<div class="card"><h3>Strategy Engine</h3><p>Automated recommendation engine based on Technology Management logic.</p></div>', unsafe_allow_html=True)

    st.divider()

    # Workflow Diagram (Simple)
    st.header("Analyzer Workflow")
    st.success("✅ Workflow: Input Data → Calculate Readiness → Generate Recommendations → Professional Dashboard")

    st.sidebar.markdown("---")
    st.sidebar.write("Created for: **Technology Management Course**")
    st.sidebar.write("Project: **Disruption Response Analyzer**")

if __name__ == "__main__":
    main()
