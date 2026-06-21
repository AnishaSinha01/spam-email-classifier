import streamlit as st

def apply_styles():
    st.markdown("""
    <style>
    .stApp{
        background-color:#F3EEFF;
    }

    div.stButton > button{
        background-color:#9D4EDD;
        color:white;
        font-weight:600;
        border:none;
        border-radius:8px;
    }
                
    div.stButton > button:hover{
        background-color:#7B2CBF;
    }

    .stTextArea textarea {
    background-color: white !important;
    border: none !important;
    box-shadow: 0 2px 8px rgba(157, 78, 221, 0.08) !important;
    }
                
    
    
    </style>
    """, unsafe_allow_html=True)