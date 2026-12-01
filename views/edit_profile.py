import streamlit as st
from save_data import save_user_data

st.title("✏️ Edit Profile")
st.write("Update your personal and home details here.")

# --- بيانات المستخدم ---
st.subheader("User Details")
edit_name = st.text_input("User Name", value=st.session_state.user_name, key="edit_name")
edit_email = st.text_input("Email", value=st.session_state.user_email, key="edit_email")
edit_phone = st.text_input("Mobile Number", value=st.session_state.user_phone, key="edit_phone")

st.markdown("---")

# --- بيانات المنزل ---
st.subheader("Home Details")
edit_home_name = st.text_input("Home Name", value=st.session_state.home_name, key="edit_home_name")
edit_home_address = st.text_input("Home Address", value=st.session_state.home_address, key="edit_home_address")
edit_rooms = st.number_input("Number of Rooms", min_value=1, max_value=30, value=int(st.session_state.rooms), key="edit_rooms")

# عرض الإحداثيات الحالية (من غير خريطة عشان نسهل التعديل)
st.info(f"📍 Current Location: Lat {st.session_state.home_lat:.4f}, Lon {st.session_state.home_lon:.4f}")
st.caption("To change your location, you can go to the 'Profile' page and click on the map.")

st.markdown("---")

if st.button("💾 Update Details", type="primary"):
    if edit_name.strip() and (edit_email.strip() or edit_phone.strip()) and edit_home_name.strip():
        st.session_state.user_name = edit_name.strip()
        st.session_state.user_email = edit_email.strip()
        st.session_state.user_phone = edit_phone.strip()
        st.session_state.home_name = edit_home_name.strip()
        st.session_state.home_address = edit_home_address.strip()
        st.session_state.rooms = int(edit_rooms)
        
        # حفظ التعديلات في الملف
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
        save_user_data(user_data)
        st.success("✅ Profile updated successfully!")
        st.rerun()
    else:
        st.warning("Please fill all required fields.")