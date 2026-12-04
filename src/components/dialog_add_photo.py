import streamlit as st 

from PIL import Image 




@st.dialog(" ")
def add_photos_dialog() :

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
        Capture or upload photos
    </p>
    """,
    unsafe_allow_html=True
    )

    st.markdown(
    "<p style='color: #555555;'>Enter the details of new subject</p>",
    unsafe_allow_html=True
    )

    if "photo_tab" not in st.session_state:
        st.session_state.photo_tab = "camera"

    if "attendace_images" not in st.session_state:
        st.session_state.attendace_images = []

    t1, t2 = st.columns(2)

    with t1 : 
        type_camera = "primary" if st.session_state.photo_tab == "camera" else "tertiary"
        if st.button("Camera", type = type_camera, width= "stretch"):
            st.session_state.photo_tab= "camera"

    with t2: 
        type_upload = "primary" if st.session_state.photo_tab == "upload" else "tertiary"
        if st.button("Upload Photos", type = type_upload, width= "stretch"):
            st.session_state.photo_tab= "upload" 


    if st.session_state.photo_tab == 'camera' :
        cam_photo = st.camera_input("Take Snapshot", key='dialog_cam')
        if cam_photo :
            st.session_state.attendance_images.append(Image.open(cam_photo))
            st.toast("Photo Captured")
            st.rerun()

    if st.session_state.photo_tab == "upload" :
        uploaded_files = st.file_uploader("Choose image files" , type = ["jpg", "png", "jpeg"],accept_multiple_files=True, key = "dialog_upload" )

        if uploaded_files :
            for f in uploaded_files :
                st.session_state.attendance_images.append(Image.open(f))

            st.toast("Photo Uploaded Successfully!")
            st.rerun()

    st.divider() 
    if st.button("Done", type = "primary", width = "stretch"):
        st.rerun()

    