"""Streamlit application entry point for CITYMIND dashboard."""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

from citymind.pipeline import CityMindAssessor


def run_dashboard():
    """Launch the CITYMIND monitoring dashboard."""
    st.set_page_config(
        page_title="CITYMIND Dashboard",
        page_icon="🏙️",
        layout="wide"
    )
    
    st.title("🏙️ CITYMIND - Urban Health Intelligence Dashboard")
    st.markdown("*Independent Subsystem Modeling with AI-Enhanced Aggregation*")
    
    # Initialize assessor
    assessor = CityMindAssessor()
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Controls")
        refresh = st.button("🔄 Refresh Data", type="primary")
        ai_enabled = st.checkbox("🤖 AI Enhancement", value=True)
        
        st.markdown("---")
        st.markdown("### 🏗️ Urban Subsystems")
        st.markdown("- 🚗 Transport Flow")
        st.markdown("- 👥 Population Density")
        st.markdown("- ⚡ Energy Consumption")
        st.markdown("- 🚶 Mobility Behavior")
        st.markdown("- 🏗️ Infrastructure Load")
        
        st.markdown("---")
        st.markdown("### 📊 Governance Thresholds")
        st.markdown("🟢 UHI ≥ 0.85 - Optimized")
        st.markdown("🟠 0.70 ≤ UHI < 0.85 - Stressed")
        st.markdown("🟠 0.55 ≤ UHI < 0.70 - Mitigation")
        st.markdown("🔴 UHI < 0.55 - Critical")
    
    # Get results
    if ai_enabled:
        assessor.ai_enhancement = True
    else:
        assessor.ai_enhancement = False
    
    result = assessor.evaluate()
    
    # Main dashboard
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # UHI Gauge
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=result.uhi_result.uhi,
            title={"text": "Urban Health Index (UHI)"},
            gauge={
                "axis": {"range": [0, 1], "tickwidth": 1},
                "bar": {"color": _get_uhi_color(result.uhi_result.uhi)},
                "steps": [
                    {"range": [0, 0.55], "color": "#C0392B", "name": "Critical"},
                    {"range": [0.55, 0.70], "color": "#E67E22", "name": "Mitigation"},
                    {"range": [0.70, 0.85], "color": "#F39C12", "name": "Stressed"},
                    {"range": [0.85, 1.0], "color": "#27AE60", "name": "Optimized"}
                ],
                "threshold": {
                    "line": {"color": "black", "width": 4},
                    "thickness": 0.75,
                    "value": result.uhi_result.uhi
                }
            }
        ))
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Signal badge
        signal_color = {
            "🟢 OPTIMIZED_URBAN_FLOW": "green",
            "🟠 STRESSED_SUBSYSTEM_WARNING": "orange",
            "🟠 SYSTEMIC_MITIGATION_PHASE": "orange",
            "🔴 CRITICAL_INFRASTRUCTURE_BREACH": "red"
        }.get(result.uhi_result.signal.value, "gray")
        
        st.markdown(f"""
        <div style="background-color: {signal_color}20; padding: 15px; border-radius: 10px; text-align: center;">
            <h2>{result.uhi_result.signal.value}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.metric("🚗 Transport", f"{result.uhi_result.transport_score:.3f}")
        st.metric("👥 Population", f"{result.uhi_result.population_score:.3f}")
        st.metric("⚡ Energy", f"{result.uhi_result.energy_score:.3f}")
    
    with col3:
        st.metric("🚶 Mobility", f"{result.uhi_result.mobility_score:.3f}")
        st.metric("🏗️ Infrastructure", f"{result.uhi_result.infrastructure_score:.3f}")
        st.metric("🤖 AI Anomaly", "Detected" if result.anomaly_detected else "None")
    
    # Subsystem scores chart
    st.markdown("---")
    st.subheader("📊 Subsystem Performance")
    
    scores_df = pd.DataFrame({
        "Subsystem": ["Transport", "Population", "Energy", "Mobility", "Infrastructure"],
        "Score": [
            result.uhi_result.transport_score,
            result.uhi_result.population_score,
            result.uhi_result.energy_score,
            result.uhi_result.mobility_score,
            result.uhi_result.infrastructure_score
        ],
        "Weight": [
            result.ai_weights.get("transport", 0.2),
            result.ai_weights.get("population", 0.2),
            result.ai_weights.get("energy", 0.2),
            result.ai_weights.get("mobility", 0.2),
            result.ai_weights.get("infrastructure", 0.2)
        ]
    })
    
    fig = px.bar(scores_df, x="Subsystem", y="Score", color="Score",
                 color_continuous_scale="RdYlGn", range_color=[0, 1],
                 title="Subsystem Health Scores")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # AI weights
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🤖 AI-Optimized Weights")
        weights_df = pd.DataFrame({
            "Subsystem": list(result.ai_weights.keys()),
            "Weight": list(result.ai_weights.values())
        })
        fig = px.pie(weights_df, values="Weight", names="Subsystem", title="Weight Distribution")
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📈 Forecast")
        if result.forecast_uhi:
            st.metric("48h UHI Forecast", f"{result.forecast_uhi:.3f}")
            trend = result.forecast_uhi - result.uhi_result.uhi
            st.metric("Trend", f"{trend:+.3f}", delta=trend)
        else:
            st.info("AI enhancement disabled. Enable AI for forecasting.")
        
        # Governance action
        st.subheader("📋 Recommended Action")
        action = assessor.uhi.get_governance_action(result.uhi_result.signal)
        st.info(action)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: gray; font-size: 12px;">
        CITYMIND v1.0.0 | Urban Human Systems Intelligence | 
        Independent Subsystem Modeling with AI-Enhanced Aggregation
    </div>
    """, unsafe_allow_html=True)


def _get_uhi_color(uhi: float) -> str:
    if uhi >= 0.85:
        return "#27AE60"
    elif uhi >= 0.70:
        return "#F39C12"
    elif uhi >= 0.55:
        return "#E67E22"
    else:
        return "#C0392B"


if __name__ == "__main__":
    run_dashboard()
