from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

@app.get('/')
def greet():
    return {"Hello and Welcome to Sheryians AI School" }

@app.get('/hello')
def greet():
    return {"This is hello page"}

#Helpher function
def load_data():
    with open("students.json", "r") as file:
        return json.load(file)

@app.get('/student')
def student():
    return load_data()

#student_id - This is our path parameter
@app.get("/student/{student_id}")
def get_id(student_id:str = Path(..., description= "The Id of the student", examples = ["S001"])):
    data = load_data()
    if student_id not in data:
        raise HTTPException(
            status_code = 404,
            detail = f"Student with ID '{student_id}' not found"
        )
    return data[student_id]

"""
? -> after this our query is present
course= Python -> this is key-value pair
"""

#Query Parameter
@app.get('/filter')
def filter_student(course:str = Query(None), description = "show only students in this course", examples= ["Python"]):
    data = load_data()

    if course is None:
        return data

    filtered = {}
    for student_id, info in data.items():
        if info["course"] == course:
            filtered[student_id] = info
    return filtered 

SORT_FIELDS = ["marks", "age", "name"] 
SORT_ORDER = ["asc", "desc"]

@app.get("/sort")  
def sort_student(
    sort_by : str = Query(None, description="Sort by marks, name, age", example =["marks"]),
    order : str = Query(None, description="asc or desc", example =["asc"])
):
    #If the given sort_by input doesnt match then,
    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code= 404,
            detail= f"Invalid sort_by '{sort_by}' Choose from {SORT_FIELDS}"
        )
    
    #If the given sort_order input doesnt match then,
    if order not in SORT_ORDER:
        raise HTTPException(
            status_code= 404,
            detail= f"Invalid order '{order}' Choose from {SORT_ORDER}"
        )

    data = load_data()
    #step-1 Turn the dictionary into a list, putting the ID inside each student
    student = []
    for student_id, info in data.items():
        info["id"] = student_id
        student.append(info)

    #step-2 Sort the list by the choosen field
    reverse = (order == "desc")
    sorted_students = sorted(student, key= lambda s: s[sort_by], reverse = reverse)   

    return sorted_students 