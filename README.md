[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/T3-Lab/t3-aas/blob/main/LICENSE)

# Simple-Cat-Detector

## What's This
A personal project that used to learning about API integration especially FastAPI and production. The implementation using a simple cat-detection application to facilitate development.

## Why I Made This
To delve deeper into techniques and personal understanding regarding the integration of the FastAPI API with production-scale applications.

## Project Structures
```text
myApp/
├── app/             # Main application integration
|   ├── core/          # Main application components
|   ├── dependencies/  # Application dependencies for supporting it's function
|   ├── logs/          # Application log files
|   ├── routers/       # Application routers, bringing services to user
|   ├── schemas/       # Input and object schemas
|   ├── services/      # Application main services
|   ├── static/        # Static files such as JS and CSS
|   ├── templates/     # Application HTML page templates
|   ├── main.py        # Run application 
├── artifacts/       # Additional application resources
├── tests/           # Application test files including integration test and unit test
├── pytest.ini       # Pytest configuration
└── train.py         # ML model training pipeline for cat estimator
```

## Quick Start
To start on your local device run this commands:

```bash
cd myApp

uvicorn app.main:app --reload
```

## Example
```bash
curl -X POST "http://127.0.0.1:8000/sign-up" -H "Content-Type: application/json" -d '{"username": "clara", "nickname": "coconut", "password": "12345"}'
{"message":"Welcome clara!"}

curl -X POST "http://127.0.0.1:8000/log-in" -H "Content-Type: application/json" -d '{"username": "clara", "password": "12345"}'
{"account":{"nickname":"coconut","bio":"Hi"}}

curl -X GET "http://127.0.0.1:8000/get-users"
{"users":[{"nickname":"coconut","bio":"Hi"}]}

curl -X DELETE "http://127.0.0.1:8000/delete-account" -H "Content-Type: application/json" -d '{"username": "clara", "password": "12345"}'
{"message":"Account deleted"}

curl -X GET "http://127.0.0.1:8000/get-users"
{"users":[]}
```