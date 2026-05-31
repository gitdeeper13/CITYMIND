"""CSII governance dashboard layout."""

import streamlit as st
import plotly.graph_objects as go


def create_dashboard(uhi_value: float, signal: str, scores: dict):
    """Create full UHI governance dashboard."""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=uhi_value,
            title={"text": "UHI Score"},
            gauge={
                "axis": {"range": [0, 1]},
                "bar": {"color": _get_color(uhi_value)},
                "steps": [
                    {"range": [0, 0.55], "color": "red"},
                    {"range": [0.55, 0.70], "color": "orange"},
                    {"range": [0.70, 0.85], "color": "yellow"},
                    {"range": [0.85, 1.0], "color": "green"},
                ]
            }
        ))
        st.plotly_chart(fig)
    
    with col2:
        st.metric("Urban Signal", signal)
    
    with col3:
        for name, score in scores.items():
            st.metric(name.capitalize(), f"{score:.3f}")


def _get_color(uhi: float) -> str:
    if uhi >= 0.85:
        return "green"
    elif uhi >= 0.70:
        return "yellow"
    elif uhi >= 0.55:
        return "orange"
    else:
        return "red"
