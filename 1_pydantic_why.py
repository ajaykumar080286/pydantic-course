from pydantic import BaseModel, EmailStr, AnyUrl, Field,AnyUrl
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, description="Name of the patient")]
    age: Annotated[int, Field(gt=0, lt=120, description="Age of the patient")]
    email: EmailStr
    linkedin_url: AnyUrl
    weight: Annotated[float, Field(gt=0, description="Weight of the patient")]
    married: Annotated[bool, Field(default=False)]
    allergy: Optional[List[str]]=Field(default=None,max_length=5,description="List of allergies")
    contact: Dict[str,str]


patient_info={"name":"ajay","age":34,"weight":70.5,"email":"ajay@gmail.com","linkedin_url":"https://www.linkedin.com/in/ajay","contact":{"email":"ajay@gmail.com"}}
patient=Patient(**patient_info)

def insert_patient_data(patient:Patient):
    print(f"Name: {patient.name}, Age:{patient.age}, Email: {patient.email}, LinkedIn: {patient.linkedin_url}, Weight:{patient.weight}, Married:{patient.married}, Allergies:{patient.allergy}, Contact:{patient.contact}")


def update_patient_data(patient:Patient):
    print(f"Name: {patient.name}, Age:{patient.age}, Email: {patient.email}, LinkedIn: {patient.linkedin_url}, Weight:{patient.weight}, Married:{patient.married}, Allergies:{patient.allergy}, Contact:{patient.contact}")

update_patient_data(patient)