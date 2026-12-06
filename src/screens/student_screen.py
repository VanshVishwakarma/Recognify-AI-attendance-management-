import streamlit as st 
import streamlit as st 
from src.ui.base_layout import other_page_background, basic_style
from src.components.header import common_header, student_dashboard_header
from src.components.footer import footer_dashboard
import numpy as np 
from PIL import Image
from src.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier 
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import get_all_students, create_student ,get_student_subjects, get_student_attendance, unenroll_student_to_subject
import time 

from src.components.dialog_enroll import enroll_dialog
from src.components.dialog_auto_enroll import auto_enroll_dialog
from src.components.subject_card import subject_card



def student_dashboard() :
    
    other_page_background() 
    basic_style()
    student_dashboard_header()
    student_data = st.session_state.student_data
    student_id = student_data["student_id"]
    subject_code = st.query_params.get("join-code")

    if subject_code:
        auto_enroll_dialog(subject_code)
        return


    st.markdown(
        f"""
        <p style="
            font-size: 40px;
            font-weight: 600;
            color: #3A3A3A;
            text-align: center;
        ">
            Welcome, {student_data["name"]}!
        </p>
        """,
        unsafe_allow_html=True
    )
    
    st.space()

    c1, c2 = st.columns(2) 
    with c1 :
        st.markdown(
            f"""
            <p style="
                font-family:'Bungee', sans-serif  ;
                font-size: 35px;
                font-weight: 600;
                color: #3A3A3A;
            ">
                Your enrolled subjects
            </p>
            """,
            unsafe_allow_html=True
        )

    with c2 :
        if st.button("Enroll in Subject", type = "primary" , width = "stretch"):
            enroll_dialog()

    st.divider()

    with st.spinner("Loading your enrolled subjects..."):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {} 

    for log in logs :
        print("LOG VALUE:", repr(log))
        print("LOG TYPE:", log.__class__)

        sid = log["subject_id"]

        if sid not in stats_map:
            stats_map[sid] = {"total": 0 , "attended" : 0 }

        stats_map[sid]["total"] +=1 

        if log.get("is_present"):
            stats_map[sid]["attended"] += 1


    cols = st.columns(2)
    for i , sub_node in enumerate(subjects) :
        sub = sub_node["subjects"]
        sid = sub["subject_id"]

        stats = stats_map.get(sid,{"total": 0 , "attended" : 0 })

        def unenroll_button():
            if st.button("Unenroll from this course" , type = "tertiary", width = "stretch", icon = ":material/delete_forever:",key=f"unenroll_{sub['subject_id']}"):
                unenroll_student_to_subject(student_id, sid)
                st.toast(f"Unenrolled from {sub["name"]} successfully!")
                st.rerun()
        with cols[i%2]:
            subject_card(
                name = sub["name"], 
                code = sub["subject_code"], 
                section =sub["section"], 
                stats = [
                    ('🗓️' , "Total", stats["total"]),
                    ('✅' , "Attended", stats["attended"])
                ],
                footer_callback= unenroll_button
            )



    footer_dashboard()
    
 
    
    

def student_screen():
    other_page_background() 
    basic_style() 

    if "student_data" in st.session_state:
        student_dashboard() 
        return
    common_header()

    st.divider()

    st.markdown(
        """
        <p style="
            font-size: 48px;
            font-weight: 600;
            margin-top: -10px;
            text-align: center;
            color : #3A3A3A ;
        ">
            Login using FaceID
        </p>
        """,
        unsafe_allow_html=True
    )

   

    st.markdown("""
    <style>
        div[data-testid="stCameraInput"] label p {
            color: black !important;
        }

    </style>
    """, unsafe_allow_html=True)

    show_registration = False 
    photo_source = st.camera_input("Position your face in the center")

    if photo_source:
        img = np.array(Image.open(photo_source))

        with st.spinner("AI is scanning..."):
            detected , all_ids , num_faces = predict_attendance(img)

            if num_faces == 0 :
                st.warning("Face not found!")

            elif num_faces > 1 :
                st.warning("Multiple faces found!")

            else :
                if detected :
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students() 
                    student = next((s for s in all_students if s["student_id"]== student_id ), None)

                    if student :
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = "student"
                        st.session_state.student_data = student
                        st.toast(f"Welcome Back {student["name"]}")
                        time.sleep(1) 
                        st.rerun()



                else :
                    st.info("Face not recognized! You might be a new student! ")
                    show_registration = True

    st.markdown("""
        <style>
        div[data-testid="stVerticalBlock"].st-key-registration_container {
            outline: 2px solid #808080 !important;
            outline-offset: 0px;
            border-radius: 12px !important;
        }
        </style>
        """, unsafe_allow_html=True)
    if show_registration :
        with st.container(border=True, key="registration_container"):
            st.markdown(
                """
                <p style="
                    font-size: 48px;
                    font-weight: 600;
                    margin-top: -10px;
                    text-align: center;
                    color: #3A3A3A;
                ">
                    Register new Profile
                </p>
                """,
                unsafe_allow_html=True
            )
                    
            new_name = st.text_input("Enter your name", placeholder= "E.g. Vansh")

            st.space()
            st.markdown(
                """
                <p style="
                    font-size: 28px;
                    font-weight: 600;
                    margin-top: -10px;
                    color: #3A3A3A;
                ">
                    Optionally , Record your voice 
                </p>
                """,
                unsafe_allow_html=True
            )
            st.info("Enroll for voice only attendance")

            audio_data = None 

            try :
                st.markdown("""
                    <style>
                    div[data-testid="stAudioInput"] label p {
                        color: #3A3A3A !important;
                        font-size: 16px !important;
                        font-weight: 500 !important;
                    }
                    </style>
                    """, unsafe_allow_html=True)
                audio_data = st.audio_input("Record a short phrase like I am present, My name is Vansh.")

            except Exception:
                st.error("Audio Data failed!")

            if st.button("Create Account", type = "primary"):
                if new_name :
                    with st.spinner("Creating profile..."):
                        img = np.array(Image.open(photo_source))
                        encodings = get_face_embeddings(img)
                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None 
                            if audio_data :
                                voice_emb = get_voice_embedding(audio_data.read())


                            response_data= create_student(new_name ,face_embedding = face_emb, voice_embedding= voice_emb) 

                            if response_data :
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = "student"
                                st.session_state.student_data = response_data[0] 
                                st.toast(f"Profile Created! Hi {new_name}!")
                                time.sleep(1) 
                                st.rerun()

                        else :
                            st.error("Couldn't capture your facial features for registration")


                else :
                    st.warning("Please enter your name")


    footer_dashboard()
