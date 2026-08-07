from db.firebase_client import db

def create_freelancer(uid, data) :
    db.collection("freelancers").document(uid).set(data)

def get_freelancer(uid) :
    
    doc = db.collection("freelancers").document(uid).get()
    if doc.exists:
        return doc.to_dict()
    else :
        return None
