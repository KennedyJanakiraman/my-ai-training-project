from pydantic import BaseModel,Field

class Employee(BaseModel):
    id: int
    name: str
    position: str
    salary: float

class EmployeeField(BaseModel):
    name:str = Field(min_length=3)
    age:int = Field(gt=18)

class employee_request(BaseModel):
    name:str
    age:int

class employee_response(BaseModel):
    name:str
    age:int
    message:str

