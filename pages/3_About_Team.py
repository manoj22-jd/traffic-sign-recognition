import streamlit as st

import ui

st.set_page_config(page_title="About Team", page_icon="👥", layout="wide")

ui.style()
ui.banner("About the Team", "VTU 5th Semester CSE Mini Project")
st.write("VTU 5th Semester CSE Mini Project — Traffic Sign Recognition System Using Deep Learning")

st.divider()

st.subheader("Project members")

members = [
    ("Hari Krishna", "3LA24CS039"),
    ("Deepak", "3LA24CS033"),
    ("Harshvardhan", "3LA24CS040"),
    ("Manoj", "3LA24CS053"),
]
for name, usn in members:
    st.markdown(f"**{name}** — {usn}")

st.divider()

st.subheader("Project details")
st.markdown("**Guide:** Prof. Saba Ayaan, Assistant Professor, CSE")
st.markdown("**Department:** Computer Science and Engineering")
st.markdown("**College:** Lingaraj Appa Engineering College, Bidar")

st.divider()

st.subheader("Tech stack")
st.markdown(
    "- **Python 3.11**\n"
    "- **TensorFlow / Keras** — CNN model training and inference\n"
    "- **OpenCV** — image reading and resizing\n"
    "- **Streamlit** — web interface\n"
    "- **Dataset:** GTSRB (German Traffic Sign Recognition Benchmark)"
)
