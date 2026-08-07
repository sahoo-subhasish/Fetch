from db.firebase_client import db
from typing import List, Optional, Literal
from pydantic import BaseModel, Field

class Rate(BaseModel) :
    amount : Optional[float] = Field(None, description="The numeric amount charged for the service.")
    unit : Optional[Literal["hr", "day", "project"]] = Field("hr", description="Unit: hr, day, or project")
    currency : Optional[str] = Field("USD", description="Currency of the amount")

class Availibility(BaseModel) : 
    hours_per_week : Optional[int] = Field(None, description="The number of hours available to work per week")
    days : Optional[List[str]] = Field(None, description="Days of week available")

class Freelancer(BaseModel) :
    name : Optional[str] = Field(None, description="The name of the freelancer")
    email : Optional[str] = Field(None, description="The email address of the freelancer")
    linked_in : Optional[str] = Field(None, description="The linked in url of the freelancer")
    github : Optional[str] = Field(None, description="The github url of the freelancer")
    skills : Optional[List[str]] = Field(None, description="The technical skills of the freelancer")
    rate : Optional[Rate] = Field(None, description="Rate details")
    min_project_budget : Optional[str] = Field(None, description="Minimum project budget acceptable")
    availability : Optional[Availibility] = Field(None, description="Weekly availability details")
    geography_preference : Optional[str] = Field(None, description="Geography/timezone preference")
    status : Optional[Literal["available", "in_negotiation", "on_project"]] = Field("available", description="INTERNAL SYSTEM FIELD - DO NOT ASK USER FOR THIS")
    active_negotiation_id : Optional[str] = Field(None, description="INTERNAL SYSTEM FIELD - DO NOT ASK USER FOR THIS")
    

def create_freelancer(uid, data) :
    db.collection("freelancers").document(uid).set(data)

def get_freelancer(uid : str) :
    
    doc = db.collection("freelancers").document(uid).get()
    if doc.exists:
        return doc.to_dict()
    else :
        return None

def update_freelancer(uid: str, data: dict):
    
    db.collection("freelancers").document(uid).set(data, merge=True)