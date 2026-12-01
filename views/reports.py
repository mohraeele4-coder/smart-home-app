import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Analytics & Home Reports")
st.write("Overview of your home's status, energy consumption, and security events.")

st.markdown("---")

# ==========================================
# 1. الأرقام السريعة (Metrics)
# ==========================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    active_devices = sum([
        1 if st.session_state.ac_status == "ON" else 0,
        1 if st.session_state.heater_status == "ON" else 0,
        1 if st.session_state.tv_status == "ON" else 0,
        1 if st.session_state.smart_light_status == "ON" else 0,
        1 if st.session_state.washer_status == "ON" else 0,
        1 if st.session_state.get("dishwasher_status") == "ON" else 0
    ])
    st.metric("Active Devices", active_devices)

with col2:
    st.metric("Temperature", f"{st.session_state.temperature} °C")

with col3:
    st.metric("Security Events", len(st.session_state.security_log))

with col4:
    security_status = "Secure 🔒" if st.session_state.smart_lock_status == "Locked" else "Vulnerable 🔓"
    st.metric("Home Status", security_status)

st.markdown("---")

# ==========================================
# 2. الرسم البياني المتحرك (Live Chart)
# ==========================================
st.subheader("⚡ Live Device Power Consumption (kWh/hour)")

rates = st.session_state.energy_rates
live_data = []

if st.session_state.ac_status == "ON": live_data.append({"Device": "AC", "Power": rates["AC"]["power"]})
if st.session_state.heater_status == "ON": live_data.append({"Device": "Heater", "Power": rates["Heater"]["power"]})
if st.session_state.tv_status == "ON": live_data.append({"Device": "Smart TV", "Power": rates["TV"]["power"]})
if st.session_state.smart_light_status == "ON": live_data.append({"Device": "Lights", "Power": rates["Lights"]["power"]})
if st.session_state.washer_status == "ON": live_data.append({"Device": "Washing Machine", "Power": rates["Washer"]["power"]})
if st.session_state.get("dishwasher_status") == "ON": live_data.append({"Device": "Dishwasher", "Power": rates["Dishwasher"]["power"]})

if live_data:
    df_live = pd.DataFrame(live_data)
    
    # إنشاء الرسم البياني باستخدام Plotly
    fig = px.bar(
        df_live, 
        x="Device", 
        y="Power", 
        color="Power",
        color_continuous_scale="Blues",
        text_auto='.2f'
    )
    
    # إعدادات شكل الرسمة والأنيميشن
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        transition_duration=800,
        xaxis_title="Devices",
        yaxis_title="Consumption (kWh)",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    # عرض الرسمة
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("💤 No devices are currently turned ON. Turn on some devices to see live consumption.")

st.markdown("---")

# ==========================================
# 3. حسابات الاستهلاك (الكهرباء والماية)
# ==========================================
st.subheader("⚡ Detailed Energy & Water Consumption")

total_power = 0
total_water = 0

if st.session_state.ac_status == "ON": 
    total_power += rates["AC"]["power"]; total_water += rates["AC"]["water"]
if st.session_state.heater_status == "ON": 
    total_power += rates["Heater"]["power"]; total_water += rates["Heater"]["water"]
if st.session_state.tv_status == "ON": 
    total_power += rates["TV"]["power"]; total_water += rates["TV"]["water"]
if st.session_state.smart_light_status == "ON": 
    total_power += rates["Lights"]["power"]; total_water += rates["Lights"]["water"]
if st.session_state.camera_status == "ON": 
    total_power += rates["Camera"]["power"]; total_water += rates["Camera"]["water"]
if st.session_state.washer_status == "ON": 
    total_power += rates["Washer"]["power"]; total_water += rates["Washer"]["water"]
if st.session_state.get("dishwasher_status") == "ON": 
    total_power += rates["Dishwasher"]["power"]; total_water += rates["Dishwasher"]["water"]

col_e1, col_e2 = st.columns(2)

with col_e1:
    st.error(f"💡 Total Electricity: **{total_power:.2f} kWh / hour**")
with col_e2:
    st.info(f"💧 Total Water: **{total_water} Liters / hour**")

st.markdown("---")

# ==========================================
# 4. جدول حالة الأجهزة
# ==========================================
st.subheader("📱 Devices Overview")

device_data = {
    "Device": ["Air Conditioner", "Heater", "Smart TV", "Smart Lights", "Camera", "Washing Machine", "Dishwasher"],
    "Status": [
        st.session_state.ac_status,
        st.session_state.heater_status,
        st.session_state.tv_status,
        st.session_state.smart_light_status,
        st.session_state.camera_status,
        st.session_state.washer_status,
        st.session_state.get("dishwasher_status", "OFF")
    ]
}

df_devices = pd.DataFrame(device_data)
st.dataframe(df_devices, use_container_width=True, hide_index=True)