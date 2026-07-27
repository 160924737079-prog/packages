import streamlit as st


import pandas as pd
import joblib

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Placement Package Prediction",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ==========================================================
# Load Trained Model
# ==========================================================

model = joblib.load("placement_package_model.pkl")

# ==========================================================
# Custom CSS
# ==========================================================

st.markdown("""
<style>

/* ==========================================================
   Background Image
========================================================== */

.stApp{

background-image:
linear-gradient(rgba(255,255,255,0.08),
rgba(255,255,255,0.08)),
url("https://www.lords.ac.in/wp-content/uploads/2022/03/CareersHomePage.jpg");

background-size:cover;

background-position:center;

background-repeat:no-repeat;

background-attachment:fixed;

}

/* ==========================================================
   Main Container
========================================================== */

.main .block-container{

max-width:850px;

background:rgba(255,255,255,0.96);

padding:40px;

border-radius:22px;

box-shadow:0px 12px 35px rgba(0,0,0,.30);

margin-top:40px;

margin-bottom:40px;

}

/* ==========================================================
   Title
========================================================== */

h1{

text-align:center;

color:#00695C !important;

font-size:42px !important;

font-weight:800 !important;

margin-bottom:8px;

}

/* Bold headings above widgets */

h4{

    color:#000000 !important;

    font-size:22px !important;

    font-weight:900 !important;

    margin-bottom:-8px;

}

/* ==========================================================
   Subtitle
========================================================== */

.subtitle{

text-align:center;

font-size:18px;

font-weight:600;

color:#444444;

margin-bottom:30px;

}

/* ==========================================================
   Widget Labels
========================================================== */

div[data-testid="stWidgetLabel"]{

font-size:18px !important;

font-weight:800 !important;

color:#000000 !important;

}

div[data-testid="stWidgetLabel"] p{

font-size:18px !important;

font-weight:800 !important;

color:#000000 !important;

}

/* ==========================================================
   Number Inputs
========================================================== */

.stNumberInput input{

background:white !important;

color:black !important;

font-size:17px !important;

font-weight:600 !important;

border-radius:10px;

}

/* ==========================================================
   Selectbox
========================================================== */

.stSelectbox div[data-baseweb="select"]{

background:white !important;

color:black !important;

font-weight:600 !important;

border-radius:10px;

}

/* ==========================================================
   Slider Values
========================================================== */

.stSlider span{

color:black !important;

font-weight:bold !important;

}

/* ==========================================================
   Predict Button
========================================================== */

.stButton>button{

width:100%;

height:58px;

font-size:20px;

font-weight:bold;

border:none;

border-radius:12px;

background:linear-gradient(90deg,#00897B,#26A69A);

color:white;

transition:0.3s;

}

.stButton>button:hover{

transform:scale(1.02);

background:linear-gradient(90deg,#00695C,#00897B);

box-shadow:0px 10px 25px rgba(0,150,136,.40);

}

/* ==========================================================
   Success Box
========================================================== */

.stSuccess{

background:#E8F5E9;

border-radius:12px;

font-weight:bold;

}

/* ==========================================================
   Footer
========================================================== */

.footer{

text-align:center;

font-size:15px;

color:#444;

margin-top:40px;

}

/* ==========================================================
   Hide Streamlit Branding
========================================================== */

#MainMenu{

visibility:hidden;

}

header{

visibility:hidden;

}

footer{

visibility:hidden;

}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# Header
# ==========================================================

st.markdown("""
<h1>🎓 Placement Package Prediction</h1>

<div class="subtitle">
Predict Your Expected Campus Placement Package (LPA)
</div>
""", unsafe_allow_html=True)


# ==========================================================
# Input Fields (Line by Line)
# ==========================================================

st.markdown("#### **CGPA**")
cgpa = st.slider(
    label="cgpa_slider",
    min_value=0.0,
    max_value=10.0,
    value=8.0,
    label_visibility="collapsed"
)

st.markdown("#### **Branch**")
branch = st.selectbox(
    label="branch",
    options=[
        "CSE",
        "ECE",
        "EEE",
        "IT",
        "Mechanical",
        "Civil"
    ],
    label_visibility="collapsed"
)

st.markdown("#### **Internships**")
internships = st.number_input(
    label="internships",
    min_value=0,
    max_value=10,
    value=1,
    label_visibility="collapsed"
)

st.markdown("#### **Projects**")
projects = st.number_input(
    label="projects",
    min_value=0,
    max_value=20,
    value=2,
    label_visibility="collapsed"
)

st.markdown("#### **Coding Skill Score**")
technical = st.slider(
    label="technical",
    min_value=0,
    max_value=100,
    value=70,
    label_visibility="collapsed"
)

st.markdown("#### **Aptitude Score**")
aptitude = st.slider(
    label="aptitude",
    min_value=0,
    max_value=100,
    value=70,
    label_visibility="collapsed"
)

st.markdown("#### **Communication Skill Score**")
communication = st.slider(
    label="communication",
    min_value=0,
    max_value=100,
    value=70,
    label_visibility="collapsed"
)

st.markdown("#### **Certifications**")
certifications = st.number_input(
    label="certifications",
    min_value=0,
    max_value=20,
    value=2,
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)