import streamlit as st
import pandas as pd
import maincode as mc
# import sqlcon 


st.title("Disease Prediction App") 
st.subheader("Enter your symptoms to predict the disease")
df=pd.read_csv('improved_disease_dataset.csv')
columnsList=df.columns.tolist()
selected_symptoms = st.multiselect("Enter your symptoms :",columnsList)
symptoms_str=",".join(selected_symptoms)
if st.button("click me"):
    st.write(mc. predict_disease(symptoms_str))
    
    

