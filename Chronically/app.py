import streamlit as st

st.set_page_config(
    page_title="Chronically",
    page_icon="💙"
)

st.title("💙 Chronically")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Emergency Card"
    ]
)

if page == "Dashboard":
    st.header("Dashboard")

    st.write(
        "Welcome to Chronically."
    )

if page == "Emergency Card":
    st.header("Emergency Card")

    name = st.text_input("Name")

    emergency_contact = st.text_input(
        "Emergency Contact"
    )

    st.markdown("---")

    st.subheader("Preview")

    st.write(name)

    st.write(emergency_contact)