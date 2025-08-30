import streamlit as st
import plotly.graph_objects as go
import math

st.set_page_config(page_title="Poker GTO Helper", page_icon="♠️", layout="wide")
st.title("♠️ Poker GTO Decision Helper — Deployable Demo")
st.caption("Minimal version with Plotly table + Streamlit")

# Example pot + players
players = 6
pot = 15

fig = go.Figure()
fig.update_layout(width=600, height=400, plot_bgcolor="#0b1225", paper_bgcolor="#0b1225",
                  xaxis=dict(visible=False), yaxis=dict(visible=False))

# Draw table circle
fig.add_shape(type="circle", x0=0, y0=0, x1=1, y1=1, line=dict(color="white"))

# Add players around the circle
for i in range(players):
    angle = 2 * math.pi * i / players
    x = 0.5 + 0.4 * math.cos(angle)
    y = 0.5 + 0.4 * math.sin(angle)
    fig.add_annotation(x=x, y=y, text=f"Seat {i}", showarrow=False, font=dict(color="white"))

# Show pot
fig.add_annotation(x=0.5, y=0.5, text=f"POT: {pot} BB", showarrow=False, font=dict(color="yellow", size=16))

st.plotly_chart(fig)
