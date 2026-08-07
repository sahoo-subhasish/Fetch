from db.firebase_client import db

def create_negotiation(nego_id, data) :
    db.collection("negotiations").document(nego_id).set(data)


def get_negotiation(nego_id) :
    doc = db.collection("negotiations").document(nego_id).get()
    if doc.exists:
        return doc.to_dict()
    else:
        return None
