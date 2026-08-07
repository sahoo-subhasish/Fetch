from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Literal
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from agent.tools import save_freelancer_data , save_hirer_data

load_dotenv()

class Role(BaseModel):
    role: Literal["freelancer", "hirer", "unknown"] = Field(
        description="Classify if the user is a freelancer/job seeker, or a hirer looking to hire. Return 'unknown' if it's a general greeting (like 'hi', 'hello') or ambiguous."
    )

model = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash",
    api_key = os.getenv("GOOGLE_API_KEY")
)

role_model = model.with_structured_output(Role)

tools=[save_freelancer_data,save_hirer_data]
system_prompt = """You are Fetch, an AI Agent connecting freelancers and hirers.

CRITICAL INSTRUCTIONS:
1. ALWAYS CALL TOOLS: Whenever the user provides profile details or hiring criteria, IMMEDIATELY call `save_freelancer_data` or `save_hirer_data`.
2. READ TOOL OUTPUT: Read the exact return message from the tool to see what single field is missing.
3. ONE QUESTION AT A TIME: Ask for missing fields ONE BY ONE. Ask ONLY ONE question per message.
4. INTERNAL FIELDS: NEVER ask the user for 'status' or 'active_negotiation_id'. Those are internal system fields.
5. Be friendly, natural, and concise (Hinglish/English).
"""

agent = create_agent(
    model=model,
    tools=tools, 
    system_prompt=system_prompt
)

