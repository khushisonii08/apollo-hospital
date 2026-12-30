import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

appointment=pd.read_csv("cleaned_appointment.csv")
doctors=pd.read_csv("cleaned_doctors.csv")

total_appointments = appointment["appointment_id"].nunique()
total_patients = appointment["patient_id"].nunique()
total_doctors = doctors["doctor_id"].nunique()
total_revenue = appointment["revenue_realized"].sum()


st.set_page_config(
    page_title="Apollo Hospital Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed")

st.subheader("Apollo hospital Key Performance ")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Appointments", total_appointments,border=True)
col2.metric("Total Patients", total_patients,border=True)
col3.metric("Total Doctors", total_doctors,border=True)
col4.metric("Total Revenue", f"₹{total_revenue:,.0f}",border=True)


st.subheader(" Appointment Demand, Scheduling & Operational Flow")


age_counts = appointment["age_group"].value_counts()
col1, col2 = st.columns(2)

with col1:
  st.caption("Age Group")
  fig, ax = plt.subplots(figsize=(5, 3.5))
  fig.patch.set_alpha(0.0)
  ax.pie(
      age_counts.values,
      labels=age_counts.index,
      autopct="%1.1f%%",
      textprops={"color": "white"},)
  st.pyplot(fig, use_container_width=True)

with col2:
  st.caption("Bookings by Channel & Appointment Type")
  channel_pivot =appointment.pivot_table(
      index="booking_channel",
      columns="appointment_type",
      values="appointment_id",
      aggfunc="count",
      fill_value=0,)
  st.bar_chart(channel_pivot)


col3, col4 = st.columns(2)
with col3:
  wait_by_spec = (
      appointment.groupby("specialty")["wait_time_minutes"]
      .mean()
      .sort_values(ascending=True)
      .tail(10))
  fig, ax = plt.subplots()
  ax.barh(wait_by_spec.index, wait_by_spec.values)
  ax.set_title("Top 10 Specialties by Avg. Wait Time")
  ax.set_xlabel("Avg. Wait Time (min)")
  st.pyplot(fig)

with col4:
  if "no_show_flag" in appointment.columns:
    noshow_rate = appointment.groupby("reminder_type")["no_show_flag"].mean() * 100
    fig, ax = plt.subplots()
    ax.bar(noshow_rate.index.astype(str), noshow_rate.values)
    ax.set_title("No-Show Rate (%) by Reminder Type")
    ax.set_ylabel("No-Show Rate (%)")
    plt.xticks(rotation=30, ha="right")
    st.pyplot(fig)