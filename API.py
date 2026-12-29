
from fastapi import FastAPI #imports the Fastapi framework to create our APi
import requests

app = FastAPI() #creates API application

# GET request
@app.get("/posts") #defines a GET endpoint
def get_posts(): #function executed when someone accesses this endpoint

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )

    return response.json()


# POST request
@app.post("/posts")
def create_post():

    data = {
        "title": "Learning FastAPI",
        "body": "This is my first POST request",
        "userId": 1
    }

    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts",
        json=data
    )

    return response.json()
