import streamlit as st
import joblib
import pandas as pd
from utils.log_scoring import calculate_log_threat_score
from nlp_analyzer import analyze_log
from log_score import calculate_log_threat_score


@st.cache_resource
def load_nlp_model():
    data = joblib.load("nlp_log_model.pkl")
    return data["model"], data["label_encoders"]

model, label_encoders = load_nlp_model()
