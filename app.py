import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI_Interview_Assist")

st.title("AI Interview Assistant")

st.caption("Created by Dharshiny G")

with st.sidebar.expander("Your Profile"):
  name=st.text_input("Name")
  year=st.text_input("Year")
  college=st.text_input("College")
  intro=st.text_area("Self Introduction")

with st.sidebar.expander("Project Explanation"):
  project=st.text_area("Project Description")

role=st.selectbox("Job role",["Python developer","Java Developer","Data Analyst","Full Stack developer"])
difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])
model=st.radio("Select AI Model",["GPT-oss20b","GPT-oss120b","Qwen"])
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt = f"Generate 5 {difficulty} level interview questions for the {role}"
if st.button("Generate response"):
  with st.spinner("Generating response..."):
    response=client.chat.completions.create(
      model="openai/gpt-oss-safeguard-20b","openai/gpt-oss-120b","qwen/qwen3.8-27b",
      messages=[{"role":"system","content":"You are a 10 years experienced technical interviewer"},
                {"role":"user","content":prompt}],
      temperature=0.7)
    output=response.choices[0].message.content
    st.write(output)
