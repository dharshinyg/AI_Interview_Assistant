import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI_Interview_Assist")

st.title("AI Interview Assistant")

st.caption("Created by Dharshiny G")

role=st.selectbox("Job role",["Python developer","Java Developer","Data Analyst","Full Stack developer"])
key=st.secrets("GROQ_API_KEY")
client=Groq(api_key=key)
prompt = "Generate 5 interview questions on"+role
if st.button("Generate response"):
  response=client.chat.completions.create(
    model="openai-gpt-oss-120b",
    messages=[{"role":"system","content":"You are a 10 years experienced technical interviewer"},
              {"role":"user","content":prompt}],
    temperature=0.7)
  output=response.choices[0].message.content
  st.write(output)
