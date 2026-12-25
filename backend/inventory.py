"""Stock checks and blood issuance for the educational simulation."""


def issue_units(data, verification_id, units=1):
    """Issue units for one successful verification without duplicate deductions."""
    try:
        units = int(units)
    except (TypeError, ValueError):
        return False, "Units must be a whole number."

    if units < 1:
        return False, "Issue at least one unit."

    verification = next(
        (item for item in data["verifications"] if item["id"] == verification_id),
        None,
    )
    if verification is None:
        return False, "Verification record was not found."
    if not verification["successful"]:
        return False, "Blood can only be issued after successful verification."
    if verification["issued"]:
        return False, "This verification has already been issued."

    group = verification["recipient_group"]
    available = data["inventory"].get(group, 0)
    if available < units:
        return False, "Out of stock: only " + str(available) + " unit(s) available."

    data["inventory"][group] = available - units
    verification["issued"] = True
    data["issuances"].append({
        "verification_id": verification_id,
        "donor_id": verification["donor_id"],
        "recipient_id": verification["recipient_id"],
        "blood_group": group,
        "units": units,
    })
    return True, str(units) + " unit(s) issued successfully."
