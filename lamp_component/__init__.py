import os
import streamlit.components.v1 as components

_COMPONENT_DIR = os.path.dirname(os.path.abspath(__file__))

_FRONTEND_DIR = os.path.join(
    _COMPONENT_DIR,
    "frontend",
    "dist"
)

lamp_component = components.declare_component(
    "nexa_smart_home_lamp",
    path=_FRONTEND_DIR
)

def show_lamp():
    return lamp_component(
        key="nexa_lamp"
    )