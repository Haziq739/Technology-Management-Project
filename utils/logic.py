import plotly.graph_objects as go
import plotly.express as px

def calculate_metrics(scores):
    """
    scores: list of 8 integers (1-5)
    """
    max_possible = 40 # 8 dimensions * 5
    total = sum(scores)
    percentage = (total / max_possible) * 100
    avg = total / 8
    risk_pct = 100 - percentage
    
    category = ""
    if percentage >= 80:
        category = "Highly Ready"
    elif percentage >= 60:
        category = "Moderately Ready"
    elif percentage >= 40:
        category = "Vulnerable"
    else:
        category = "High Risk"
        
    return {
        "total": total,
        "percentage": percentage,
        "avg": avg,
        "risk_pct": risk_pct,
        "category": category
    }

def get_recommendations(scores, dimensions):
    recs = []
    for i, score in enumerate(scores):
        if score < 3:
            if i == 0: # Strategic Vision
                recs.append("Develop a 10-year technology roadmap and shift focus from product to capability.")
            elif i == 1: # Innovation Culture
                recs.append("Implement '20% time' for employees and create an internal venture fund.")
            elif i == 2: # Technology Adaptability
                recs.append("Audit technical debt and invest in modular/scalable architectures.")
            elif i == 3: # Leadership Support
                recs.append("Appoint a Chief Innovation Officer (CINO) with direct reporting to the CEO.")
            elif i == 4: # Knowledge Sharing
                recs.append("Deploy cross-functional project management tools and host internal 'Tech Talks'.")
            elif i == 5: # Organizational Flexibility
                recs.append("Adopt agile methodologies and flatten hierarchical reporting structures.")
            elif i == 6: # Ecosystem Collaboration
                recs.append("Establish a corporate venture capital (CVC) arm to invest in startups.")
            elif i == 7: # Ethical Responsibility
                recs.append("Form an Ethics Committee to review AI and data privacy implications.")
    
    if not recs:
        recs.append("Maintain current momentum and focus on continuous optimization.")
        
    return recs[:5] # Return top 5

def create_radar_chart(scores, dimensions):
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=scores,
        theta=dimensions,
        fill='toself',
        name='Readiness Score',
        line_color='#1e3c72'
    ))
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 5])
        ),
        showlegend=False,
        title="Dimension Performance"
    )
    return fig

def create_gauge_chart(percentage):
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = percentage,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Overall Readiness %"},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "#1e3c72"},
            'steps' : [
                {'range': [0, 40], 'color': "#ff4b4b"},
                {'range': [40, 60], 'color': "#ffa500"},
                {'range': [60, 80], 'color': "#ffff00"},
                {'range': [80, 100], 'color': "#00cc00"}],
        }
    ))
    return fig
