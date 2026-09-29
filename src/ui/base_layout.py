import streamlit as st 

def home_page_background():
    st.markdown(
        """
        <style>

        .stApp {
            background-color: #5865F2;
        }

        .st-key-student_card,
        .st-key-teacher_card {
            margin-top : 40px;
            background-color: #E0E3FF !important;
            border-radius: 50px !important;
            padding: 20px !important;
        }

        .portal-title {
            text-align: center;
            font-size: 38px !important;
            font-weight: 700;
            color: #3F3F46 !important;
            line-height: 1.1;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

def other_page_background():
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #E0E3FF;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def basic_style():
    st.markdown(
        """
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Bungee&family=Outfit:wght@300;400;500;600;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&family=Outfit:wght@100..900&display=swap');


        /* fonts */

         h1, h2 ,h3{
            font-family: 'Bungee', sans-serif !important;
            font-size : 4rem  !important;
                    
        }
       

        h4, h5, h6,p {
            font-family: 'Outfit', sans-serif;
        }

        
        /* Buttons */

        /* Primary button */
        .stButton > button[kind="primary"] {
            background-color: #5865F2;
            color: white;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.25s ease;
        }

        .stButton > button[kind="primary"]:hover {
            background-color: #4752C4;
            color: white;
            transform: translateY(-2px);
        }

        /* Secondary button */
        .stButton > button[kind="secondary"] {
            background-color: #EB459E;
            color: white;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.25s ease;
        }

        .stButton > button[kind="secondary"]:hover {
            background-color: #C93B87;
            color: white;
            transform: translateY(-2px);
        }

        /* Tertiary button */
        .stButton > button[kind="tertiary"] {
            background-color: #000000;
            color: white;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.25s ease;
        }

        .stButton > button[kind="tertiary"]:hover {
            background-color: #1F1F1F;
            color: white;
            transform: translateY(-2px);
        }

        



        /* Hide top bar of streamlit */
        .block-container {
            padding-top: 0rem;
        }
        #MainMenu, footer, header {
            visibility: hidden;
        }


        </style>
        """,
        unsafe_allow_html=True
    )

