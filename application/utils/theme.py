import streamlit as st

def apply_theme():
    """Applies the Anthropic Claude-inspired CSS theme to the Streamlit app."""
    custom_css = """
    <style>
        /* Base typography */
        @import url('https://fonts.googleapis.com/css2?family=Georgia&family=Arial&display=swap');

        html, body, [class*="css"] {
            font-family: 'Arial', sans-serif !important;
            color: #141413 !important;
            line-height: 1.60 !important;
            background-color: #f5f4ed !important;
        }

        /* Headings: Anthropic Serif (Georgia fallback) */
        h1, h2, h3, h4, h5, h6, .st-emotion-cache-10trblm {
            font-family: 'Georgia', serif !important;
            color: #141413 !important;
            font-weight: 500 !important;
        }
        
        h1 {
            font-size: 4rem !important;
            line-height: 1.10 !important;
        }
        
        h2 {
            font-size: 3.25rem !important;
            line-height: 1.20 !important;
        }

        h3 {
            font-size: 2.3rem !important;
            line-height: 1.30 !important;
        }

        /* Main container and sidebar background */
        .stApp {
            background-color: #f5f4ed !important;
        }
        
        [data-testid="stSidebar"] {
            background-color: #faf9f5 !important;
            border-right: 1px solid #f0eee6 !important;
        }
        
        [data-testid="stSidebar"] h1 {
            font-size: 2rem !important;
            line-height: 1.20 !important;
        }
        
        [data-testid="stSidebar"] h2 {
            font-size: 1.5rem !important;
            line-height: 1.20 !important;
        }

        /* Buttons */
        div.stButton > button {
            background-color: #e8e6dc !important;
            color: #4d4c48 !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 8px 16px !important;
            box-shadow: 0px 0px 0px 1px #d1cfc5 !important;
            font-weight: 500 !important;
            transition: all 0.2s ease;
        }

        div.stButton > button:hover {
            box-shadow: 0px 0px 0px 1px #4d4c48 !important;
        }

        div.stButton > button[kind="primary"] {
            background-color: #c96442 !important;
            color: #faf9f5 !important;
            box-shadow: 0px 0px 0px 1px #c96442 !important;
        }

        div.stButton > button[kind="primary"]:hover {
            opacity: 0.9 !important;
        }

        /* File Uploader */
        [data-testid="stFileUploadDropzone"] {
            background-color: #faf9f5 !important;
            border: 1px solid #e8e6dc !important;
            border-radius: 12px !important;
            color: #5e5d59 !important;
        }

        /* Cards/Metric */
        [data-testid="stMetricValue"] {
            font-family: 'Georgia', serif !important;
            color: #141413 !important;
            font-size: 2.5rem !important;
            font-weight: 500 !important;
        }
        
        [data-testid="stMetricLabel"] {
            font-family: 'Arial', sans-serif !important;
            color: #5e5d59 !important;
            font-weight: 500 !important;
        }

        [data-testid="stMetricDelta"] > div {
            color: #c96442 !important; /* Terracotta delta */
        }
        
        [data-testid="stMetricDelta"] svg {
            fill: #c96442 !important; 
        }

        /* Dataframe */
        [data-testid="stDataFrame"] {
            background-color: #faf9f5 !important;
            border: 1px solid #f0eee6 !important;
            border-radius: 8px !important;
        }
        
        /* Expander */
        [data-testid="stExpander"] {
            background-color: #faf9f5 !important;
            border: 1px solid #e8e6dc !important;
            border-radius: 8px !important;
        }
        
        [data-testid="stExpander"] summary {
            font-family: 'Georgia', serif !important;
            color: #141413 !important;
        }

        /* Tabs */
        [data-testid="stTabs"] button {
            font-family: 'Georgia', serif !important;
            color: #5e5d59 !important;
            font-size: 1.1rem !important;
        }
        [data-testid="stTabs"] button[aria-selected="true"] {
            color: #141413 !important;
            border-bottom-color: #c96442 !important;
        }
        
        /* Info/Success/Warning boxes */
        .stAlert {
            border-radius: 8px !important;
            box-shadow: 0px 0px 0px 1px #d1cfc5 !important;
        }
        
        [data-testid="stAlert"] [role="alert"] {
            color: #141413 !important;
        }

    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)
