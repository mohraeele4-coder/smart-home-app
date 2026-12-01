import streamlit as st

st.title("📝 Expert System Report & Logs")
st.write("This report explains **WHY** the system made specific decisions.")

if st.session_state.security_log:
    for item in reversed(st.session_state.security_log):
        st.markdown(f"### 🕒 {item['time']}")
        
        # بنقرأ البيانات بالشكل الجديد اللي فيه details
        if "details" in item:
            for detail in item['details']:
                event = detail['Event']
                action = detail['Action']
                reason = detail['Reason']
                
                if event == "All Safe":
                    st.success(f"✅ **Status:** {event} | **Action:** {action}")
                else:
                    st.error(f"🚨 **Event:** {event}")
                    st.warning(f"⚙️ **System Decision:** {action}")
                    st.info(f"💡 **Reasoning (Why?):** {reason}")
        else:
            # عشان لو فيه أحداث قديمة اتسجلت في الجلسة بنفس الشكل القديم
            for event in item.get("events", []):
                st.write("- " + event)
                
        st.divider()

    if st.button("🗑️ Clear Logs"):
        st.session_state.security_log = []
        st.rerun()
else:
    st.info("No events logged yet. Go to the Security page to trigger an event.")