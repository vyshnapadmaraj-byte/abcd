import streamlit as st
import time
import pandas as pd
import random

from social_media_shield import SocialMediaShield
from realtime_risk_predictor import RealTimeRiskPredictor

# --- Page Config ---
st.set_page_config(page_title="AI Harassment Prevention", page_icon="🛡️", layout="wide")

st.title("🛡️ AI-Powered Harassment Prevention System")
st.markdown("A comprehensive system combining social media filtering and real-time physical risk prediction.")

# --- Initialization ---
if 'shield' not in st.session_state:
    st.session_state.shield = SocialMediaShield()
if 'predictor' not in st.session_state:
    st.session_state.predictor = RealTimeRiskPredictor()

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'alerts_history' not in st.session_state:
    st.session_state.alerts_history = []

# --- Tabs ---
tab1, tab2, tab3 = st.tabs(["💬 Social Media Shield", "🚨 Real-Time Risk Predictor", "📊 Dashboard"])

# --- Tab 1: Social Media Shield ---
with tab1:
    st.header("Social Media Harassment Detection")
    st.markdown("""
    This module analyzes incoming text messages to detect abusive language, filters harmful content, 
    identifies coordinated bullying, and suggests mental health resources.
    """)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Simulate Incoming Message")
        sender = st.text_input("Sender Username", value="troll_99")
        msg_text = st.text_area("Message Content", value="You are an idiot and should just leave.")
        
        if st.button("Send Message", type="primary"):
            # Process via Shield module
            result = st.session_state.shield.process_message(sender, msg_text)
            st.session_state.chat_history.append(result)
            
            if result['coordination_alert']:
                st.session_state.alerts_history.append("⚠️ Coordinated Bullying Detected!")
                st.toast("Coordinated Bullying Detected!", icon="⚠️")
                
            if result['is_abusive']:
                st.error("Message Blocked: Abusive content detected.")
            else:
                st.success("Message Allowed: Content looks safe.")
                
    with col2:
        st.subheader("Recent Activity")
        for chat in reversed(st.session_state.chat_history[-5:]):
            with st.container():
                if chat['is_abusive']:
                    st.markdown(f"**Blocked from @{chat['sender']}**")
                    st.caption(f"Reason: Toxicity Score {chat['toxicity_score']}")
                    if chat['support_suggestion']:
                        st.info(f"💡 Support Suggestion: {chat['support_suggestion']}")
                else:
                    st.markdown(f"**Allowed from @{chat['sender']}** : {chat['text']}")
            st.divider()

# --- Tab 2: Real-Time Risk Predictor ---
with tab2:
    st.header("Real-Time Physical Risk Predictor")
    st.markdown("""
    Analyzes physical threats based on voice distress, body language aggression, and proximity.
    *(Adjust the sliders below to simulate sensor inputs.)*
    """)
    
    col3, col4 = st.columns([1, 1])
    
    with col3:
        st.subheader("Sensor Simulator")
        audio_volume = st.slider("Audio Volume/Distress (Length)", 0, 150, 50)
        proximity_dist = st.slider("Proximity (Meters)", 0.0, 10.0, 3.0, step=0.1)
        body_language_agression = st.selectbox("Body Language Pattern", ["Neutral", "Fidgeting", "Aggressive Pointing", "Raised Fists"])
        
        # Mapping UI selection to mock representations
        mock_audio = "a" * audio_volume
        mock_frame = "Aggressive Pointing" if body_language_agression in ["Aggressive Pointing", "Raised Fists"] else None
        
        if st.button("Analyze Current Environment", type="primary"):
            risk_result = st.session_state.predictor.assess_overall_risk(
                audio_data=mock_audio,
                video_frame=mock_frame,
                target_distance=proximity_dist
            )
            
            st.session_state.latest_risk = risk_result
            
            if risk_result['danger_detected']:
                st.session_state.alerts_history.append("🚨 Physical Danger Alert Triggered!")

    with col4:
        st.subheader("Risk Analysis Report")
        if 'latest_risk' in st.session_state:
            res = st.session_state.latest_risk
            
            st.metric("Overall Risk Score", f"{res['risk_score'] * 100:.0f}%")
            
            if res['danger_detected']:
                st.error("🚨 IMMINENT DANGER PREDICTED 🚨")
                st.write("**Contributing Factors:**")
                for factor in res['contributing_factors']:
                    st.markdown(f"- {factor}")
                    
                st.write("**Automated Actions Taken:**")
                for action in res['actions_taken']:
                    st.success(f"✔️ {action}")
            else:
                st.success("✅ Environment appears safe. No immediate escalation risk.")
        else:
            st.info("Run an environment analysis to see results.")

# --- Tab 3: Dashboard ---
with tab3:
    st.header("System Analytics & History")
    
    c1, c2 = st.columns(2)
    stats = st.session_state.shield.get_dashboard_stats()
    
    c1.metric("Total Social Media Threats Blocked", stats['total_blocked'])
    c2.metric("Critical Alerts Logged", len(st.session_state.alerts_history))
    
    st.subheader("Alert Log")
    if not st.session_state.alerts_history:
        st.write("No alerts explicitly triggered yet.")
    for alert in reversed(st.session_state.alerts_history):
        st.warning(alert)
