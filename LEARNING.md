# Learning Journal

## Day 1

### Concepts Learned

- Why Git repositories are cloned instead of downloaded.
- Why professional projects have a dedicated workspace.
- What a Python virtual environment is.
- Why every project should have its own isolated dependencies.
- How VS Code uses the selected Python interpreter.

### Commands Learned

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
git clone
```

## Day 2

### Concepts Learned

- What is a Backend
- Client-Server Architecture
- HTTP Request and HTTP Response
- FastAPI Framework
- Uvicorn ASGI Server
- API Endpoints
- Routing
- GET Request
- Swagger Documentation
- requirements.txt and pip freeze

### Commands Learned

```powershell
pip install fastapi uvicorn
pip freeze > requirements.txt
uvicorn backend.main:app --reload