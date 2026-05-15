# IDG2001 Cloud Technologies - Assignment 1

## Group members
* Emil Voldengen Larsen (10065)
* Adrian David Fonseca Malvik (10102)
* Arbresha Mehmeti (10075)

## About
A REST API for looking up Olympic Games data, built with FastAPI and SQLite.

## How to run
From the project root, install dependencies and start the server:
```bash
# from the project root
pip install -r requirements.txt
uvicorn main:app --reload
```

The API will be available at: http://localhost:8000  
Interactive documentation at: http://localhost:8000/docs  
Render URL: https://assignment-1-idg2001.onrender.com/docs

## How to test
From the project root, install dev dependencies and run the test tools:
```bash
# from the project root
pip install -r requirements-dev.txt
pytest
mypy .
flake8 .
```
