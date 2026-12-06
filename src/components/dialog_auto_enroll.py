import streamlit as st 
from src.database.db import enroll_student_to_subject
from src.database.config import supabase 

import time 

# @st.dialog("Quick Enrollment")
# def auto_enroll_dialog(subject_code):

#     st.markdown("""
#         <style>
#         div[data-testid="stDialog"] button[aria-label="Close"] {
#             color: #000000 !important;
#             background-color: transparent !important;
#             opacity: 1 !important;
#         }

#         div[data-testid="stDialog"] button[aria-label="Close"] svg {
#             color: #000000 !important;
#             stroke: #000000 !important;
#             fill: #000000 !important;
#         }
#         </style>
#         """, unsafe_allow_html=True)

#     st.markdown("""
#         <style>
#         div[data-testid="stDialog"] > div {
#             background-color: #FFFFFF !important;
#         }
#         </style>
#     """, unsafe_allow_html=True)


#     st.markdown(
#     """
#     <p style="
#         font-family: 'Bungee', sans-serif;
#         font-size: 30px;
#         color: #3A3A3A;
#         font-weight: 500;
#         margin-bottom : 10px;
#     ">
#         Quick Enrollment 
#     </p>
#     """,
#     unsafe_allow_html=True
#     )

@st.dialog("Quick Enrollment")
def auto_enroll_dialog(subject_code):

    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bungee&family=Poppins:wght@400;500;600;700&display=swap');

    /* Dialog background */
    div[data-testid="stDialog"] > div {
        background-color: #FFFFFF !important;
    }

    /* Actual Streamlit dialog title */
    div[data-testid="stDialog"] h2 {
        font-family: 'Bungee', sans-serif !important;
        color: #3A3A3A !important;
        font-size: 30px !important;
        font-weight: 500 !important;
    }

    /* Dialog content */
    div[data-testid="stDialog"] p {
        font-family: 'Poppins', sans-serif !important;
    }

    /* Close icon */
    div[data-testid="stDialog"] button[aria-label="Close"] {
        color: #000000 !important;
        background-color: transparent !important;
        opacity: 1 !important;
    }

    div[data-testid="stDialog"] button[aria-label="Close"] svg {
        stroke: #000000 !important;
    }

    </style>
    """, unsafe_allow_html=True)




    student_id = st.session_state.student_data["student_id"]

    res = supabase.table("subjects").select("subject_id , name").eq("subject_code", subject_code).execute()

    if not res.data :
        st.error("Subject Code not found!")
        if st.button("Close") :
            st.query_params.clear()
            st.rerun() 
        return 

    subject = res.data[0]
    check = supabase.table("subject_students").select("*").eq("subject_id", subject["subject_id"]).eq('student_id',student_id).execute()
    if check.data:
        st.info("You are already enrolled!") 
        if st.button("Got it!"):
            st.query_params.clear()
            st.rerun()
        return 

   
    st.markdown(
    f'<p style="color: #5865F2;">Would you like to enroll in <strong>{subject["name"]}</strong>?</p>',
    unsafe_allow_html=True
)

    col1 , col2 = st.columns(2)

    with col1:
        if st.button("No thanks"):
            st.query_params.clear()
            st.rerun()
        
    
    with col2 :
        if st.button("Yes enroll now!", type = "primary", width = "stretch"):
            enroll_student_to_subject(student_id , subject["subject_id"])
            st.success("Joined successfully!")
            st.query_params.clear()
            time.sleep(1) 
            st.rerun() 


