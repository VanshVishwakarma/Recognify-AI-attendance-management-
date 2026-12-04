import streamlit as st 
from src.components.header import home_header
from src.ui.base_layout import home_page_background, basic_style
from src.components.footer import footer
def home_screen():
    basic_style()

    home_page_background()

    home_header() 

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        with st.container(border=True, key="student_card"):
            st.markdown(
                "<h2 class='portal-title'>I AM<br>STUDENT</h2>",
                unsafe_allow_html=True
            )
            

            a, b, c = st.columns([1, 2, 1])

            with b:
                st.image(
                    "assets/student.png",
                    use_container_width=True
                )

            if st.button(
                "Student Portal →",
                key="student_btn",
                use_container_width=True
            ):
                st.session_state["login_type"] = "student"
                st.rerun()


    with col2:
        with st.container(border=True, key="teacher_card"):

            st.markdown(
                "<h2 class='portal-title'>I AM<br>TEACHER</h2>",
                unsafe_allow_html=True
            )

            a, b, c = st.columns([1, 2, 1])

            with b:
                st.image(
                    "assets/teacher.png",
                    use_container_width=True
                )

            if st.button(
                "Teacher Portal →",
                key="teacher_btn",
                use_container_width=True
            ):
                st.session_state["login_type"] = "teacher"
                st.rerun()

    footer() 