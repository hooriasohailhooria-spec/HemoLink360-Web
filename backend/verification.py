"""Educational blood-group and simulated reaction checks."""

REACTION_RESULTS = ("No Reaction", "Reaction")


def create_verification(data, donor_id, recipient_id, reaction):
    """Save a test result and report whether the demo verification succeeded."""
    donor = next((item for item in data["donors"] if item["id"] == donor_id), None)
    recipient = next(
        (item for item in data["recipients"] if item["id"] == recipient_id), None
    )

    if donor is None or recipient is None:
        return None, "Select a registered donor and recipient."
    if reaction not in REACTION_RESULTS:
        return None, "Select No Reaction or Reaction."

    result = "Verified"
    if donor["blood_group"] != recipient["blood_group"]:
        result = "Not approved: blood groups do not match"
    elif reaction == "Reaction":
        result = "Not approved: reaction"

    verification_id = "Verification-" + str(len(data["verifications"]) + 1).zfill(3)
    verification = {
        "id": verification_id,
        "donor_id": donor_id,
        "recipient_id": recipient_id,
        "donor_group": donor["blood_group"],
        "recipient_group": recipient["blood_group"],
        "reaction": reaction,
        "result": result,
        "successful": result == "Verified",
        "issued": False,
    }
    data["verifications"].append(verification)
    if verification["successful"]:
        return verification, "Demo verification successful."
    return verification, result + "."
