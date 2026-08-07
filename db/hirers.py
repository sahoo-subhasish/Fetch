from db.firebase_client import db

def create_hirer(uid, data):
    db.collection("hirers").document(uid).set(data)

def get_hirer(uid):
    doc = db.collection("hirers").document(uid).get()
    if doc.exists:
        return doc.to_dict()
    else:
        return None