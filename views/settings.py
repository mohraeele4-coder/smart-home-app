import streamlit as st

st.title("⚙️ Settings")
st.write("Welcome to the settings page. Here you can manage your system preferences.")

st.session_state.ac_enabled = st.toggle("Allow AC Recommendation", value=st.session_state.ac_enabled)
st.session_state.heater_enabled = st.toggle("Allow Heater Recommendation", value=st.session_state.heater_enabled)