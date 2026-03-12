import streamlit as st

# Configure page
st.set_page_config(
    page_title="AI Skin Analyzer",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Inter', sans-serif;
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    .css-12oz5g7 {
        padding-top: 2rem;
    }
    h1, h2, h3 {
        color: #2d3748;
    }
    .card {
        background-color: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Session State for Navigation
if "page" not in st.session_state:
    st.session_state.page = "Login"
if "user_email" not in st.session_state:
    st.session_state.user_email = None

# Navigation Logic for internal App pages
def navigate_to(page_name):
    st.session_state.page = page_name
    st.rerun()

# Main Entry Point
def main():
    st.sidebar.markdown("<h2 style='text-align: center; color: #764ba2;'><i class='fa-solid fa-sparkles'></i> Menu</h2>", unsafe_allow_html=True)
    
    # Global navigation (App vs About)
    app_mode = st.sidebar.radio("Navigation pane", ["App", "About AI Skin Analyzer"])

    if app_mode == "About AI Skin Analyzer":
        from views.about import about_page
        about_page()
    else:
        # Internal app state routing
        if st.session_state.page == "Login":
            from views.login import login_page
            login_page()
        elif st.session_state.page == "Survey":
            from views.survey import survey_page
            survey_page()
        elif st.session_state.page == "Analysis":
            from views.analysis import analysis_page
            analysis_page()

if __name__ == "__main__":
    main()