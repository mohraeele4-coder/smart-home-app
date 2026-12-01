import streamlit as st
import folium
from streamlit_folium import st_folium
import math

st.title("🚨 Emergency Routing Map")
st.write("Showing the fastest routes to the nearest Fire Station, Ambulance, and Hospital.")

home_lat = st.session_state.home_lat
home_lon = st.session_state.home_lon

# دالة لحساب المسافة
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

# إحداثيات محاكاة (Mock Data) قريبة من البيت
# بنعمل إزاحة بسيطة جداً عشان يظهروا على الخريطة جنب البيت
fire_lat, fire_lon = home_lat + 0.005, home_lon + 0.005
ambulance_lat, ambulance_lon = home_lat - 0.004, home_lon + 0.006
hospital_lat, hospital_lon = home_lat + 0.007, home_lon - 0.004

# حساب المسافات
dist_fire = calculate_distance(home_lat, home_lon, fire_lat, fire_lon)
dist_amb = calculate_distance(home_lat, home_lon, ambulance_lat, ambulance_lon)
dist_hosp = calculate_distance(home_lat, home_lon, hospital_lat, hospital_lon)

# إنشاء الخريطة
m = folium.Map(location=[home_lat, home_lon], zoom_start=15)

# إضافة موقع البيت
folium.Marker([home_lat, home_lon], popup="My Home (Fire Here!)", icon=folium.Icon(color="red", icon="home", prefix='fa')).add_to(m)

# إضافة المطافي والمسار
folium.Marker([fire_lat, fire_lon], popup=f"Fire Station ({dist_fire:.2f} km)", icon=folium.Icon(color="orange", icon="fire-extinguisher", prefix='fa')).add_to(m)
folium.PolyLine(locations=[[home_lat, home_lon], [fire_lat, fire_lon]], color="red", weight=4, opacity=0.8, dash_array='10').add_to(m)

# إضافة الإسعاف والمسار
folium.Marker([ambulance_lat, ambulance_lon], popup=f"Ambulance ({dist_amb:.2f} km)", icon=folium.Icon(color="green", icon="ambulance", prefix='fa')).add_to(m)
folium.PolyLine(locations=[[home_lat, home_lon], [ambulance_lat, ambulance_lon]], color="green", weight=4, opacity=0.8, dash_array='10').add_to(m)

# إضافة المستشفى والمسار
folium.Marker([hospital_lat, hospital_lon], popup=f"Hospital ({dist_hosp:.2f} km)", icon=folium.Icon(color="blue", icon="plus-square", prefix='fa')).add_to(m)
folium.PolyLine(locations=[[home_lat, home_lon], [hospital_lat, hospital_lon]], color="blue", weight=4, opacity=0.8, dash_array='10').add_to(m)

# عرض الخريطة
st_folium(m, height=500, use_container_width=True)

st.markdown("---")
st.error(f"🚒 **Fire Station** is {dist_fire:.2f} km away.")
st.success(f"🚑 **Ambulance** is {dist_amb:.2f} km away.")
st.info(f"🏥 **Hospital** is {dist_hosp:.2f} km away.")