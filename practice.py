from pydantic import BaseModel
class Patient(BaseModel):
    name:str
    age:int
def insert_pateint(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")



patient_info={"name":"Ayan","age":21}
patient1=Patient(**patient_info)
insert_pateint(patient1)
