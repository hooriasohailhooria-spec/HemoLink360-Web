"""Donor and recipient registration screen."""

from backend.records import BLOOD_GROUPS, GENDERS, register_person


def render_registration(role, data, save_data):
    import streamlit as st

    title = role.title()
    st.subheader(title + " Registration")
    with st.form(role + "_registration_form"):
        name = st.text_input("Full name")
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        gender = st.selectbox("Gender", GENDERS)
        blood_group = st.selectbox("Blood group", BLOOD_GROUPS)
        contact = st.text_input("Contact")
        submitted = st.form_submit_button("Save " + title + " Registration")

    if submitted:
        success, message = register_person(
            role, name, age, gender, blood_group, contact, data
        )
        if success:
            save_data(data)
            st.success(message)
        else:
            st.error(message)
