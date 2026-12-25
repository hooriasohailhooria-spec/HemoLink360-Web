"""Verification and blood-issuance screen."""

from backend.inventory import issue_units
from backend.verification import REACTION_RESULTS, create_verification


def _person_options(people):
    return {
        item["id"]: item["name"]
        + " | "
        + item["id"]
        + " | "
        + item["blood_group"]
        for item in people
    }


def render_laboratory(data, save_data):
    import streamlit as st

    st.subheader("Laboratory Verification")
    donors = _person_options(data["donors"])
    recipients = _person_options(data["recipients"])
    if not donors or not recipients:
        st.info("Register at least one donor and one recipient to begin.")
    else:
        with st.form("verification_form"):
            donor_id = st.selectbox(
                "Select donor", list(donors), format_func=lambda key: donors[key]
            )
            recipient_id = st.selectbox(
                "Select recipient",
                list(recipients),
                format_func=lambda key: recipients[key],
            )
            reaction = st.radio("Simulated reaction result", REACTION_RESULTS)
            verified = st.form_submit_button("Generate Verification Report")
        if verified:
            record, message = create_verification(
                data, donor_id, recipient_id, reaction
            )
            if record is not None:
                save_data(data)
            if record is not None and record["successful"]:
                st.success(message)
            else:
                st.error(message)

    st.markdown("#### Issue blood")
    eligible = [
        item for item in data["verifications"]
        if item["successful"] and not item["issued"]
    ]
    if not eligible:
        st.info("No successful, unissued verification is available.")
    else:
        verification_options = {
            item["id"]: item["id"]
            + " | "
            + item["recipient_group"]
            + " | "
            + item["result"]
            for item in eligible
        }
        with st.form("issuance_form"):
            verification_id = st.selectbox(
                "Successful verification",
                list(verification_options),
                format_func=lambda key: verification_options[key],
            )
            units = st.number_input("Units to issue", min_value=1, step=1)
            issued = st.form_submit_button("Issue Units")
        if issued:
            success, message = issue_units(data, verification_id, units)
            if success:
                save_data(data)
                st.success(message)
            else:
                st.error(message)

    if data["verifications"]:
        st.markdown("#### Verification history")
        st.dataframe(data["verifications"], width="stretch")
    st.caption("Educational simulation only — not for clinical use.")
