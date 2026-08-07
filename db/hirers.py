from db.firebase_client import db
from typing import List, Optional, Literal
from pydantic import BaseModel, Field

class Hirer(BaseModel) :
    name : Optional[str] = Field(None, description="The name of the hirer or company contact")
    email : Optional[str] = Field(None, description="The email address of the hirer")
    company : Optional[str] = Field(None, description="The company name")
    skills_needed : Optional[List[str]] = Field(None, description="The required skills for the job")
    budget : Optional[str] = Field(None, description="The budget for the project")
    timeline : Optional[str] = Field(None, description="Project timeline e.g. 'ASAP', '2 weeks'")
    project_type : Optional[Literal["hourly", "fixed_rate"]] = Field(None, description="Project type: hourly or fixed_rate")
    status : Optional[Literal["searching", "negotiating", "closed"]] = Field("searching", description="INTERNAL SYSTEM FIELD - DO NOT ASK USER FOR THIS")
    active_negotiation_id : Optional[str] = Field(None, description="INTERNAL SYSTEM FIELD - DO NOT ASK USER FOR THIS")
    

def create_hirer(uid, data):
    db.collection("hirers").document(uid).set(data)

def get_hirer(uid):
    doc = db.collection("hirers").document(uid).get()
    if doc.exists:
        return doc.to_dict()
    else:
        return None

def update_hirer(uid: str, data: dict):
    db.collection("hirers").document(uid).set(data, merge=True)