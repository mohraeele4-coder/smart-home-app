
import streamlit as st
from lamp_component import show_lamp

# ==========================================
# عرض الأباجورة واستقبال بيانات الدخول
# ==========================================
login_data = show_lamp()

# ==========================================
# التحقق من تسجيل الدخول
# ==========================================
if isinstance(login_data, dict) and login_data.get("login_attempt"):

    username = login_data.get("username", "").strip()
    password = login_data.get("password", "").strip()

    if username == "admin" and password == "1234":

        st.session_state.logged_in = True

        # إظهار صفحة Profile بعد تسجيل الدخول
        st.session_state.profile_completed = False

        st.success("Access Granted!")
        st.rerun()

    else:
        st.error("Invalid Username or Password")