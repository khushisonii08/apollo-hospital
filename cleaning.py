import pandas as pd
import numpy as np

appointment=pd.read_csv("apollo_appointments_fact.csv")
doctors=pd.read_csv("apollo_doctors_dim.csv")

appointment.columns = appointment.columns.str.strip()
doctors.columns = doctors.columns.str.strip() 

doctors.head(5)
appointment.head(5)

appointment.info()
doctors.info()

appointment['appointment_date'] = pd.to_datetime(
    appointment['appointment_date'],
    errors='coerce'
)
appointment['booking_date'] = pd.to_datetime(
    appointment['booking_date'],
)

appointment.describe()
doctors.describe()

appointment.isnull().sum()
doctors.isnull().sum()

appointment.duplicated().sum()
doctors.duplicated().sum()

appointment = appointment.fillna("Unknown")
doctors = doctors.fillna("Unknown")


total_appointments = len(appointment)
total_appointments

kpi = {
    "Total Appointments": appointment["appointment_id"].nunique(),
    "Total Patients": appointment["patient_id"].nunique(),
    "Total Doctors": appointment["doctor_id"].nunique(),
    "Total Revenue": round(appointment["revenue_realized"].sum(),2),
    "Average Consultation Fee":round(appointment["consultation_fee"].mean(),2),
    "Average Waiting Time": round(appointment["wait_time_minutes"].mean(),2),
    "Doctor Utilization": round(appointment["doctor_utilization_pct"].mean(),2),
    "Total Cancelled": (
        appointment["appointment_status"]
        .astype(str).str.lower().eq("cancelled").sum()
    )
}
kpi

appointment.to_csv("cleaned_appointment.csv", index=False)
doctors.to_csv("cleaned_doctors.csv", index=False)