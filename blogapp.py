import streamlit as st
import os
tp=["Linear Regression","Logistic regression","SVC(Support Vector Classifier)","KNN","Decision Tree","Random Forest"]
choice=st.selectbox(label="Topic",options=tp)
import google.generativeai as ai
ai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = ai.GenerativeModel(model_name="models/gemini-1.5-flash")
while (True):
    if choice==True:
        prompt="Assume you are a machine learning professor and Explain the topic "+choice+"in detail along with a python code example in about 750 words"
        response = model.generate_content(prompt)
        st.write(response.text)