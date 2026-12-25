"""HemoLink Streamlit entry point."""

import os
from pathlib import Path

import streamlit as st

from backend.storage import load_local_data, load_sample_data, save_local_data
from frontend.dashboard import render_dashboard
from frontend.laboratory import render_laboratory
from frontend.registration import render_registration


def _load_styles():
    stylesheet = Path(__file__).resolve().parent / "assets" / "styles.css"
    with open(stylesheet, "r", encoding="utf-8") as css_file:
        st.markdown("<style>" + css_file.read() + "</style>", unsafe_allow_html=True)


def _get_data():
    mode = os.environ.get("HEMOLINK_STORAGE_MODE", "session").strip().lower()
    if mode == "local":
        if "local_data_loaded" not in st.session_state:
            st.session_state.local_data = load_local_data()
            st.session_state.local_data_loaded = True
        return st.session_state.local_data, save_local_data
    if mode != "session":
        raise ValueError("HEMOLINK_STORAGE_MODE must be 'session' or 'local'.")
    if "demo_data" not in st.session_state:
        st.session_state.demo_data = load_sample_data()
    return st.session_state.demo_data, lambda data: None


def main():
    st.set_page_config(page_title="HemoLink 360", page_icon="🩸", layout="wide")
    _load_styles()
    st.markdown(
        '<div class="hero"><h1>HEMOLINK 360</h1>'
        "<p>Smart Blood Bank Management System</p></div>",
        unsafe_allow_html=True,
    )

    try:
        data, save_data = _get_data()
    except (OSError, ValueError) as error:
        st.error("Unable to load HemoLink data: " + str(error))
        st.stop()

    mode = os.environ.get("HEMOLINK_STORAGE_MODE", "session").strip().lower()
    st.caption(
        "Storage: "
        + ("local demo file" if mode == "local" else "this browser session only")
    )
    page = st.radio(
        "Application section",
        ("Dashboard", "Donor Registration", "Recipient Registration", "Laboratory", "Records"),
        horizontal=True,
        label_visibility="collapsed",
    )

    if page == "Dashboard":
        render_dashboard(data)
    elif page == "Donor Registration":
        render_registration("donor", data, save_data)
    elif page == "Recipient Registration":
        render_registration("recipient", data, save_data)
    elif page == "Laboratory":
        render_laboratory(data, save_data)
    else:
        st.subheader("Management Records")
        st.write("Registered donors:", len(data["donors"]))
        st.dataframe(data["donors"], width="stretch")
        st.write("Registered recipients:", len(data["recipients"]))
        st.dataframe(data["recipients"], width="stretch")
        st.write("Verification and issuance history")
        st.dataframe(data["verifications"], width="stretch")
        st.dataframe(data["issuances"], width="stretch")

    st.markdown(
        '<div class="app-footer">Educational simulation only — not for clinical use.</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
