

import streamlit as st
from pdf_service import save_pdf_file
from fastapi import UploadFile
import io
import uuid

from gene_context_service import store_gene_context
from user_info_service import get_user_info, save_user_info
from medication_service import get_user_medications, save_user_medications



# Generate and persist user_id
if "user_id" not in st.session_state:
    st.session_state["user_id"] = str(uuid.uuid4())
user_id = st.session_state["user_id"]


st.sidebar.title("User Information")
# User info form in sidebar
with st.sidebar.expander("Edit User Info", expanded=True):
    user_info = get_user_info(user_id)
    age = st.number_input("Age", min_value=0, max_value=120, value=user_info.get("age", 30))
    gender = st.selectbox("Gender", ["Male", "Female", "Other"], index=["Male", "Female", "Other"].index(user_info.get("gender", "Male")))
    smoking = st.selectbox("Smoking Frequency", ["Never", "Occasionally", "Regularly"], index=["Never", "Occasionally", "Regularly"].index(user_info.get("smoking", "Never")))
    alcohol = st.selectbox("Alcohol Consumption", ["Never", "Occasionally", "Regularly"], index=["Never", "Occasionally", "Regularly"].index(user_info.get("alcohol", "Never")))
    exercise = st.selectbox("Exercise", ["None", "Occasionally", "Regularly"], index=["None", "Occasionally", "Regularly"].index(user_info.get("exercise", "Occasionally")))
    if st.button("Save User Info"):
        info = {
            "age": age,
            "gender": gender,
            "smoking": smoking,
            "alcohol": alcohol,
            "exercise": exercise
        }
        save_user_info(user_id, info)
        st.success("User info saved!")

# Medication entry form in sidebar
st.sidebar.title("Medications / Drugs")
with st.sidebar.expander("Enter Medications", expanded=True):
    medications = get_user_medications(user_id)
    meds_input = st.text_area("List medications (comma separated)", value=", ".join(medications))
    if st.button("Save Medications"):
        meds_list = [m.strip() for m in meds_input.split(",") if m.strip()]
        save_user_medications(user_id, meds_list)
        st.success("Medications saved!")

st.sidebar.title("Upload PDF Report")

# Generate and persist user_id
if "user_id" not in st.session_state:
    st.session_state["user_id"] = str(uuid.uuid4())
user_id = st.session_state["user_id"]
st.sidebar.write(f"Your User ID: {user_id}")

uploaded_file = st.sidebar.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded_file:
    # Wrap the uploaded file in a FastAPI UploadFile-like object
    class StreamlitUploadFile:
        def __init__(self, file, filename):
            self.file = file
            self.filename = filename
            self.content_type = "application/pdf"
    st.success(f"Selected file: {uploaded_file.name}")
    fake_upload = StreamlitUploadFile(io.BytesIO(uploaded_file.read()), uploaded_file.name)
    file_path = save_pdf_file(fake_upload, fake_upload.filename, user_id)
    st.success(f"PDF uploaded and saved to: {file_path}")

    # Extract and store gene context
    context_path = store_gene_context(file_path, user_id)
    st.success(f"Gene context extracted and saved to: {context_path}")
else:
    st.info("Please upload a PDF report using the sidebar.")
