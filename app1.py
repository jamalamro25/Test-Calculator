import streamlit as st
from multiapp import MultiApp

#from app import calculator,bmi
import calculator
import bmi
import area

app = MultiApp()

# Add all your application here
#app.add_app("Data page for demo", data.app)
app.add_app("Calculator", calculator.app)
app.add_app("BMI", bmi.app)
app.add_app("Area", area.app)

# The main app
app.run()