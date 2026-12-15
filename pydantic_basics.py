"""
Pydantic Fundaments

STEP 1 - The Problem
A normal dictionary accepts ANYTHING. Nobody checks the data.
"""
# {
#     age : 
#     "marks" :  150,
#     "email" : "not-an-email"
# }
# print(bad_student)


"""
Step 2 - Basemodel + Type Hints
we describe a student ONCE. Python checks every student against it.
"""
from pydantic import BaseModel, Field, EmailStr, field_validator
class SimpleStudent(BaseModel):
    name : str
    age : int
    marks : int
s = SimpleStudent(name="Arav Sharma", age = 21, marks = 80)
#print(s.name, s.age, s.marks)    


"""
Step 3 - Field() Rules
gt = greater than                 lt = less than
ge = greater or equal             le = less or equal
"""
class RuleStudent(BaseModel):
    name : str = Field(..., min_length=2, max_length=50)  #(..., its necessary or error will come)
    age : int = Field(...,gt = 0, lt = 100)
    marks : int = Field(...,gt = 0, le = 100)
    course : str = "Python"     #if not given then by default Python
    phone : str | None = None

s = RuleStudent(name ="Rohan Verma", age = 21, marks = 77)
# print(s.name)
# print(s.age)

"""
Step 4 - Email str
checks the text really looks like an email
"""
class EmailStudent(BaseModel):
    name : str
    email : EmailStr

s = EmailStudent(name = "kabir singh", email= "kabirsingh@gmail.com")
print(s.email)

"""
Step 5 - Final student Model
1. field_validator -> our OWN custom rule.
"""
class Student(BaseModel):
    id : str = Field(..., examples = ["S001"])
    name : str= Field(..., min_length=2, max_length = 50)
    age : int = Field(..., gt = 0, le = 100)
    course : str = Field(..., max_length=50)
    marks : int = Field(...,ge=0, le=100)
    email : EmailStr

    #Custom rule: Name must contain only letters and spaces
    @field_validator("name")
    @classmethod
    def check_name(cls, value): #value = name
        if not value.replace(" ","").isalpha
