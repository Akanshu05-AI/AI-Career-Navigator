import streamlit as st


def apply_custom_css():
    st.markdown("""
    <style>

    .stApp {
        background-color: #080F1E;
    }

    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stSidebar"] {
        background-color: #0D1728;
        border-right: 1px solid #243047;
    }

    [data-testid="stMetric"] {
        background: #111C2E;
        border: 1px solid #243047;
        border-radius: 16px;
        padding: 22px;
    }

    [data-testid="stMetricValue"] {
        color: #A5B4FC;
        font-weight: 700;
    }

    .stButton > button,
    .stDownloadButton > button,
    .stFormSubmitButton > button {
        border-radius: 10px;
        min-height: 44px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        border-color: #818CF8;
    }

    [data-testid="stForm"] {
        background: #111C2E;
        border: 1px solid #243047;
        border-radius: 16px;
        padding: 24px;
    }

    [data-testid="stChatMessage"] {
        background: #111C2E;
        border: 1px solid #243047;
        border-radius: 14px;
        padding: 16px;
        margin-bottom: 12px;
    }

    .hero-banner {
        background: linear-gradient(
            135deg, #1E1B4B, #172554
        );
        border: 1px solid #3730A3;
        border-radius: 22px;
        padding: 36px;
        margin-bottom: 24px;
    }

    .hero-banner h1 {
        color: #FFFFFF;
        font-size: 42px;
        margin-bottom: 12px;
    }

    .hero-banner p {
        color: #CBD5E1;
        font-size: 17px;
        line-height: 1.7;
    }

    .career-card {
        background: #111C2E;
        border: 1px solid #243047;
        border-radius: 16px;
        padding: 24px;
        min-height: 220px;
        margin-bottom: 16px;
    }

    .career-card:hover {
        border-color: #818CF8;
    }

    .career-card h3 {
        color: #F8FAFC;
    }

    .career-card p {
        color: #94A3B8;
        line-height: 1.6;
    }

    .tech-tag {
        display: inline-block;
        background: #1E293B;
        color: #A5B4FC;
        border-radius: 20px;
        padding: 5px 12px;
        font-size: 12px;
        margin: 3px;
    }

    .app-footer {
        text-align: center;
        color: #94A3B8;
        font-size: 13px;
        padding: 24px;
        margin-top: 32px;
        border-top: 1px solid #243047;
    }

    </style>
    """, unsafe_allow_html=True)
