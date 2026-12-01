import streamlit as st
from gtts import gTTS
import io
from streamlit_mic_recorder import speech_to_text
from datetime import datetime

st.title("🎙️ Smart Voice Assistant")
st.write("Speak your command, and I will control the house for you.")

st.markdown("---")

# --- 1. استقبال الأمر الصوتي (تشغيل المايك) ---
# استخدمنا start_prompt عشان يفضل شغال ويسمع
text = speech_to_text(
    language='en', 
    start_prompt="🎤 Click to Speak", 
    stop_prompt="🛑 Stop & Process", 
    key='stt'
)

# --- 2. تحليل الأمر والرد ---
if text:
    st.success(f"🗣️ You said: **{text}**")
    
    cmd = text.lower().strip()
    response_text = ""
    action_taken = None

    # أوامر الإضاءة
    if "light" in cmd and ("on" in cmd or "turn on" in cmd):
        st.session_state.smart_light_status = "ON"
        response_text = "Okay, I have turned on the smart lights."
        action_taken = "Smart Lights ON"
    elif "light" in cmd and ("off" in cmd or "turn off" in cmd):
        st.session_state.smart_light_status = "OFF"
        response_text = "Okay, I have turned off the smart lights."
        action_taken = "Smart Lights OFF"

    # أوامر التكييف
    elif "ac" in cmd and ("on" in cmd or "turn on" in cmd):
        st.session_state.ac_status = "ON"
        response_text = "Sure, the air conditioner is now on."
        action_taken = "AC ON"
    elif "ac" in cmd and ("off" in cmd or "turn off" in cmd):
        st.session_state.ac_status = "OFF"
        response_text = "The air conditioner is turned off."
        action_taken = "AC OFF"

    # أوامر التلفزيون
    elif "tv" in cmd and ("on" in cmd or "turn on" in cmd):
        st.session_state.tv_status = "ON"
        response_text = "Enjoy your time, the TV is on."
        action_taken = "TV ON"
    elif "tv" in cmd and ("off" in cmd or "turn off" in cmd):
        st.session_state.tv_status = "OFF"
        response_text = "I turned off the TV."
        action_taken = "TV OFF"

    # أوامر الأبواب
    elif "lock" in cmd and "door" in cmd:
        st.session_state.smart_lock_status = "Locked"
        response_text = "The main door is locked and secure."
        action_taken = "Door Locked"
    elif "unlock" in cmd and "door" in cmd:
        st.session_state.smart_lock_status = "Unlocked"
        response_text = "I have unlocked the door. Please be careful."
        action_taken = "Door Unlocked"

    # أوامر الكاميرا
    elif "camera" in cmd and "on" in cmd:
        st.session_state.camera_status = "ON"
        response_text = "Security cameras are now recording."
        action_taken = "Camera ON"
    elif "camera" in cmd and "off" in cmd:
        st.session_state.camera_status = "OFF"
        response_text = "Security cameras are turned off."
        action_taken = "Camera OFF"

    # أوامر الجراج
    elif "garage" in cmd and ("open" in cmd or "on" in cmd):
        st.session_state.garage_door_status = "Open"
        response_text = "Opening the garage door."
        action_taken = "Garage Door Open"
    elif "garage" in cmd and ("close" in cmd or "off" in cmd):
        st.session_state.garage_door_status = "Closed"
        response_text = "The garage door is now closed."
        action_taken = "Garage Door Closed"

    # أوامر الغسالة
    elif "washer" in cmd and ("on" in cmd or "start" in cmd):
        st.session_state.washer_status = "ON"
        response_text = "Starting the washing machine."
        action_taken = "Washing Machine ON"
    elif "washer" in cmd and ("off" in cmd or "stop" in cmd):
        st.session_state.washer_status = "OFF"
        response_text = "The washing machine has stopped."
        action_taken = "Washing Machine OFF"

    # أوامر غسالة الأطباق
    elif "dishwasher" in cmd and ("on" in cmd or "start" in cmd):
        st.session_state.dishwasher_status = "ON"
        response_text = "Starting the dishwasher."
        action_taken = "Dishwasher ON"
    elif "dishwasher" in cmd and ("off" in cmd or "stop" in cmd):
        st.session_state.dishwasher_status = "OFF"
        response_text = "The dishwasher has stopped."
        action_taken = "Dishwasher OFF"

    # أوامر الستائر
    elif "curtain" in cmd and ("open" in cmd or "on" in cmd):
        st.session_state.curtain_status = "Open"
        response_text = "Opening the curtains."
        action_taken = "Curtains Open"
    elif "curtain" in cmd and ("close" in cmd or "off" in cmd):
        st.session_state.curtain_status = "Closed"
        response_text = "Closing the curtains."
        action_taken = "Curtains Closed"

    # الأسئلة
    elif "temperature" in cmd or "weather" in cmd:
        response_text = f"The current temperature inside the house is {st.session_state.temperature} degrees Celsius."
        
    elif "status" in cmd or "home" in cmd:
        active = sum([
            1 if st.session_state.ac_status == "ON" else 0, 
            1 if st.session_state.smart_light_status == "ON" else 0, 
            1 if st.session_state.tv_status == "ON" else 0,
            1 if st.session_state.washer_status == "ON" else 0,
            1 if st.session_state.get("dishwasher_status") == "ON" else 0
        ])
        response_text = f"Your home is currently {st.session_state.smart_lock_status}. There are {active} devices turned on. The temperature is {st.session_state.temperature} degrees."
    else:
        response_text = "Sorry, I didn't understand that command. Please try again."

    # --- 3. تنفيذ القرار وتسجيله في السجلات ---
    if action_taken:
        st.session_state.security_log.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "details": [{"Event": "Voice Command", "Action": action_taken, "Reason": f"User said: '{text}'"}]
        })

        # --- 4. عرض الرد وتحويله لصوت ---
    st.subheader("🤖 System Response")
    st.info(f"**Assistant:** {response_text}")

    try:
        tts = gTTS(text=response_text, lang='en')
        audio_fp = io.BytesIO()
        tts.write_to_fp(audio_fp)
        audio_fp.seek(0)
        st.audio(audio_fp, format='audio/mp3', autoplay=True)
    except Exception as e:
        st.error(f"Audio error: {e}")

    # --- 5. زرار لتأكيد تنفيذ الأمر وتثبيت الحالة ---
    if action_taken:
        st.markdown("---")
        st.write(f"⚙️ **Ready to execute:** {action_taken}")
        if st.button("✅ Confirm & Execute Action", type="primary"):
            # الكود ده بيثبت التغيير في ذاكرة التطبيق
            if "Lights ON" in action_taken: st.session_state.smart_light_status = "ON"
            if "Lights OFF" in action_taken: st.session_state.smart_light_status = "OFF"
            if "AC ON" in action_taken: st.session_state.ac_status = "ON"
            if "AC OFF" in action_taken: st.session_state.ac_status = "OFF"
            if "TV ON" in action_taken: st.session_state.tv_status = "ON"
            if "TV OFF" in action_taken: st.session_state.tv_status = "OFF"
            if "Door Locked" in action_taken: st.session_state.smart_lock_status = "Locked"
            if "Door Unlocked" in action_taken: st.session_state.smart_lock_status = "Unlocked"
            if "Camera ON" in action_taken: st.session_state.camera_status = "ON"
            if "Camera OFF" in action_taken: st.session_state.camera_status = "OFF"
            if "Garage Door Open" in action_taken: st.session_state.garage_door_status = "Open"
            if "Garage Door Closed" in action_taken: st.session_state.garage_door_status = "Closed"
            if "Washing Machine ON" in action_taken: st.session_state.washer_status = "ON"
            if "Washing Machine OFF" in action_taken: st.session_state.washer_status = "OFF"
            if "Dishwasher ON" in action_taken: st.session_state.dishwasher_status = "ON"
            if "Dishwasher OFF" in action_taken: st.session_state.dishwasher_status = "OFF"
            if "Curtains Open" in action_taken: st.session_state.curtain_status = "Open"
            if "Curtains Closed" in action_taken: st.session_state.curtain_status = "Closed"
            
            st.success("✅ Action Executed Successfully!")
            st.rerun()