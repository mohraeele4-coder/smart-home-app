
import streamlit as st
from save_data import load_user_data

# ==========================================
# 1. إعدادات الصفحة (Page Configuration)
# ==========================================
st.set_page_config(
    page_title="Smart Home Expert System",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================
# 2. التصميم الاحترافي + الفانوس
# ==========================================
st.markdown("""
<style>

/* خلفية التطبيق */
.stApp {
    background: radial-gradient(circle at top right, #172330, #0B0C10) !important;
    color: #E2E8F0 !important;
}

/* العناوين */
h1, h2, h3, h4 {
    color: #8CCFEA !important;
    font-weight: bold !important;
}

/* الأزرار */
.stButton > button {
    background: linear-gradient(135deg, #8CCFEA, #4D9FCA) !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px;
    box-shadow: 0 4px 15px rgba(140, 207, 234, 0.22) !important;
    transition: all 0.3s ease !important;
    width: 100%;
}

.stButton > button:hover {
    transform: scale(1.02);
    box-shadow: 0 6px 20px rgba(140, 207, 234, 0.32) !important;
}

/* كروت الأرقام */
div[data-testid="stMetric"] {
    background: rgba(26, 26, 36, 0.8) !important;
    border: 1px solid rgba(140, 207, 234, 0.16) !important;
    border-radius: 15px !important;
    padding: 20px !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5) !important;
}

div[data-testid="stMetric"] label {
    color: #AAB7C5 !important;
    font-size: 14px !important;
}

div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
    color: #8CCFEA !important;
    font-weight: 900 !important;
    font-size: 32px !important;
}

/* القائمة الجانبية */
section[data-testid="stSidebar"] {
    background-color: #101923 !important;
    border-right: 1px solid rgba(140, 207, 234, 0.14) !important;
}

/* مربعات الإدخال */
div[data-baseweb="select"] > div,
.stTextInput > div > div > input,
.stNumberInput > div > div > input {
    background-color: #172330 !important;
    border: 1px solid #344252 !important;
    color: white !important;
    border-radius: 10px !important;
}

/* الكروت */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(26, 26, 36, 0.6) !important;
    border: 1px solid #344252 !important;
    border-radius: 15px !important;
    transition: all 0.3s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #8CCFEA !important;
    box-shadow: 0 0 15px rgba(140, 207, 234, 0.14) !important;
}

/* ==========================================
   NEXA ICE BLUE - GLOBAL READABILITY
   ========================================== */

.stApp, .stApp p, .stApp li, .stApp label,
.stApp [data-testid="stMarkdownContainer"] p {
    color: #EAF2F8;
}

/* Secondary text */
.stApp small, .stApp .stCaption,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stWidgetLabel"] p {
    color: #AAB7C5 !important;
}

/* Sidebar navigation */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a,
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] span {
    color: #EAF2F8 !important;
}

section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"] {
    color: #8CCFEA !important;
}

/* Inputs and placeholders */
.stTextInput input, .stNumberInput input, textarea {
    color: #F1F5F9 !important;
}

.stTextInput input::placeholder, textarea::placeholder {
    color: #AAB7C5 !important;
}

/* Links */
.stApp a {
    color: #8CCFEA;
}

/* ==========================================
   NEXA - BLACK LANTERN WITH BLUE LIGHT
   ========================================== */

/* مساحة التنقل */
section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
    overflow: visible !important;
}

/* الصفحة المختارة */
section[data-testid="stSidebar"]
[data-testid="stSidebarNav"]
a[aria-current="page"] {
    position: relative !important;
    overflow: visible !important;
    padding-left: 52px !important;
    background: rgba(0, 120, 255, 0.09) !important;
    border-radius: 10px !important;
    min-height: 45px !important;
}

/* الحبل الأسود */
section[data-testid="stSidebar"]
[data-testid="stSidebarNav"]
a[aria-current="page"]::before {
    content: "";
    position: absolute;
    left: 26px;
    top: -17px;
    width: 2px;
    height: 20px;
    background: #050505;
    transform-origin: top center;
    animation: nexaLanternSwing 2.5s ease-in-out infinite;
    z-index: 100;
}

/* رسمة الفانوس */
section[data-testid="stSidebar"]
[data-testid="stSidebarNav"]
a[aria-current="page"]::after {
    content: "";
    position: absolute;
    left: 10px;
    top: 1px;
    width: 34px;
    height: 42px;
    background-repeat: no-repeat;
    background-position: center;
    background-size: contain;

    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 80 100'%3E%3Cdefs%3E%3CradialGradient id='blue' cx='50%25' cy='50%25' r='50%25'%3E%3Cstop offset='0%25' stop-color='%23B9E8FF'/%3E%3Cstop offset='45%25' stop-color='%230C8DFF'/%3E%3Cstop offset='100%25' stop-color='%23004499'/%3E%3C/radialGradient%3E%3Cfilter id='glow'%3E%3CfeGaussianBlur stdDeviation='5' result='blur'/%3E%3CfeMerge%3E%3CfeMergeNode in='blur'/%3E%3CfeMergeNode in='SourceGraphic'/%3E%3C/feMerge%3E%3C/filter%3E%3C/defs%3E%3Cpath d='M40 0 L40 13' stroke='%23000000' stroke-width='5'/%3E%3Cpath d='M27 13 L53 13 L59 24 L69 31 L62 76 L52 91 L28 91 L18 76 L11 31 L21 24 Z' fill='%23050505' stroke='%23000000' stroke-width='4'/%3E%3Cpath d='M24 32 L56 32 L52 75 L28 75 Z' fill='url(%23blue)' filter='url(%23glow)'/%3E%3Cpath d='M18 27 L62 27 M17 78 L63 78' stroke='%23000000' stroke-width='5'/%3E%3Cpath d='M28 14 L52 14 M25 91 L55 91 L49 98 L31 98 Z' fill='%23000000'/%3E%3Cpath d='M40 20 L40 87 M20 52 L60 52' stroke='%23000000' stroke-width='2'/%3E%3C/svg%3E");

    filter:
        drop-shadow(0 0 5px #168CFF)
        drop-shadow(0 0 12px rgba(0, 120, 255, 0.9));

    transform-origin: center -17px;
    animation: nexaLanternSwing 2.5s ease-in-out infinite;
    z-index: 101;
}

/* حركة الفانوس */
@keyframes nexaLanternSwing {
    0%, 100% {
        transform: rotate(-8deg);
    }

    50% {
        transform: rotate(8deg);
    }
}

/* تقليل الحركة */
@media (prefers-reduced-motion: reduce) {
    section[data-testid="stSidebar"]
    [data-testid="stSidebarNav"]
    a[aria-current="page"]::before,
    section[data-testid="stSidebar"]
    [data-testid="stSidebarNav"]
    a[aria-current="page"]::after {
        animation: none !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. تهيئة المتغيرات
# ==========================================
defaults = {
    "logged_in": False,
    "profile_completed": False,
    "user_name": "",
    "user_email": "",
    "user_phone": "",
    "home_name": "",
    "home_address": "",
    "rooms": 3,
    "security_log": [],
    "temperature": 24,
    "light_setting": "Auto",
    "ac_enabled": True,
    "heater_enabled": True,
    "ac_status": "OFF",
    "heater_status": "OFF",
    "tv_status": "OFF",
    "smart_light_status": "OFF",
    "garage_door_status": "Closed",
    "camera_status": "ON",
    "vacuum_status": "Charging",
    "smart_lock_status": "Locked",
    "curtain_status": "Closed",
    "speaker_status": "OFF",
    "washer_status": "OFF",
    "dishwasher_status": "OFF",

    "energy_rates": {
        "AC": {"power": 1.5, "water": 0},
        "Heater": {"power": 2.0, "water": 0},
        "TV": {"power": 0.1, "water": 0},
        "Lights": {"power": 0.05, "water": 0},
        "Camera": {"power": 0.01, "water": 0},
        "Vacuum": {"power": 0.8, "water": 0},
        "Lock": {"power": 0.01, "water": 0},
        "Curtains": {"power": 0.02, "water": 0},
        "Speaker": {"power": 0.05, "water": 0},
        "Washer": {"power": 1.0, "water": 50},
        "Dishwasher": {"power": 1.2, "water": 15}
    },

    "home_lat": 30.0444,
    "home_lon": 31.2357,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# 4. تحميل البيانات المحفوظة
# ==========================================
saved_data = load_user_data()

if saved_data:
    st.session_state.user_name = saved_data.get("user_name", "")
    st.session_state.user_email = saved_data.get("user_email", "")
    st.session_state.user_phone = saved_data.get("user_phone", "")
    st.session_state.home_name = saved_data.get("home_name", "")
    st.session_state.home_address = saved_data.get("home_address", "")
    st.session_state.rooms = saved_data.get("rooms", 3)
    st.session_state.home_lat = saved_data.get("home_lat", 30.0444)
    st.session_state.home_lon = saved_data.get("home_lon", 31.2357)

    # لا نكمل البروفايل تلقائياً
    # المستخدم سيضغط Continue من صفحة Profile

# ==========================================
# 5. تعريف الصفحات
# ==========================================
page_login = st.Page(
    "views/login.py",
    title="Login",
    icon="🔐"
)

page_profile = st.Page(
    "views/profile.py",
    title="Profile",
    icon="👤"
)

page_edit_profile = st.Page(
    "views/edit_profile.py",
    title="Edit Profile",
    icon="✏️"
)

page_settings = st.Page(
    "views/settings.py",
    title="Settings",
    icon="⚙️"
)

page_home = st.Page(
    "views/home.py",
    title="Home",
    icon="🏠"
)

page_light_temp = st.Page(
    "views/lighting_temp.py",
    title="Lighting & Temp",
    icon="💡"
)

page_devices = st.Page(
    "views/devices.py",
    title="Devices",
    icon="📺"
)

page_security = st.Page(
    "views/security.py",
    title="Security",
    icon="🛡️"
)

page_rooms = st.Page(
    "views/rooms.py",
    title="Smart Rooms",
    icon="🚪"
)

page_voice = st.Page(
    "views/voice_assistant.py",
    title="Voice Assistant",
    icon="🎙️"
)

page_emergency = st.Page(
    "views/emergency_map.py",
    title="Emergency Map",
    icon="🚨"
)

page_expert = st.Page(
    "views/expert_decisions.py",
    title="Expert Decisions",
    icon="🤖"
)

page_logs = st.Page(
    "views/logs.py",
    title="Logs",
    icon="📝"
)

page_reports = st.Page(
    "views/reports.py",
    title="Reports & Analytics",
    icon="📊"
)

# ==========================================
# 6. التنقل بين الصفحات
# ==========================================
if not st.session_state.logged_in:

    pg = st.navigation(
        [page_login],
        position="sidebar"
    )

elif not st.session_state.profile_completed:

    pg = st.navigation(
        [page_profile],
        position="sidebar"
    )

else:

    pg = st.navigation(
        {
            "Main": [
                page_home,
                page_light_temp,
                page_devices,
                page_security,
                page_rooms,
                page_voice,
                page_emergency
            ],

            "System": [
                page_expert,
                page_logs,
                page_reports
            ],

            "Account": [
                page_profile,
                page_edit_profile,
                page_settings
            ],
        },
        position="sidebar",
    )

# ==========================================
# 7. زر تسجيل الخروج
# ==========================================
if st.session_state.logged_in:

    with st.sidebar:

        st.markdown("---")

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.logged_in = False
            st.session_state.profile_completed = False
            st.rerun()

# ==========================================
# 8. تشغيل الصفحة
# ==========================================
pg.run()