import streamlit as st
from expertsystem import evaluate_home_state

st.title("🤖 Expert System Decisions")
st.write("The system uses IF-THEN rules to make decisions based on current facts.")

# 1. جمع الحقائق من باقي الصفحات
facts = {
    "temperature": st.session_state.temperature,
    "ac_status": st.session_state.ac_status,
    "heater_status": st.session_state.heater_status,
    # بنفترض إن مفيش غاز أو حريق لحد ما نغيرهم في شاشة الأمان
    "gas_leak": False, 
    "fire": False      
}

st.subheader("Current Facts (Inputs)")
st.json(facts)

st.markdown("---")
st.subheader("System Rules & Actions")

# 2. تمرير الحقائق لمحرك الاستدلال
decisions = evaluate_home_state(facts)

# 3. عرض القرارات
for d in decisions:
    with st.container(border=True):
        st.error(f"**{d['rule']}**")
        st.write(f"👉 **Action:** {d['action']}")
        st.info(f"💡 **Reasoning:** {d['reason']}")