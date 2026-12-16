import streamlit as st
import joblib
import pandas as pd
import os

# Load trained model and feature columns
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "best_battery_soh_model.pkl")

model = joblib.load(model_path)
feature_columns = joblib.load('battery_feature_columns.pkl')

# Application title
st.title("EV Battery SOH Prediction")

st.write("Predict the State of Health (SOH) of an EV battery using Machine Learning.")

st.success("Model loaded successfully!")

st.subheader("Enter Battery Details")

cycle_number = st.number_input(
    "Cycle Number",
    min_value=0,
    value=1000
)

internal_resistance = st.number_input(
    "Internal Resistance (mΩ)",
    min_value=0.0,
    value=20.0
)

avg_cell_temp = st.number_input(
    "Average Cell Temperature",
    value=30.0
)

max_cell_temp = st.number_input(
    "Maximum Cell Temperature",
    value=35.0
)

total_throughput = st.number_input(
    "Total Throughput (kWh)",
    min_value=0.0,
    value=5000.0
)

calendar_age = st.number_input(
    "Calendar Age (Days)",
    min_value=0,
    value=500
)

num_fast_charges = st.number_input(
    "Number of Fast Charges",
    min_value=0,
    value=100
)

charge_c_rate = st.number_input(
    "Charge C Rate",
    min_value=0.0,
    value=1.0
)

discharge_c_rate = st.number_input(
    "Discharge C Rate",
    min_value=0.0,
    value=1.0
)

ambient_temp = st.number_input("Ambient Temperature", value=25.0)

avg_charge_voltage = st.number_input("Average Charge Voltage", value=3.7)

avg_discharge_voltage = st.number_input("Average Discharge Voltage", value=3.6)

depth_of_discharge = st.number_input("Depth of Discharge", value=80.0)

min_voltage = st.number_input("Minimum Voltage", value=3.0)

charge_time = st.number_input("Charge Time (min)", value=120.0)

discharge_time = st.number_input("Discharge Time (min)", value=100.0)

state_of_charge = st.number_input("Average State of Charge", value=70.0)

humidity = st.number_input("Humidity", value=50.0)

coolant_flow = st.number_input("Coolant Flow (L/min)", value=2.0)

manufacturer = st.selectbox(
    "Manufacturer",
    ['BYD', 'LG', 'Panasonic', 'CATL', 'Samsung', ' ']
)

vehicle_model = st.selectbox(
    "Vehicle Model",
    ['Sedan-A', 'Hatch-C', 'SUV-B', 'Truck-D']
)

battery_chemistry = st.selectbox(
    "Battery Chemistry",
    ['LFP', 'NMC', 'NCA']
)

climate_zone = st.selectbox(
    "Climate Zone",
    ['Cold', 'Hot', 'Temperate', 'Coastal', 'hot']
)

input_data = {
    'cycle_number': cycle_number,
    'internal_resistance_mohm': internal_resistance,
    'avg_cell_temp': avg_cell_temp,
    'max_cell_temp': max_cell_temp,
    'ambient_temp': ambient_temp,
    'charge_c_rate': charge_c_rate,
    'discharge_c_rate': discharge_c_rate,
    'avg_charge_voltage': avg_charge_voltage,
    'avg_discharge_voltage': avg_discharge_voltage,
    'depth_of_discharge': depth_of_discharge,
    'min_voltage': min_voltage,
    'charge_time_min': charge_time,
    'discharge_time_min': discharge_time,
    'num_fast_charges': num_fast_charges,
    'calendar_age_days': calendar_age,
    'total_throughput_kwh': total_throughput,
    'state_of_charge_avg': state_of_charge,
    'humidity': humidity,
    'coolant_flow_lpm': coolant_flow,
    'manufacturer': manufacturer,
    'vehicle_model': vehicle_model,
    'battery_chemistry': battery_chemistry,
    'climate_zone': climate_zone
}

# Create an empty DataFrame with the model's expected columns
input_df = pd.DataFrame(
    0,
    index=[0],
    columns=feature_columns
)

# Add numerical values
for col, value in input_data.items():
    if col in feature_columns:
        input_df[col] = value

# Encode categorical values
categorical_cols = [
    'manufacturer',
    'vehicle_model',
    'battery_chemistry',
    'climate_zone'
]

for col in categorical_cols:
    dummy_col = f"{col}_{input_data[col]}"

    if dummy_col in feature_columns:
        input_df[dummy_col] = 1


if st.button("Predict Battery SOH"):

    prediction = model.predict(input_df)

    st.success("Prediction Completed!")

    st.metric(
        label="Predicted Battery SOH",
        value=f"{prediction[0]:.2f}%"
    )