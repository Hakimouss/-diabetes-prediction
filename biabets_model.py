import numpy as np
import pickle
import streamlit as st
loaded_model = pickle.load(open('C:/Users/CODE212 Student/Documents/Diabetes_Prediction/trained_model.sav', 'rb'))
#asking the user to enter the data separately in one line (optional)
# def convert_num(num):
#    try:
#        return int(num)
#   except ValueError:
#        return float(num)
#input_data = list(map(convert_num, input("enter the data separately: ").split(',')))
def diabatic_prediction(input_data):
    #asking the user to enter the data
    # changing the input_data to numpy array
    input_data_as_numpy_array = np.asarray(input_data)
    # reshape the array as we are predicting for one instance
    input_data_reshaped = input_data_as_numpy_array.reshape(1,-1) #transposing the data
    prediction = loaded_model.predict(input_data_reshaped)
    print(prediction)
    if (prediction[0] == 0):
      return 'The person is not diabetic'
    else:
      return 'The person is diabetic'
def main():
    st.title('Diabateic_prediction_web_app')
    #asking the user to enter the data
    
    Pregnancies = st.text_input('enter Number of Pregnancies')
    Glucose = st.text_input('enter the Glucos:')
    BloodPressure = st.text_input('enter the BloodPressure')
    SkinThickness = st.text_input('enter the SkinThickness')
    Insulin = st.text_input('enter Insulin lelvel')
    BMI =st.text_input('enter BMI')
    DiabetesPedigreeFunction = st.text_input('enter DiabetesPedigreeFunction:')
    Age = st.text_input('enter your age:')
    #predicting
    dignosis = ''
    if st.button('see results'):
        dignosis = diabatic_prediction([Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age])
    st.success(dignosis)
if __name__ == '__main__':
    main()
        
    
      
    
    