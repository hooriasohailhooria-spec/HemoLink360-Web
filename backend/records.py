"""Registration and validation for donors and recipients."""

BLOOD_GROUPS = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")
GENDERS = ("Female", "Male", "Other", "Prefer not to say")


def register_person(role, name, age, gender, blood_group, contact, data):
    """Validate and save one donor or recipient; return success and a message."""
    if role not in ("donor", "recipient"):
        return False, "Choose donor or recipient registration."

    name = name.strip()
    contact = contact.strip()
    if not name or not contact:
        return False, "Name and contact are required."

    try:
        age = int(age)
    except (TypeError, ValueError):
        return False, "Age must be a whole number."

    if age < 1 or age > 120:
        return False, "Enter an age from 1 to 120."
    if gender not in GENDERS:
        return False, "Choose a valid gender option."
    if blood_group not in BLOOD_GROUPS:
        return False, "Choose a valid blood group."

    records = data[role + "s"]
    person_id = role.title() + "-" + str(len(records) + 1).zfill(3)
    person = {
        "id": person_id,
        "name": name,
        "age": age,
        "gender": gender,
        "blood_group": blood_group,
        "contact": contact,
    }
    records.append(person)
    return True, role.title() + " registered successfully."
