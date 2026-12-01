import streamlit as st
import plotly.graph_objects as go

st.title("🏠 Smart Home Dashboard")
st.write(f"Welcome back, **{st.session_state.user_name}**!")
st.caption(f"🏡 {st.session_state.home_name} | 📍 Lat: {st.session_state.home_lat:.2f}, Lon: {st.session_state.home_lon:.2f}")

st.markdown("---")

# --- 1. الأرقام السريعة (Metrics) ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    active_devices = sum([
        1 if st.session_state.ac_status == "ON" else 0,
        1 if st.session_state.tv_status == "ON" else 0,
        1 if st.session_state.smart_light_status == "ON" else 0,
        1 if st.session_state.washer_status == "ON" else 0,
        1 if st.session_state.get("dishwasher_status") == "ON" else 0
    ])
    st.metric("Active Devices", active_devices)

with col2:
    st.metric("Temperature", f"{st.session_state.temperature} °C")

with col3:
    security_status = "Secure 🔒" if st.session_state.smart_lock_status == "Locked" else "Unlocked 🔓"
    st.metric("Door Status", security_status)

with col4:
    cam_status = "Recording 🟢" if st.session_state.camera_status == "ON" else "Offline 🔴"
    st.metric("Camera", cam_status)

st.markdown("---")

# --- 2. عداد الحرارة الدائري (Gauge Chart) ---
st.subheader("📊 Live Temperature Sensor")

temp_value = int(st.session_state.temperature)

fig_temp = go.Figure(go.Indicator(
    mode = "gauge+number",
    value = temp_value,
    title = {'text': "Temperature (°C)", 'font': {'size': 20, 'color': '#8CCFEA'}},
    gauge = {
        'axis': {'range': [10, 40], 'tickwidth': 1, 'tickcolor': "white"},
        'bar': {'color': "#8CCFEA"},
        'bgcolor': "rgba(26, 26, 36, 0.8)",
        'borderwidth': 2,
        'bordercolor': "#344252",
        'steps': [
            {'range': [10, 18], 'color': "rgba(59, 130, 246, 0.3)"},
            {'range': [18, 30], 'color': "rgba(34, 197, 94, 0.3)"},
            {'range': [30, 40], 'color': "rgba(239, 68, 68, 0.3)"}
        ]
    }
))

fig_temp.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    font={'color': "#EAF2F8"},
    height=300,
    margin=dict(l=20, r=20, t=50, b=20)
)

st.plotly_chart(fig_temp, use_container_width=True)

st.markdown("---")

# --- 3. قسم التنبيهات السريعة (Alerts) ---
st.subheader("🚨 System Alerts")

if st.session_state.smart_lock_status == "Unlocked":
    st.warning("⚠️ **Warning:** The main door is currently UNLOCKED.")

if active_devices == 0:
    st.info("💤 All devices are turned OFF. The house is resting.")

if st.session_state.temperature >= 30:
    st.error(f"🔥 **High Temperature:** It's {st.session_state.temperature}°C. Consider turning on the AC.")
elif st.session_state.temperature <= 18:
    st.info(f"🥶 **Low Temperature:** It's {st.session_state.temperature}°C. Consider turning on the Heater.")
else:
    st.success("✅ Temperature is comfortable.")

st.markdown("---")

# --- 4. آخر الأحداث (Recent Logs) ---
st.subheader("📝 Recent Activity")

if st.session_state.security_log:
    for item in reversed(st.session_state.security_log[-3:]):
        st.markdown(f"**🕒 {item['time']}**")
        for detail in item['details']:
            st.caption(f"• {detail['Event']} ➔ {detail['Action']}")
else:
    st.caption("No recent activity.")