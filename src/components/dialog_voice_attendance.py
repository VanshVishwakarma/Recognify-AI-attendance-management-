import streamlit as st 

from src.pipelines.voice_pipeline import process_bulk_audio 
from src.database.config import supabase
from datetime import datetime
import pandas as pd 
from src.components.dialog_attendance_results import show_attendance_results


@st.dialog(" ") 


def voice_attendance_dialog(selected_subject_id):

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
            Voice Attendance
        </p>
        """,
        unsafe_allow_html=True
        )

    st.markdown(
    "<p style='color: #555555;'>Record audio of student saying I am present. Then AI will recognise the student</p>",
    unsafe_allow_html=True
    )

   

    audio_data = None 

    audio_data = st.audio_input("Record classroom audio")

    if st.button("Analyze Audio", width = "stretch", type = "primary"):

        if audio_data is None:
            st.markdown("""
                <div style="
                    background-color: #2B2D31;
                    color: #EB459E;
                    padding: 12px 16px;
                    border-radius: 8px;
                    border-left: 4px solid #EB459E;
                    font-weight: 500;
                ">
                    Please record classroom audio first!
                </div>
            """, unsafe_allow_html=True)

            return
        with st.spinner("Processing Audio data"):
            enrolled_res = supabase.table("subject_students").select("*,students(*)").eq("subject_id", selected_subject_id).execute()
            enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning("No students enrolled in this course!")
                return 

            candidates_dict = {
                s["students"]["student_id"] : s["students"]["voice_embedding"]
                for s in enrolled_students if s["students"].get("voice_embedding")

            }
            if not candidates_dict :
                st.error("No enrolled students have voice profiles registered!")
                return 

            audio_bytes = audio_data.getvalue()

            detected_scores = process_bulk_audio(audio_bytes, candidates_dict) 

            results , attendance_to_log = [], [] 

            current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

            for node in enrolled_students:
                student = node["students"]
                score = detected_scores.get(student["student_id"], 0.0)
                is_present = bool(score>0)

                results.append({
                    "Name": student["name"], 
                    "ID" : student["student_id"], 
                    "Score" : score if is_present else "-" ,
                    "Status" : "✅ Present" if is_present else "❌ Absent"
                })

            attendance_to_log.append({
                "student_id" : student["student_id"], 
                "subject_id" : selected_subject_id, 
                "timestamp": current_timestamp, 
                "is_present" : bool(is_present)
            })

        st.session_state.voice_attendance_results = (pd.DataFrame(results),attendance_to_log )

    if st.session_state.get("voice_attendance_results"): 
        st.divider() 
        df_results, logs = st.session_state.voice_attendance_results
        show_attendance_results(df_results , logs)
