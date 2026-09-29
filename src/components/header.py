import streamlit as st


def home_header():

    col1, col2, col3 = st.columns([1.4, 2, 0.6]) # cols widths 

    with col2:
        st.image("assets/home_logo.png", width=200)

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