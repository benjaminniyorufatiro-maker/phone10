# -*- coding: utf-8 -*-
"""
Created on Sat Oct  4 11:17:33 2025

@author: Benjamin
"""
import os
import pickle
import streamlit as st

model_file = "phone_sales_data.sav"

if not os.path.exists(model_file):
    st.error(f"❌ Model file '{model_file}' not found. Please upload it to the repo.")
else:
    with open(model_file, "rb") as file:
        loaded_model = pickle.load(file)
        
        
import pickle
import pandas as pd
import numpy as np

# Correct file path and model loading
loaded_model = pickle.load(open('C:/Users/Benjamin/Desktop/Mobile Price Prediction/phone_sales_data.sav', 'rb'))

# Create new phone data (define it BEFORE prediction)
new_phone = pd.DataFrame([{
    'Screen Size (inches)': 6.2,
    'RAM (GB)': 4,
    'Storage (GB)': 64,
    'Battery Capacity (mAh)': 4000,
    'Camera Quality (MP)': 48, 
}])

# Make prediction
predicted_price = loaded_model.predict(new_phone)

# Print predicted price
print('Predicted price for new phone:', predicted_price[0])

