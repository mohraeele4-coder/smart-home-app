import streamlit as st

st.title("💡 Lighting & Temperature")

# ---------- Lighting ----------
st.subheader("Lighting Control")
light = st.selectbox(
    "Select Lighting Status",
    ["Auto", "ON", "OFF"],
    index=["Auto", "ON", "OFF"].index(st.session_state.get("light_setting", "Auto")),
)
st.session_state.light_setting = light

if light == "ON":
    st.success("💡 Light is ON (Simulation).")
elif light == "OFF":
    st.info("🌙 Light is OFF (Simulation).")
else:
    st.info("🤖 Auto Mode: System will decide based on rules.")

st.markdown("---")

# ---------- Temperature ----------
st.subheader("🌡️ Home Temperature Simulation")
st.session_state.temperature = st.slider(
    "Select Temperature",
    min_value=10, max_value=40,
    value=int(st.session_state.temperature),
)
temp = st.session_state.temperature
st.metric("Current Temperature (Simulation)", f"{temp} °C")

if temp >= 30:
    if st.session_state.ac_enabled:
        st.warning("❄️ Expert Decision: Turn ON AC (Temperature is 30° or above).")
    else:
        st.warning("AC is disabled in settings, so the system will not recommend turning it on.")
elif temp <= 18:
    if st.session_state.heater_enabled:
        st.info("🔥 Expert Decision: Turn ON Heater (Temperature is 18° or below).")
    else:
        st.warning("Heater is disabled in settings.")
else:
    st.success("✅ Temperature is moderate. No cooling or heating needed.")

st.caption("AC and Heater here are simulation decisions only.")