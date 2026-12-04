import streamlit as st


def home_header():

    col1, col2, col3 = st.columns([1.4, 2, 0.6]) # cols widths 

    with col2:
        st.image("assets/main_logo.png", width=200)

    st.markdown(
        """
        <h1 style="
            text-align: center;
            margin-top: -40px;
            margin-bottom: 0px;
            margin-left : 40px;
        ">
            Recognify
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="
            text-align: center;
            margin-top: -10px;
            margin-left: -2px;
        ">
            Smart Attendance Using Face Recognition
        </p>
        """,
        unsafe_allow_html=True
    )




import base64


def common_header():

    with open("assets/main_logo.png", "rb") as f:
        logo = base64.b64encode(f.read()).decode()

    st.markdown(
        """
        <div style="margin-top: 40px;"></div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([3, 1], vertical_alignment="center")

    with col1:
        st.markdown(
            f"""<div style="display:flex; align-items:center; gap:15px;">
<img src="data:image/png;base64,{logo}" style="width:150px; height:150px; object-fit:contain;">
<span style="font-size:50px; font-weight:700; margin-left:-20px; color:#5865F2 ">Recognify</span>
</div>""",
            unsafe_allow_html=True
        )

    with col2:
        if st.button(
            "← Go Back to Home",
            type="secondary",
            
            use_container_width=True
        ):
            st.session_state["login_type"] = None
            st.session_state["teacher_login_type"] = "login"
            st.rerun()



def teacher_dashboard_header() :
        with open("assets/main_logo.png", "rb") as f:
            logo = base64.b64encode(f.read()).decode()

            st.markdown(
                """
                <div style="margin-top: 40px;"></div>
                """,
                unsafe_allow_html=True
            )

        col1, col2 = st.columns([3, 1], vertical_alignment="center")

        with col1:
                st.markdown(
                    f"""<div style="display:flex; align-items:center; gap:15px;">
        <img src="data:image/png;base64,{logo}" style="width:150px; height:150px; object-fit:contain;">
        <span style="font-size:50px; font-weight:700; margin-left:-20px; color:#5865F2 ">Recognify</span>
        </div>""",
                    unsafe_allow_html=True
                )

        with col2:
            if st.button(
                "← Logout",
                type="secondary",
                use_container_width=True
            ):
                st.session_state.is_logged_in = False
                st.session_state.user_role = None
                st.session_state.pop("teacher_data", None)
                st.session_state.teacher_login_type = "login"

                st.rerun()


def student_dashboard_header():
        with open("assets/main_logo.png", "rb") as f:
            logo = base64.b64encode(f.read()).decode()

            st.markdown(
                """
                <div style="margin-top: 40px;"></div>
                """,
                unsafe_allow_html=True
            )

        col1, col2 = st.columns([3, 1], vertical_alignment="center")

        with col1:
                st.markdown(
                    f"""<div style="display:flex; align-items:center; gap:15px;">
        <img src="data:image/png;base64,{logo}" style="width:150px; height:150px; object-fit:contain;">
        <span style="font-size:50px; font-weight:700; margin-left:-20px; color:#5865F2 ">Recognify</span>
        </div>""",
                    unsafe_allow_html=True
                )

        with col2:
            if st.button(
                "← Logout",
                type="secondary",
                use_container_width=True
            ):
                st.session_state.is_logged_in = False
                st.session_state.user_role = None
                st.session_state.pop("student_data", None)
                st.session_state.student_login_type = "login"

                st.rerun()
     