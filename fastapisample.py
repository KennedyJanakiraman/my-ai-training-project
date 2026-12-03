from fastapi import FastAPI,status,Depends

from samplemodels import Employee, EmployeeField,employee_response

from routers.employeerouter import router

app = FastAPI()

#router example
app.include_router(
    router,
    prefix="/employeerouter"
)


@app.get("/")
def read_root():
    return {"message": "Hello FastAPI"}

# @app.get("/employees/{id}")
# def get_employee(id: int):
#     return {"id": id}

# @app.get("/employees")
# def get_employees(page: int = 1, size: int = 10):
#     return {"page": page, "size": size}



@app.post("/employeesfield")
def create_employeeField(emp: EmployeeField):
    return emp

@app.post("/employeesrequest",response_model=employee_response)
def create_employeeRequest():
    return {
        "name":"John",
        "age":30,
        "message":"Employee created successfully"
    }

@app.post(
  "/employeesstatus201",
  status_code=status.HTTP_201_CREATED
)
def create_status201():
    return {"msg":"Created"}

#Create a new employee
employees = []
@app.post("/employees")
def create_employee(emp: Employee):
    employees.append(emp)
    return emp

#Get all employees
@app.get("/employees")
def get_all_employees():
    return employees


#get one employee by id
@app.get("/employees/{id}")
def get_employee(id: int):
    for emp in employees:
        if emp.id == id:
            return emp
    return {"error": "Employee not found"}

#Update an employee by id
@app.put("/employees/{id}")
def update_employee(id: int, emp: Employee):
    for i in range(len(employees)):
        if employees[i].id == id:
            employees[i] = emp
            return emp
    return {"error": "Employee not found"}

#Delete an employee by id
@app.delete("/employees/{id}")  
def delete_employee(id: int):
    for i in range(len(employees)):
        if employees[i].id == id:
            del employees[i]
            return {"message": "Employee deleted successfully"}
    return {"error": "Employee not found"}

#dependency injection
def get_db():
    return "db-connection"

@app.get("/users")
def get_users(db = Depends(get_db)):
    return {
        "connection": db
    }



































































































































































































































































