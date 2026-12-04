import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI_Interview_Assist")

st.title("AI Interview Assistant")

st.caption("Created by Dharshiny G")

with st.sidebar.expander("My Profile"):
  st.write("Name : Dharshiny G")
  st.write("Year : 3rd Year")
  st.write("College : SIT")
  st.write("Self Introduction : I am a B.Tech AI&DS student interested in programming.")

with st.sidebar.expander("Project Explanation"):
  st.write("AI based Interview Assistant")
  st.write("Project Description : This application is used to generate interview based question based on the job role and difficulty level from different models .")

role=st.selectbox("Job role",["Python developer","Java Developer","Data Analyst","Full Stack developer"])
difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])
model=st.radio("Select AI Model",["openai/gpt-oss-safeguard-20b","openai/gpt-oss-120b","qwen/qwen3.8-27b"])
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt = f"Generate 5 {difficulty} level interview questions for the {role}"
if st.button("Generate response"):
  with st.spinner("Generating response..."):
    response=client.chat.completions.create(
      model=model,
      messages=[{"role":"system","content":"You are a 10 years experienced technical interviewer"},
                {"role":"user","content":prompt}],
      temperature=0.7)
    output=response.choices[0].message.content
    st.write(output)
