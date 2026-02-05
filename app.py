import streamlit as st
import os
st.title("Data Science AI Assistant")
query = st.text_area("Enter your doubts")
btn_click = st.button("Anwer Query")

import google.generativeai as ai
ai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
system_prompt = """ You are a helpful AI assistant which answers user's query.
                   Note that you only answer data science related queries from user.
                   In case user asks a query outside data science scope, polietly tell the user to ask the queries only from data science domain. """
model = ai.GenerativeModel(model_name="models/gemini-2.5-flash", 
                           system_instruction=system_prompt)

if btn_click == True:
    response = model.generate_content(query)
    st.write(response.text)


