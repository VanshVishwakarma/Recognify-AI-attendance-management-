<div align="center">

<img src="assets/main_logo.png" alt="Recognify logo" width="150" />

# Recognify
### AI-Powered Attendance Management System

**Smarter classroom attendance through face and voice recognition.**

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python"></a>
  <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit"></a>
  <a href="https://supabase.com/"><img src="https://img.shields.io/badge/Database-Supabase-3ECF8E?logo=supabase&logoColor=white" alt="Supabase"></a>
  <a href="https://scikit-learn.org/"><img src="https://img.shields.io/badge/ML-scikit--learn-F7931E?logo=scikitlearn&logoColor=white" alt="scikit-learn"></a>
  <img src="https://img.shields.io/badge/Recognition-Face%20%26%20Voice-5865F2" alt="Face and voice recognition">
</p>

</div>

---

## 📌 Overview

Recognify is an AI-powered attendance management application built with **Streamlit**. It provides dedicated portals for teachers and students and supports two ways of identifying students during attendance:

- **Face recognition** using Dlib facial embeddings and a Linear Support Vector Classifier (SVC).
- **Voice recognition** using voice embeddings generated with Resemblyzer.

Teachers can create subjects, enroll students through subject codes or shared links, process classroom photos or audio, review the recognition results, and save attendance records. Students can register, join subjects, and view their attendance information.

## ✨ Features

### 👨‍🏫 Teacher Portal

- Teacher registration and login.
- Create and manage subjects.
- View subject information and enrolled-student counts.
- Share subject enrollment through a code, link, or QR code.
- Capture classroom photos or upload image files.
- Run face-based attendance recognition.
- Record classroom audio for voice-based attendance.
- Review attendance results before saving them.
- View attendance records associated with the teacher's subjects.

### 🎓 Student Portal

- Register a student profile using a camera-captured face.
- Log in through face recognition.
- Optionally record a voice profile for voice-based attendance.
- Enroll in subjects using a subject code or shared enrollment link.
- View enrolled subjects.
- View personal attendance records.
- Unenroll from a subject.

## 🧠 Recognition Pipelines

### 1. Face Recognition

The face pipeline uses Dlib and scikit-learn:

1. Detect faces in the supplied image using Dlib's frontal-face detector.
2. Locate facial landmarks using Dlib's shape predictor.
3. Generate a **128-dimensional face embedding** for each detected face.
4. Train a linear SVC using the registered student face embeddings retrieved from Supabase.
5. Predict the student identity and apply an embedding-distance threshold before accepting a match.

**Implementation details**
- Face detection and embeddings: `dlib`
- Face-recognition model files: `face_recognition_models`
- Classifier: `sklearn.svm.SVC(kernel="linear")`
- Current embedding-distance threshold in the pipeline: `0.6`

### 2. Voice Recognition

The voice pipeline uses Resemblyzer and Librosa:

1. Load recorded audio and resample it to **16 kHz**.
2. Split the audio into speech segments using Librosa.
3. Skip segments shorter than **0.5 seconds**.
4. Generate a voice embedding for each usable segment with Resemblyzer.
5. Compare the new embedding with registered student voice embeddings using similarity scoring.
6. Accept a speaker match when the score reaches the configured threshold.

**Implementation details**
- Voice embeddings: `Resemblyzer`
- Audio processing and segmentation: `Librosa`
- Current speaker similarity threshold: `0.65`

> Recognition thresholds are implementation settings, not a guarantee of perfect identification. Results can vary with image quality, lighting, background noise, recording quality, and the registered samples.

## 🖼️ Portal Illustrations

<div align="center">
  <img src="assets/teacher.png" alt="Teacher portal illustration" width="42%">
  &nbsp;&nbsp;&nbsp;
  <img src="assets/student.png" alt="Student portal illustration" width="42%">
</div>

<p align="center">
  <sub>Teacher and student illustrations used in the application interface. These are illustrations, not application screenshots.</sub>
</p>

## 🛠️ Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| User interface | Streamlit |
| Database and backend services | Supabase |
| Face detection and embeddings | Dlib, face_recognition_models |
| Face classification | scikit-learn (Linear SVC) |
| Voice embeddings | Resemblyzer |
| Audio processing | Librosa |
| Data handling | NumPy, Pandas |
| Image handling | Pillow |
| Password hashing | bcrypt |
| QR code generation | Segno |

## 🗂️ Project Structure

```text
Recognify/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── assets/
│   ├── main_logo.png
│   ├── teacher.png
│   └── student.png
│
└── src/
    ├── components/
    │   ├── dialog_add_photo.py
    │   ├── dialog_attendance_results.py
    │   ├── dialog_auto_enroll.py
    │   ├── dialog_create_subject.py
    │   ├── dialog_enroll.py
    │   ├── dialog_share_subject.py
    │   ├── dialog_voice_attendance.py
    │   ├── footer.py
    │   ├── header.py
    │   └── subject_card.py
    │
    ├── database/
    │   ├── config.py
    │   └── db.py
    │
    ├── pipelines/
    │   ├── face_pipeline.py
    │   └── voice_pipeline.py
    │
    ├── screens/
    │   ├── home_screen.py
    │   ├── student_screen.py
    │   └── teacher_screen.py
    │
    └── ui/
        └── base_layout.py
```

## ⚙️ Getting Started

### Prerequisites

- Python installed on your system.
- A Supabase project.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/VanshVishwakarma/Recognify-AI-attendance-management-.git
cd Recognify-AI-attendance-management-
```

### 2. Create and activate a virtual environment

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** Dlib and its model dependencies may require additional system-level setup depending on your operating system and Python environment.

### 4. Configure Supabase credentials

Create a Supabase project, then create this file in the project root:

```text
.streamlit/secrets.toml
```

Add your own Supabase project credentials:

```toml
SUPABASE_URL = "your_supabase_project_url"
SUPABASE_KEY = "your_supabase_api_key"
```

The application reads these values through `st.secrets` in `src/database/config.py`.

**Security:** Never commit `.streamlit/secrets.toml`, service-role keys, passwords, or other credentials to GitHub. Keep your real secrets local or configure them securely in your deployment environment.

### 5. Set up the database

Recognify uses Supabase tables referenced by the application, including:

- `teachers`
- `students`
- `subjects`
- `subject_students`
- `attendance_logs`

The application expects the relevant columns and relationships used by the database operations in `src/database/db.py` and the recognition workflows. Configure your Supabase schema to match those operations before running the app.

### 6. Run Recognify

```bash
streamlit run app.py
```

Streamlit will start the application and provide a local URL in the terminal.

## 🔄 How It Works

```text
Teacher creates a subject
          │
          ▼
Shares subject code / link / QR
          │
          ▼
Student registers and joins the subject
          │
          ▼
Teacher captures photos or classroom audio
          │
          ▼
Face pipeline          Voice pipeline
(Dlib + Linear SVC)    (Librosa + Resemblyzer)
          │                    │
          └──────────┬─────────┘
                     ▼
             Review attendance
                     │
                     ▼
           Save records to Supabase
                     │
                     ▼
          Student views attendance
```

## 🔐 Data and Authentication

- Supabase is used to store teacher profiles, student profiles, subjects, enrollments, and attendance logs.
- Teacher passwords are hashed with `bcrypt` before being stored.
- Student face and voice embeddings are stored in the student records and used by the recognition pipelines.
- Keep database credentials private and apply appropriate access policies to your Supabase project.

## 🚧 Possible Future Enhancements

- Add more robust recognition checks for varied classroom conditions.
- Improve voice identification in noisy environments and overlapping speech.
- Add downloadable attendance reports and richer analytics.
- Add automated tests for database operations and recognition workflows.
- Improve deployment configuration and operational monitoring.

## 👨‍💻 Author

**Vansh Vishwakarma**

- GitHub: [@VanshVishwakarma](https://github.com/VanshVishwakarma)

---

<div align="center">

**Recognify — Making classroom attendance smarter with AI.**

</div>
