# from fastapi import FastAPI, HTTPException, Query, Body
# from models.employee import Employee
# from config.db import employees_collection  # Motor client
# from bson import ObjectId

# app = FastAPI()


# # Helper to convert ObjectId to str
# def serialize_employee(employee: dict) -> dict:
#     employee["_id"] = str(employee["_id"])
#     return employee


# # 1️⃣ Create Employee
# @app.post("/employees")
# async def create_employee(employee: Employee):
#     existing = await employees_collection.find_one({"employee_id": employee.employee_id})
#     if existing:
#         raise HTTPException(status_code=400, detail="Employee ID already exists")

#     result = await employees_collection.insert_one(employee.dict())
#     new_employee = await employees_collection.find_one({"_id": result.inserted_id})
#     return serialize_employee(new_employee)

# # 6️⃣ Average Salary by Department
# @app.get("/employees/avg-salary")
# async def average_salary_by_department():
#     pipeline = [
#         {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}},
#         {"$project": {"_id": 0, "department": "$_id", "avg_salary": {"$round": ["$avg_salary", 2]}}},
#     ]
#     result = []
#     async for doc in employees_collection.aggregate(pipeline):
#         result.append(doc)
#     return result

# # 7️⃣ Search Employees by Skill
# @app.get("/employees/search")
# async def search_employees_by_skill(skill: str = Query(..., description="Skill to search for")):
#     query = {"skills": {"$in": [skill]}}
#     employees_cursor = employees_collection.find(query)
    
#     employees = []
#     async for emp in employees_cursor:
#         employees.append(serialize_employee(emp))

#     return employees


# # 2️⃣ Get Employee by ID
# @app.get("/employees/{employee_id}")
# async def get_employee_by_emp_id(employee_id: str):
#     employee = await employees_collection.find_one({"employee_id": employee_id})
#     if not employee:
#         raise HTTPException(status_code=404, detail="Employee not found")
#     return serialize_employee(employee)


# # 3️⃣ Update Employee
# @app.put("/employees/{employee_id}")
# async def update_employee(employee_id: str, updates: dict = Body(...)):
#     result = await employees_collection.update_one(
#         {"employee_id": employee_id}, {"$set": updates}
#     )
#     if result.matched_count == 0:
#         raise HTTPException(status_code=404, detail="Employee not found")

#     updated_employee = await employees_collection.find_one({"employee_id": employee_id})
#     return serialize_employee(updated_employee)


# # 4️⃣ Delete Employee
# @app.delete("/employees/{employee_id}")
# async def delete_employee(employee_id: str):
#     result = await employees_collection.delete_one({"employee_id": employee_id})
#     if result.deleted_count == 0:
#         raise HTTPException(status_code=404, detail="Employee not found")
#     return {"detail": f"Employee {employee_id} deleted successfully"}


# # 5️⃣ List Employees by Department
# @app.get("/employees")
# async def list_employees_by_department(
#     department: str = Query(None, description="Department name")
# ):
#     query = {"department": department} if department else {}
#     employees = await employees_collection.find(query).sort("joining_date", -1).to_list(length=100)
#     return [serialize_employee(emp) for emp in employees]







from fastapi import FastAPI
from routes.employee_routes import router as employee_router
from routes.auth_routes import router as auth_router
from config.db import init_indexes

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    await init_indexes()   # creates the index when app starts

# include employee routes
app.include_router(employee_router, prefix="/employees", tags=["Employees"])
# include auth routes
app.include_router(auth_router, prefix="/auth", tags=["Authentication"])

