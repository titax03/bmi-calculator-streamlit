import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

# ------------------ UI ------------------
st.title("Health BMI Calculator")
st.write("Calculate your Body Mass Index (BMI) to assess your health status.")

weight = st.number_input(
    "Enter your weight in kilograms (kg):",
    min_value=0.0,
    max_value=500.0,
    format="%.2f"
)

height_unit = st.radio(
    "Select your height unit:",
    ["Centimeters (cm)", "Meters (m)", "Inches (in)"]
)

height = st.number_input(
    "Enter your height:",
    min_value=0.0,
    format="%.2f"
)

# ------------------ DATA SETUP ------------------
DATA_FILE = "bmi_history.csv"

if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(
        columns=["Date", "Weight", "Height_m", "BMI", "Category"]
    )

# ------------------ BMI CALCULATION ------------------
if st.button("Calculate BMI"):

    if weight <= 0:
        st.error("Weight must be greater than zero.")
    elif height <= 0:
        st.error("Height must be greater than zero.")
    else:
        # Convert height to meters
        if height_unit == "Centimeters (cm)":
            height_m = height / 100
        elif height_unit == "Meters (m)":
            height_m = height
        else:
            height_m = height * 0.0254

        bmi = weight / (height_m ** 2)
        st.write(f"Your BMI is: **{bmi:.2f}**")

        # BMI category
        if bmi < 18.5:
            category = "Underweight"
            st.warning("You are underweight.")
        elif bmi < 24.9:
            category = "Normal"
            st.success("You have a normal weight.")
        elif bmi < 29.9:
            category = "Overweight"
            st.info("You are overweight.")
        else:
            category = "Obese"
            st.error("You are obese.")

        # Save record
        new_row = {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Weight": round(weight, 2),
            "Height_m": round(height_m, 2),
            "BMI": round(bmi, 2),
            "Category": category
        }

        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)

# ------------------ HISTORY ------------------
st.subheader("📋 BMI History")

if not df.empty:
    st.dataframe(df.tail(10))
else:
    st.info("No BMI records yet.")

# ------------------ MATPLOTLIB VISUALIZATION ------------------
st.subheader("📈 BMI Trend Over Time")

if len(df) >= 2:
    fig, ax = plt.subplots()
    ax.plot(df.index, df["BMI"])
    ax.set_xlabel("Entry Number")
    ax.set_ylabel("BMI")
    ax.set_title("BMI Progression")
    st.pyplot(fig)
else:
    st.info("Add at least 2 BMI records to view the trend.")
