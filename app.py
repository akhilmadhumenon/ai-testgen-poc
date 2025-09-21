import streamlit as st
import json
from ingest import ingest_requirements
from store import init_db, save_testcase

# Import your generator
from generate import generate_testcase  

# Load offline samples
with open("sample_testcases.json") as f:
    offline_samples = {tc["req_id"]: tc for tc in json.load(f)}

st.title("AI-Powered Test Case Generator (Healthcare POC)")

mode = st.radio("Select Mode:", ["Gemini (live)", "Offline Demo"])

uploaded = st.file_uploader("Upload requirements (txt)", type=["txt"])
if uploaded:
    reqs = ingest_requirements(uploaded)
    st.write(f"Found {len(reqs)} requirements.")
    
    conn = init_db()
    for req in reqs[:5]:
        st.subheader(req["req_id"])
        st.write(req["text"])
        
        if st.button(f"Generate Testcase for {req['req_id']}"):
            if mode == "Gemini (live)":
                tc = generate_testcase(req)
            else:
                tc = offline_samples.get(req["req_id"])
            
            if tc:
                st.json(tc)
                save_testcase(conn, tc)
                st.success("Saved to DB")
            else:
                st.error("No testcase available")
