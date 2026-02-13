import streamlit as st
import pickle
import numpy as np
model = pickle.load(open ('iris_dataset.pkl','rb'))


st.title("Iris Flower Prediction UI")

sepal_length = st.slider("Sepal Length(cm)",1.0,8.0)
sepal_width = st.slider("Sepal Width",1.0,8.0)
petal_length = st.slider("Petal Length",1.0,8.0)
petal_width = st.slider("Petal Width",1.0,8.0)

if st.button("Predict"):
    input_data = np.array([[sepal_length,sepal_width,petal_length,petal_width]])
    prediction = model.predict(input_data)
    species = ['Setosa','versicolor','virginica']
    st.success(f"Prediction Iris Species : {species[prediction[0]]}")
