from fastapi import FastAPI,HTTPException
from models import Student
import json

app = FastAPI()

with open("students.json","r") as f:
    students = json.load(f)

next_id = 0

@app.get("/get_students/{std_id}")
async def getStudent(std_id: int):

    if not students:
        raise HTTPException(status_code=404,detail="No student in the db !!!")
    
    for d in students:

        if std_id == d['id']:
            return d
    
    raise HTTPException(status_code=404,detail="Student does not exits")


@app.get("/get_all_students")
async def getAllStudents():

    if students:

        stud = []

        for d in students:
            stud.append(d['name'])
        
        return {"Message":"All students","Students":stud}
    else:
        raise HTTPException(status_code=404, detail="No Student Found")


@app.post("/add_student")
async def add_student(student:Student):

    global next_id
    if student:
        d = {}

        d['id'] = next_id

        d['name'] = student.name

        d['branch'] = student.branch

        students.append(d)
        next_id+=1

        with open("students.json","w") as f:
            json.dump(students,f)

        return {"message":"Student Created"}
    else:
        raise HTTPException(status_code=400,detail="Bad Request")
    
@app.put("/update_student/{std_id}")
async def updateStudent(std_id: int,student: Student):

    if not students:
        raise HTTPException(status_code=404,detail="No student exists in db !!!")
    
    for d in students:
        if d['id']==std_id:
            d['name'] = student.name
            d['branch'] = student.branch

            with open("students.json","w") as f:
                json.dump(students,f)
            return {"Message":"Student Detail Updated"}
    raise HTTPException(status_code=404, detail="Student Not Found !!!")

@app.delete("/delete_student/{std_id}")
async def deleteStudent(std_id: int):
    if not students:
        raise HTTPException(status_code="404",detail="No Student exists in db !!!")
    for i,d in enumerate(students):
        if d['id']==std_id:
            students.pop(i)

            with open("students.json","w") as f:
                json.dump(students,f)
            return {"message":"Student Deleted Successfully !!!"}
    
    raise HTTPException(status_code=404,detail="Student not found")
