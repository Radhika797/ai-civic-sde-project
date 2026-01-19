# frontend/app.py

import streamlit as st
import requests

st.set_page_config(page_title="AI Civic Issue Assistant", layout="centered")

st.title("🏙️ AI Civic Issue Assistant")
st.subheader("SDG-11: Sustainable Cities & Communities")

st.write("Enter your civic issue below (water, sanitation, electricity, roads, etc.)")

# Input box
issue_text = st.text_area("Describe your issue", height=120)

# Backend API URL
BACKEND_URL = "http://127.0.0.1:8000/analyze"

if st.button("Submit Issue"):
    if issue_text.strip() == "":
        st.warning("⚠️ Please enter an issue description.")
    else:
        payload = {
            "issue_text": issue_text
        }

        try:
            response = requests.post(BACKEND_URL, json=payload)
            data = response.json()

            st.success("✅ Issue analyzed successfully")

            st.markdown("### 🏢 Department")
            st.write(data["department"])

            st.markdown("### 💬 Message")
            st.write(data["message"])

            st.markdown("### ❓ Next Question")
            st.write(data["next_question"])

        except Exception as e:
            st.error("❌ Backend not reachable. Please start backend first.")
