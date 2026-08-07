from langchain_core.tools import tool
from db.freelancers import update_freelancer, get_freelancer , Freelancer
from db.hirers import update_hirer , get_hirer , Hirer

@tool
def save_freelancer_data(uid : str, profile_data : Freelancer) :
    """Saves freelancer profile fields to Firestore and checks what required fields are still missing."""

    required_fields = ["skills", "rate", "availability", "geography_preference", "linked_in", "github", "email"]

    data_dict = profile_data.model_dump(exclude_unset=True, exclude_none=True)

    if not data_dict :
        return "No data provided to save."
    
    update_freelancer(uid, data_dict)
    current = get_freelancer(uid) or {}

    missing_fields = [field for field in required_fields if field not in current or not current[field]]

    if missing_fields:
        next_field = missing_fields[0]
        return f"Successfully saved {list(data_dict.keys())}. Next SINGLE field to ask user: '{next_field}'. Ask ONLY for '{next_field}' next."
    else:
        update_freelancer(uid, {"status": "available"})
        return "PROFILE IS 100% COMPLETE! All fields are collected."


@tool
def save_hirer_data(uid : str, profile_data : Hirer) :
    """Saves hirer profile fields to Firestore and checks what required fields are still missing."""

    required_fields = ["company", "email", "skills_needed", "budget", "timeline", "project_type"]

    data_dict = profile_data.model_dump(exclude_unset=True, exclude_none=True)

    if not data_dict :
        return "No data provided to save."
    
    update_hirer(uid, data_dict)
    current = get_hirer(uid) or {}

    missing_fields = [field for field in required_fields if field not in current or not current[field]]

    if missing_fields:
        next_field = missing_fields[0]
        return f"Successfully saved {list(data_dict.keys())}. Next SINGLE field to ask user: '{next_field}'. Ask ONLY for '{next_field}' next."
    else:
        update_hirer(uid, {"status": "searching"})
        return "HIRER REQUIREMENT COMPLETE! All fields are collected."

