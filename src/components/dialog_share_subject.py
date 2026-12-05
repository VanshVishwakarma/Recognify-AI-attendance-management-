import streamlit as st 

import segno 
import io

@st.dialog(" ")
def share_subject_dialog(subject_name , subject_code):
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
        font-size: 35px;
        color: #3A3A3A;
        font-weight: 600;
        margin-bottom : 10px;
    ">
        Share Subject
    </p>
    """,
    unsafe_allow_html=True
    )
        # Subject information
    st.markdown(
        f"""
        <p style="
            color: #555555;
            font-size: 16px;
            margin-bottom: 20px;
        ">
            Share <strong>{subject_name}</strong> with your students
        </p>
        """,
        unsafe_allow_html=True
    )

    app_domain = "recognify-main.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"


    qr = segno.make(join_url) 

    out = io.BytesIO() 

    qr.save(out, kind = "png" , scale = 10 , border = 1)
    out.seek(0)

    col1, col2 = st.columns(2)

    with col1 :
        st.markdown(
            """
            <p style="
                font-size: 20px;
                font-weight: 600;
                color: #3A3A3A;
                margin-bottom: 10px;
            ">
                Copy link
            </p>
            """,
            unsafe_allow_html=True
        )
        st.code(join_url, language="text")

        st.markdown(
            f"""
            <p style="
                font-size: 14px;
                color: #666666;
                margin-top: 5px;
            ">
                Join Code: <strong>{subject_code}</strong>
            </p>
            """,
            unsafe_allow_html=True
        )
        st.info("Copy this link to share on Whatsapp or Email")

    with col2 :

        st.markdown(
            """
            <p style="
                font-size: 20px;
                font-weight: 600;
                color: #3A3A3A;
                margin-bottom: 10px;
            ">
                Scan to Join
            </p>
            """,
            unsafe_allow_html=True
        )
        st.markdown("""
            <style>
            div[data-testid="stImageCaption"],
            div[data-testid="stImageCaption"] p {
                color: #5865F2 !important;
                font-weight: 600 !important;
            }
            </style>
            """, unsafe_allow_html=True)

        st.image(out.getvalue(), use_container_width=True, caption = "QRCODE for joining")

