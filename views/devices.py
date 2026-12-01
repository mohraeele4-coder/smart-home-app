import streamlit as st

st.title("📺 Smart Devices Control")
st.write("Control all your smart home devices. Consumption rates are shown for each device.")

st.markdown("---")

# ==========================================
# 1. Climate Control
# ==========================================
st.subheader("🌡️ Climate Control")
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### ❄️ Air Conditioner")
        st.caption("⚡ 1.5 kWh/h | 💧 0 L/h")
        ac_on = st.toggle("Turn ON AC", value=(st.session_state.ac_status == "ON"))
        st.session_state.ac_status = "ON" if ac_on else "OFF"
        if ac_on: st.success("Status: ON")
        else: st.info("Status: OFF")

with col2:
    with st.container(border=True):
        st.markdown("### 🔥 Heater")
        st.caption("⚡ 2.0 kWh/h | 💧 0 L/h")
        heater_on = st.toggle("Turn ON Heater", value=(st.session_state.heater_status == "ON"))
        st.session_state.heater_status = "ON" if heater_on else "OFF"
        if heater_on: st.success("Status: ON")
        else: st.info("Status: OFF")

st.markdown("---")

# ==========================================
# 2. Entertainment & Lighting
# ==========================================
st.subheader("💡 Lighting & Entertainment")
col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.markdown("### 📺 Smart TV")
        st.caption("⚡ 0.1 kWh/h | 💧 0 L/h")
        tv_on = st.toggle("Turn ON TV", value=(st.session_state.tv_status == "ON"))
        st.session_state.tv_status = "ON" if tv_on else "OFF"
        if tv_on: st.success("Status: ON")
        else: st.info("Status: OFF")

with col4:
    with st.container(border=True):
        st.markdown("### 💡 Smart Lights")
        st.caption("⚡ 0.05 kWh/h | 💧 0 L/h")
        light_on = st.toggle("Turn ON Lights", value=(st.session_state.smart_light_status == "ON"))
        st.session_state.smart_light_status = "ON" if light_on else "OFF"
        if light_on: st.success("Status: ON")
        else: st.info("Status: OFF")

st.markdown("---")

# ==========================================
# 3. Security & Entry
# ==========================================
st.subheader("🛡️ Security & Entry")
col5, col6 = st.columns(2)

with col5:
    with st.container(border=True):
        st.markdown("### 🚗 Garage Door")
        st.caption("⚡ 0.05 kWh/h (When moving)")
        garage_status = st.radio("Garage Status", ["Closed", "Open"], 
                                 index=0 if st.session_state.garage_door_status == "Closed" else 1)
        st.session_state.garage_door_status = garage_status
        if garage_status == "Open": st.warning("Status: Open")
        else: st.success("Status: Closed")

with col6:
    with st.container(border=True):
        st.markdown("### 📹 Security Camera")
        st.caption("⚡ 0.01 kWh/h | 💧 0 L/h")
        cam_on = st.toggle("Turn ON Camera", value=(st.session_state.camera_status == "ON"))
        st.session_state.camera_status = "ON" if cam_on else "OFF"
        if cam_on: st.success("Status: Recording")
        else: st.error("Status: OFF")

st.markdown("---")

# ==========================================
# 4. Home Essentials
# ==========================================
st.subheader("🏠 Home Essentials")
col7, col8 = st.columns(2)

with col7:
    with st.container(border=True):
        st.markdown("### 🔒 Smart Door Lock")
        st.caption("⚡ 0.01 kWh/h")
        lock_status = st.radio("Door Lock Status", ["Locked", "Unlocked"], 
                               index=0 if st.session_state.smart_lock_status == "Locked" else 1)
        st.session_state.smart_lock_status = lock_status
        if lock_status == "Locked": st.success("Status: Locked Secure")
        else: st.warning("Status: Unlocked (Warning)")

with col8:
    with st.container(border=True):
        st.markdown("### 🪟 Smart Curtains")
        st.caption("⚡ 0.02 kWh/h")
        curtain_status = st.radio("Curtain Status", ["Closed", "Open"], 
                                  index=0 if st.session_state.curtain_status == "Closed" else 1)
        st.session_state.curtain_status = curtain_status
        if curtain_status == "Open": st.info("Status: Open")
        else: st.success("Status: Closed")

st.markdown("---")

# ==========================================
# 5. Kitchen & Utility
# ==========================================
st.subheader("🍳 Kitchen & Utility")
col9, col10 = st.columns(2)

with col9:
    with st.container(border=True):
        st.markdown("### 🔊 Smart Speaker")
        st.caption("⚡ 0.05 kWh/h")
        speaker_on = st.toggle("Turn ON Speaker", value=(st.session_state.speaker_status == "ON"))
        st.session_state.speaker_status = "ON" if speaker_on else "OFF"
        if speaker_on: st.success("Status: Listening")
        else: st.info("Status: OFF")

with col10:
    with st.container(border=True):
        st.markdown("### 🧺 Washing Machine")
        st.caption("⚡ 1.0 kWh/h | 💧 50 L/h")
        washer_on = st.toggle("Turn ON Washer", value=(st.session_state.washer_status == "ON"))
        st.session_state.washer_status = "ON" if washer_on else "OFF"
        if washer_on: st.warning("Status: Washing...")
        else: st.info("Status: OFF")

st.markdown("---")

# ==========================================
# 6. Smart Cleaning & Dishes
# ==========================================
st.subheader("🧹 Cleaning")
col11, col12 = st.columns(2)

with col11:
    with st.container(border=True):
        st.markdown("### 🤖 Robot Vacuum")
        st.caption("⚡ 0.8 kWh/h")
        vacuum_status = st.selectbox("Vacuum Status", ["Charging", "Cleaning", "Returning to Base"],
                                     index=["Charging", "Cleaning", "Returning to Base"].index(st.session_state.vacuum_status))
        st.session_state.vacuum_status = vacuum_status
        st.info(f"Status: {vacuum_status}")

with col12:
    with st.container(border=True):
        st.markdown("### 🍽️ Dishwasher")
        st.caption("⚡ 1.2 kWh/h | 💧 15 L/h")
        dishwasher_on = st.toggle("Turn ON Dishwasher", value=(st.session_state.get("dishwasher_status", "OFF") == "ON"))
        st.session_state.dishwasher_status = "ON" if dishwasher_on else "OFF"
        if dishwasher_on: st.warning("Status: Washing Dishes...")
        else: st.info("Status: OFF")
