import streamlit as st 

def footer():
    st.markdown(
        """
        <div style="
            display:flex;
            justify-content:center;
            align-items:center;
            width:100%;
            margin-top:40px;
            margin-left : -5px;
            padding:10px 0;
            font-size:14px;
            color:rgba(255,255,255,0.8);
        ">
            Made by Vansh ❤️ for smarter classrooms.
        </div>
        """,
        unsafe_allow_html=True
    )

def footer_dashboard():
    st.markdown(
        """
        <div style="
            display:flex;
            justify-content:center;
            align-items:center;
            width:100%;
            margin-top:40px;
            margin-left : -5px;
            padding:10px 0;
            font-size:14px;
            color: #3A3A3A;
        ">
            Made by Vansh ❤️ for smarter classrooms.
        </div>
        """,
        unsafe_allow_html=True
    )