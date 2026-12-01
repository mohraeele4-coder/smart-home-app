import streamlit as st
from datetime import datetime
import urllib.parse

st.title("🛡️ Security System & Emergency Services")
st.write("Select the current status of your home to run the security checks.")

# --- المدخلات (Inputs) ---
col1, col2 = st.columns(2)
with col1:
    house_door = st.selectbox("🚪 House Door", ["Closed", "Open"])
    garage_door = st.selectbox("🚗 Garage Door", ["Closed", "Open"])
with col2:
    gas = st.selectbox("🧪 Gas Status", ["No Leak", "Leak Detected"])
    fire = st.selectbox("🔥 Fire Status", ["No Fire", "Fire Detected"])

if st.button("🔍 Analyze & Alert", type="primary"):
    
    # --- تحليل الحالة (Logic) ---
    gas_danger = gas == "Leak Detected"
    fire_danger = fire == "Fire Detected"
    house_door_open = house_door == "Open"
    garage_door_open = garage_door == "Open"
    
    is_danger = gas_danger or fire_danger or house_door_open or garage_door_open

    # --- تشغيل صوت الإنذار (Alarm Sound) ---
    if is_danger:
        alarm_html = """
        <audio autoplay>
            <source src="https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg" type="audio/ogg">
        </audio>
        """
        st.components.v1.html(alarm_html, height=0)
        
    # --- تسجيل الأحداث (Logs) مع التفسير ---
    events = []
    if gas_danger: 
        events.append({"Event": "Gas Leak", "Action": "Close Valve", "Reason": "Gas sensor detected a leak."})
    if fire_danger:     
     if fire_danger:
        st.error("🔥 Danger: Fire Detected! (Alarm Triggered)")
        st.warning("Expert Decision: Evacuate immediately.")
        
        # --- محاكاة الـ GPS والمطافي ---
        st.markdown("---")
        st.error("🚒 **EMERGENCY CALL INITIATED** 🚒")
        # إحداثيات المنزل الحقيقية من الخريطة
        fake_lat = f"{st.session_state.home_lat:.4f}"
        fake_lon = f"{st.session_state.home_lon:.4f}"
        
        st.markdown(f"""
        <div style="background-color: #ff4b4b; padding: 15px; border-radius: 10px; color: white; text-align: center;">
            <h3>📞 Calling Civil Defense (Fire Dept)...</h3>
            <p>System has automatically sent your GPS location to the nearest Fire Station.</p>
            <p><b>📍 Location:</b> Lat {fake_lat}, Lon {fake_lon}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # زرار ينقلك لصفحة الخريطة
        if st.button("🗺️ View Emergency Route on Map"):
            st.switch_page("views/emergency_map.py")
            
        st.markdown("---")

        events.append({"Event": "Fire", "Action": "Call Civil Defense (Fire Dept)", "Reason": "Smoke/Fire sensor detected fire."})
    if house_door_open: 
        events.append({"Event": "House Door Open", "Action": "Send Alert", "Reason": "Door sensor indicates it is open."})
    if garage_door_open: 
        events.append({"Event": "Garage Door Open", "Action": "Send Alert", "Reason": "Garage sensor indicates it is open."})
    
    if not events: 
        events.append({"Event": "All Safe", "Action": "None", "Reason": "All sensors are normal."})
    
    st.session_state.security_log.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "details": events,
    })

    # --- عرض التحذيرات (Warnings) ---
    if gas_danger:
        st.error("🚨 Danger: Gas Leak Detected! (Alarm Triggered)")
        st.warning("Expert Decision: Close the gas valve immediately.")
        if fire_danger:
             st.error("🔥 Danger: Fire Detected! (Alarm Triggered)")
        st.warning("Expert Decision: Evacuate immediately.")
        
        # --- محاكاة الـ GPS والمطافي ---
        st.markdown("---")
        st.error("🚒 **EMERGENCY CALL INITIATED** 🚒")
        fake_lat = f"{st.session_state.home_lat:.4f}"
        fake_lon = f"{st.session_state.home_lon:.4f}"
        st.markdown(f"""
        <div style="background-color: #ff4b4b; padding: 15px; border-radius: 10px; color: white; text-align: center;">
            <h3>📞 Calling Civil Defense (Fire Dept)...</h3>
            <p>System has automatically sent your GPS location to the nearest Fire Station.</p>
            <p><b>📍 Location:</b> Lat {fake_lat}, Lon {fake_lon}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # زرار ينقلك لصفحة الخريطة
        if st.button("🗺️ View Emergency Route on Map"):
            st.switch_page("views/emergency_map.py")
            
        st.markdown("---")
     
        st.markdown(f"""
        <div style="background-color: #ff4b4b; padding: 15px; border-radius: 10px; color: white; text-align: center;">
            <h3>📞 Calling Civil Defense (Fire Dept)...</h3>
            <p>System has automatically sent your GPS location to the nearest Fire Station.</p>
            <p><b>📍 Location Coordinates:</b> Lat {fake_lat}, Lon {fake_lon}</p>
            <p><b>ETA:</b> 5 Minutes</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("---")

    if house_door_open:
        st.warning("🚪 Alert: House Door is Open.")
    if garage_door_open:
        st.warning("🚗 Alert: Garage Door is Open.")
        
    if not is_danger:
        st.success("✅ All systems are safe. No alarm triggered.")

    # --- إرسال الواتساب (WhatsApp Auto-Send) ---
    if is_danger:
        st.markdown("---")
        phone = st.session_state.user_phone.strip().replace("+", "").replace(" ", "")
        
        alert_msg = "EMERGENCY in Smart Home: "
        event_names = [d["Event"] for d in events if d["Event"] != "All Safe"]
        alert_msg += ", ".join(event_names)
        
        if phone:
            st.write("Attempting to send WhatsApp message...")
            try:
                import pywhatkit
                pywhatkit.sendwhatmsg_instantly(
                    phone_no=f"+{phone}", 
                    message=alert_msg,
                    wait_time=25, 
                    tab_close=False 
                )
                st.success("✅ WhatsApp message sent successfully! Check your browser.")
            except Exception as e:
                st.error(f"Auto-send failed: {e}")
                st.info("👇 Please use the button below to send manually.")
                
                encoded_msg = urllib.parse.quote(alert_msg)
                wa_url = f"https://wa.me/{phone}?text={encoded_msg}"
                st.link_button("💬 Send WhatsApp Manually", wa_url, type="primary")
        else:
            st.warning("⚠️ No phone number saved. Please update your profile.")