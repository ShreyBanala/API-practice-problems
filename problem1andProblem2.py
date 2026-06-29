from fastapi import FastAPI
import uvicorn 

app = FastAPI()

#greeting machine
@app.get("/greet/{name}" )
def greet(name:str): 
	return {"message": f"Hello , {name}!" }


#calculator problem 
@app.get ("/add")
def add (a: float , b: float) : 
	return { "Result" : f"{a+b}"} 




@app.get("/multiply")
def multiply (a:float, b:float) :
	return {"Result" : f"{a*b}"} 

#pip install "fastapi[standard]"

#pip install uvicorn 

#run code in Virtual Studio 
# command in terminal is --> "uvicorn problem1andProblem2:app --reload"

# e.g. http://127.0.0.1:8000/multiply?a=3&b=4 -- link and /add after 8000/ or /greet
# http://127.0.0.1:8000/add?a=3&b=4
#  http://127.0.0.1:8000/greet/sarah