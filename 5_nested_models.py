from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pin:str

class Patient(BaseModel):
    name: str
    gender:str
    age: int
    address:Address



address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}
address=Address(**address_dict)

patient_dict = {'name':'nitish', 'gender':'male', 'age': 30, 'address': address_dict}
patient=Patient(**patient_dict)

#temp=patient.model_dump()
temp=patient.model_dump_json()

print(temp)