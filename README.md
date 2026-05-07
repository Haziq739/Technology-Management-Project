# Disruption Response Analyzer 🚀

A comprehensive Technology Management decision-support tool analyzing organizational readiness for technological disruption, inspired by the Kodak vs. Fujifilm case study.

## 🛠️ Tech Stack
- **Python 3.13**
- **Streamlit** (Professional UI/UX)
- **Plotly** (Interactive Radar & Gauge Charts)
- **Pandas** (Data Handling)

---

## 🚀 How to Run (Step-by-Step)

Follow these commands in your terminal to get the app running:

### 1. Navigate to the Project Directory
Open your terminal and `cd` into the folder where you saved the project.

### 2. Create and Activate Virtual Environment (Optional but Recommended)
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies
```powershell
pip install streamlit pandas plotly numpy
```

### 4. Run the Application
```powershell
streamlit run app.py
```

---

## 📁 Project Structure
- `app.py`: The professional landing page.
- `pages/`: Contains the 6 main modules (Case Study, Framework, Analyzer, etc.).
- `utils/`: Core logic for scoring and recommendation generation.
- `requirements.txt`: List of all necessary Python libraries.

## 🧠 Key Features
- **Interactive Analyzer**: Score any company across 8 dimensions.
- **Dynamic Dashboards**: Real-time Radar and Gauge charts.
- **Strategic Recommendations**: Automated advice based on low-scoring areas.
- **Tesla Case Study**: A pre-filled real-world example of disruption readiness.
- **Academic Framework**: Covers Organizational Ambidexterity, S-Curves, and Disruptive Innovation.
