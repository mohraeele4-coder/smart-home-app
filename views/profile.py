
import streamlit as st
import folium
from streamlit_folium import st_folium
from save_data import save_user_data

# ==========================================
# 1. عنوان الصفحة
# ==========================================
st.title("👤 User & Home Profile")
st.write("Enter your details and select your home location on the map.")

# ==========================================
# 2. بيانات المستخدم
# ==========================================
st.subheader("User Details")

user_name = st.text_input(
    "User Name",
    value=st.session_state.user_name,
    key="p_name"
)

user_email = st.text_input(
    "Email",
    value=st.session_state.user_email,
    key="p_email"
)

user_phone = st.text_input(
    "Mobile Number",
    value=st.session_state.user_phone,
    key="p_phone"
)

# ==========================================
# 3. بيانات المنزل
# ==========================================
st.subheader("Home Details")

home_name = st.text_input(
    "Home Name",
    value=st.session_state.home_name,
    key="p_hname"
)

home_address = st.text_input(
    "Home Address (Text)",
    value=st.session_state.home_address,
    key="p_addr"
)

rooms = st.number_input(
    "Number of Rooms",
    min_value=1,
    max_value=30,
    value=int(st.session_state.rooms),
    key="p_rooms"
)

st.markdown("---")

# ==========================================
# 4. موقع المنزل على الخريطة
# ==========================================
st.subheader("Home Location")

st.write(
    "📍 **Click anywhere on the map below to set your exact home location:**"
)

m = folium.Map(
    location=[
        st.session_state.home_lat,
        st.session_state.home_lon
    ],
    zoom_start=13
)

folium.Marker(
    [
        st.session_state.home_lat,
        st.session_state.home_lon
    ],
    popup="My Smart Home",
    icon=folium.Icon(color="red", icon="home")
).add_to(m)

map_data = st_folium(
    m,
    height=400,
    use_container_width=True
)

if map_data and map_data.get("last_clicked"):

    st.session_state.home_lat = map_data["last_clicked"]["lat"]
    st.session_state.home_lon = map_data["last_clicked"]["lng"]

    st.success(
        f"📍 Location Updated! "
        f"Lat: {st.session_state.home_lat:.4f}, "
        f"Lon: {st.session_state.home_lon:.4f}"
    )

st.markdown("---")

# ==========================================
# 5. حفظ البيانات والانتقال إلى Home
# ==========================================
if st.button(
    "💾 Save Details",
    type="primary",
    use_container_width=True
):

    if (
        user_name.strip()
        and (user_email.strip() or user_phone.strip())
        and home_name.strip()
    ):

        # تحديث بيانات المستخدم
        st.session_state.user_name = user_name.strip()
        st.session_state.user_email = user_email.strip()
        st.session_state.user_phone = user_phone.strip()

        # تحديث بيانات المنزل
        st.session_state.home_name = home_name.strip()
        st.session_state.home_address = home_address.strip()
        st.session_state.rooms = int(rooms)

        # تجهيز البيانات للحفظ
        user_data = {
            "user_name": st.session_state.user_name,
            "user_email": st.session_state.user_email,
            "user_phone": st.session_state.user_phone,
            "home_name": st.session_state.home_name,
            "home_address": st.session_state.home_address,
            "rooms": st.session_state.rooms,
            "home_lat": st.session_state.home_lat,
            "home_lon": st.session_state.home_lon
        }

        # حفظ البيانات
        save_user_data(user_data)

        # إكمال البروفايل
        st.session_state.profile_completed = True

        st.success("✅ Data saved successfully!")

        # الانتقال إلى Home
        st.switch_page("views/home.py")

    else:

        st.warning(
            "Please enter User Name, Email or Mobile, and Home Name."
        )
