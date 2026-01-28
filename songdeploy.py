import streamlit as st
import joblib

st.title("Song Classifier")
model=joblib.load('knn_model.joblib')
Tempo_BPM=st.number_input(label="Tempo_BPM ",min_value=55.0,max_value=180.0)
Danceability=st.number_input(label="Danceability",min_value=0.0,max_value=1.0)
Energy=st.number_input(label="Energy",min_value=0.0,max_value=1.0)
Loudness=st.number_input(label="Loudness",min_value=-25.0,max_value=-3.0)
sample=[[Tempo_BPM,Danceability,Energy,Loudness]]
if st.button("Predict"):
    prediction=model.predict(sample)[0]
    st.success(f"predicted song is {prediction}")