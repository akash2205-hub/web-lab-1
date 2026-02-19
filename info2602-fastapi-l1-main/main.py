from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
def hello_world():
    return 'Hello, World!'

### New Function
@app.get('/students')
async def get_students():
    return data
### End of new function

@app.get('/students/{id}')
async def get_student(id):
  for student in data: 
    if student['id'] == id: # Only return the student if the ID matches
      return student
    
from fastapi import FastAPI

@app.get("/stats")
async def get_stats():
    pref_counts = {}
    programme_counts = {}

    for student in data:
        # Count meal preferences
        pref = student.get("pref")
        if pref:
            pref_counts[pref] = pref_counts.get(pref, 0) + 1

        # Count programmes
        programme = student.get("programme")
        if programme:
            programme_counts[programme] = programme_counts.get(programme, 0) + 1

    return {
        "meal_preferences": pref_counts,
        "programmes": programme_counts
    }


# ADD
@app.get("/add/{a}/{b}")
async def add(a: float, b: float):
    return {"result": a + b}

# SUBTRACT
@app.get("/subtract/{a}/{b}")
async def subtract(a: float, b: float):
    return {"result": a - b}

# MULTIPLY
@app.get("/multiply/{a}/{b}")
async def multiply(a: float, b: float):
    return {"result": a * b}

# DIVIDE
@app.get("/divide/{a}/{b}")
async def divide(a: float, b: float):
    if b == 0:
        return {"error": "Division by zero is not allowed"}
    return {"result": a / b}