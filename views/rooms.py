import streamlit as st
from datetime import datetime

st.title("🚪 Smart Rooms Automation")
st.write("The Expert System monitors room occupancy and manages lighting to save energy.")

# اختيار الغرفة
room = st.selectbox("Select a Room", ["Living Room", "Bedroom", "Kitchen"])

# إنشاء متغير لحالة النور خاص بكل غرفة لو مش موجود
light_key = f"light_{room.replace(' ', '_').lower()}"
if light_key not in st.session_state:
    st.session_state[light_key] = "OFF"

st.markdown("---")

# واجهة المستخدم للغرفة
col1, col2 = st.columns(2)

with col1:
    occupancy = st.radio("Is there a person in the room?", ["Yes", "No"], key=f"occ_{room}")
    
with col2:
    st.write("💡 **Light Status**")
    if st.session_state[light_key] == "ON":
        st.success("Light is ON")
    else:
        st.error("Light is OFF")

st.markdown("---")

# ==========================================
# 🧠 Expert System Logic (قواعد النظام الخبير)
# ==========================================

# الحالة 1: في حد في الغرفة والنور مقفول
if occupancy == "Yes" and st.session_state[light_key] == "OFF":
    st.warning("🔔 **System Notification:** A person is detected in the room. Do you want to turn on the light?")
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("✅ Yes, Turn ON"):
            st.session_state[light_key] = "ON"
            # تسجيل القرار
            st.session_state.security_log.append({
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "details": [{"Event": f"Light ON in {room}", "Action": "Turn ON", "Reason": "User accepted system suggestion."}]
            })
            st.rerun()
    with col_btn2:
        if st.button("❌ No, Keep OFF"):
            st.info("User declined the suggestion. Light remains OFF.")

# الحالة 2: مفيش حد في الغرفة والنور شغال
elif occupancy == "No" and st.session_state[light_key] == "ON":
    st.error("⚠️ **Energy Waste Detected!** No person in the room, but light is ON.")
    st.write("🤖 The Expert System is automatically turning off the light to save energy...")
    
    # النظام بيقفل النور فوراً من غير ما يسأل
    st.session_state[light_key] = "OFF"
    st.toast("⚡ Auto-Action: Light turned OFF to save energy.")
    
    # تسجيل القرار
    st.session_state.security_log.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "details": [{"Event": f"Light OFF in {room}", "Action": "Auto Turn OFF", "Reason": "No person detected. Energy saving activated."}]
    })
    st.rerun()

# الحالة 3: في حد والنور شغال
elif occupancy == "Yes" and st.session_state[light_key] == "ON":
    st.success("✅ Perfect! Person is in the room and the light is ON.")

# الحالة 4: مفيش حد والنور مقفول
elif occupancy == "No" and st.session_state[light_key] == "OFF":
    st.info("🌙 Room is empty and light is OFF. All good.")

# عرض التقرير المصغر للغرفة
st.markdown("---")
st.caption(f"🤖 Expert System is actively monitoring the {room}.")