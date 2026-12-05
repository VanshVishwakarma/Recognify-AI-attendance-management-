import streamlit as st 
from src.database.db import create_subject 





@st.dialog(" ")
def create_subject_dialog(teacher_id) :

    st.markdown("""
        <style>
        div[data-testid="stDialog"] > div {
            background-color: #FFFFFF !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <style>
        div[data-testid="stDialog"] button[aria-label="Close"] {
            color: #000000 !important;
            background-color: transparent !important;
            opacity: 1 !important;
        }

        div[data-testid="stDialog"] button[aria-label="Close"] svg {
            color: #000000 !important;
            stroke: #000000 !important;
            fill: #000000 !important;
        }
        </style>
        """, unsafe_allow_html=True)


    st.markdown(
    """
    <p style="
        font-family: 'Bungee', sans-serif;
        font-size: 30px;
        color: #3A3A3A;
        font-weight: 500;
        margin-bottom : 10px;
    ">
        Create New Subject
    </p>
    """,
    unsafe_allow_html=True
    )

    st.markdown(
    "<p style='color: #555555;'>Enter the details of new subject</p>",
    unsafe_allow_html=True
    )
    sub_id = st.text_input("Subject Code" , placeholder = "eg. CS101")
    sub_name = st.text_input("Subject Name" , placeholder = "eg. Introduction to AI")
    sub_section = st.text_input("Section", placeholder = "eg. A")

    if st.button("Create Subject Now" , type = "primary",width = "stretch" ):
        if sub_id and  sub_name and sub_section :
            try :
                create_subject(sub_id, sub_name , sub_section, teacher_id)
                st.toast("Subject Created Successfully")
                st.rerun()
            except Exception as e :
                st.error(f"Error : {str(e)}")

        else :
            st.warning("Please fill all the fields")




