import streamlit as st
import matplotlib.pyplot as plt
from scheduler import generate_timetable
from pdf_generator import create_pdf

st.set_page_config(
    page_title="AI Study Planner",
    page_icon="📚",
    layout="wide"
)

st.title("🤖 Smart AI Study Planner")

st.write(
    "Generate a personalized study timetable based on subject difficulty and exam dates."
)

subjects_text = st.text_area(
    "Enter Subjects (comma separated)",
    "Python, AI, Cyber Security"
)

subjects = [
    s.strip()
    for s in subjects_text.split(",")
    if s.strip()
]

difficulties = []
exam_dates = []

st.subheader("📖 Subject Details")
for i, subject in enumerate(subjects):

    col1, col2 = st.columns(2)

    with col1:
        diff = st.selectbox(
            f"{subject} Difficulty",
            ["Easy", "Medium", "Hard"],
            key=f"diff_{i}"
        )

    with col2:
        exam = st.date_input(
            f"{subject} Exam Date",
            key=f"exam_{i}"
        )

    difficulties.append(diff)
    exam_dates.append(str(exam))

hours = st.slider(
    "Study Hours Per Day",
    min_value=1,
    max_value=10,
    value=4
)

days = st.slider(
    "Days Per Week",
    min_value=1,
    max_value=7,
    value=5
)

# Initialize session state for dataframe
if "df" not in st.session_state:
    st.session_state.df = None

if st.button("🚀 Generate Smart Timetable"):
    st.session_state.df = generate_timetable(
        subjects,
        difficulties,
        exam_dates,
        hours,
        days
    )
    st.success("Timetable Generated Successfully!")

# Display timetable only if it exists
if st.session_state.df is not None:
    st.subheader("📅 Weekly Timetable")
    st.dataframe(st.session_state.df, use_container_width=True)

    st.subheader("📊 Study Distribution")

    subject_count = st.session_state.df["Subject"].value_counts()

    fig, ax = plt.subplots(figsize=(6, 6))

    ax.pie(
        subject_count,
        labels=subject_count.index,
        autopct="%1.1f%%"
    )

    ax.set_title("Study Time Distribution")

    st.pyplot(fig)

    pdf_file = create_pdf(st.session_state.df)

    with open(pdf_file, "rb") as file:
        st.download_button(
            label="📥 Download Timetable PDF",
            data=file,
            file_name="Study_Timetable.pdf",
            mime="application/pdf"
        )
