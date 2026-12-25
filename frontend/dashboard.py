"""Inventory dashboard screen."""


def render_dashboard(data):
    import streamlit as st

    st.subheader("Blood Stock Inventory")
    groups = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")
    columns = st.columns(4)
    for index, group in enumerate(groups):
        units = data["inventory"][group]
        if units == 0:
            status = "Out of Stock"
            color = "stock-empty"
        elif units <= 3:
            status = "Low Stock"
            color = "stock-low"
        else:
            status = "Available"
            color = "stock-ready"
        columns[index % 4].markdown(
            '<div class="stock-card '
            + color
            + '"><div class="blood-group">'
            + group
            + '</div><div class="blood-units">'
            + str(units)
            + ' units</div><div>'
            + status
            + "</div></div>",
            unsafe_allow_html=True,
        )

    st.info(
        "Total available stock: "
        + str(sum(data["inventory"].values()))
        + " units"
    )
    st.caption(
        "Educational simulation only — not for clinical use. "
        "Blood-group matching here does not represent real-world compatibility."
    )
