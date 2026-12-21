# Python Modules, Custom Packages and Five FastAPI Backend Applications

## 1. Project Overview

This project demonstrates Python modules, custom packages, third-party libraries, virtual environments and backend API communication.

We create a reusable Calculator package containing addition, subtraction and multiplication functionalities.

The Calculator package is reused across five independent FastAPI backend applications.

Each backend application maintains its own virtual environment and individual `requirements.txt` file.

We also develop a separate Python client using the Requests library to communicate with all five backend applications.

## 2. Technologies Used

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Requests
- Git and GitHub

## 3. Project Structure

```text
calculator_project/
│
├── calculator/
│   ├── __init__.py
│   ├── addition.py
│   ├── subtraction.py
│   └── multiplication.py
│
├── app1/
│   ├── .venv/
│   ├── main.py
│   └── requirements.txt
│
├── app2/
│   ├── .venv/
│   ├── main.py
│   └── requirements.txt
│
├── app3/
│   ├── .venv/
│   ├── main.py
│   └── requirements.txt
│
├── app4/
│   ├── .venv/
│   ├── main.py
│   └── requirements.txt
│
├── app5/
│   ├── .venv/
│   ├── main.py
│   └── requirements.txt
│
├── client.py
├── .venv/
├── .gitignore
└── README.md
```

**Note:** Virtual environment folders are excluded from GitHub. Each application has its own dependency file. The root `.venv` is used to execute the client application.

## 4. Project Features

### 4.1 Custom Calculator Package

Created a reusable Python package named `calculator`.

It contains three modules:

- `addition.py` – Addition functionality.
- `subtraction.py` – Subtraction functionality.
- `multiplication.py` – Multiplication functionality.

The package can be imported into multiple Python applications, avoiding duplicate code.

### 4.2 Five Independent FastAPI Applications

Developed five independent backend applications using FastAPI.

| Application | Port |
|---|---:|
| App 1 | 8001 |
| App 2 | 8002 |
| App 3 | 8003 |
| App 4 | 8004 |
| App 5 | 8005 |

Each application provides API endpoints and can reuse the shared Calculator package.

### 4.3 Individual Virtual Environments

Each backend application maintains its own virtual environment and dependency file.

- `app1/requirements.txt`
- `app2/requirements.txt`
- `app3/requirements.txt`
- `app4/requirements.txt`
- `app5/requirements.txt`

This provides dependency isolation between applications.

### 4.4 API Communication Using Requests

Created a separate `client.py` application using the Requests library.

The client communicates with all five FastAPI applications.

It demonstrates:

- HTTP GET requests.
- HTTP POST requests.
- Sending JSON payloads.
- Receiving API responses.
- Checking HTTP status codes.

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
cd calculator_project
```

### Step 2: Create virtual environments

Create a separate virtual environment for each backend application.

```powershell
py -m venv app1/.venv
py -m venv app2/.venv
py -m venv app3/.venv
py -m venv app4/.venv
py -m venv app5/.venv
```

### Step 3: Install individual application dependencies

Install dependencies into their respective virtual environments.

**App 1:**

```powershell
.\app1\.venv\Scripts\python.exe -m pip install -r .\app1\requirements.txt
```

**App 2:**

```powershell
.\app2\.venv\Scripts\python.exe -m pip install -r .\app2\requirements.txt
```

**App 3:**

```powershell
.\app3\.venv\Scripts\python.exe -m pip install -r .\app3\requirements.txt
```

**App 4:**

```powershell
.\app4\.venv\Scripts\python.exe -m pip install -r .\app4\requirements.txt
```

**App 5:**

```powershell
.\app5\.venv\Scripts\python.exe -m pip install -r .\app5\requirements.txt
```

## 6. Running the Backend Applications

Run the following commands from the project root directory. Open a separate terminal for each application.

### App 1

```powershell
.\app1\.venv\Scripts\python.exe -m uvicorn app1.main:app --reload --port 8001
```

### App 2

```powershell
.\app2\.venv\Scripts\python.exe -m uvicorn app2.main:app --reload --port 8002
```

### App 3

```powershell
.\app3\.venv\Scripts\python.exe -m uvicorn app3.main:app --reload --port 8003
```

### App 4

```powershell
.\app4\.venv\Scripts\python.exe -m uvicorn app4.main:app --reload --port 8004
```

### App 5

```powershell
.\app5\.venv\Scripts\python.exe -m uvicorn app5.main:app --reload --port 8005
```

## 7. Swagger API Documentation

Each FastAPI application provides interactive API documentation through Swagger UI.

| Application | Swagger URL |
|---|---|
| App 1 | http://127.0.0.1:8001/docs |
| App 2 | http://127.0.0.1:8002/docs |
| App 3 | http://127.0.0.1:8003/docs |
| App 4 | http://127.0.0.1:8004/docs |
| App 5 | http://127.0.0.1:8005/docs |

## 8. Running the Client Application

The client application uses the Requests library to communicate with all five backend applications.

We use the root virtual environment for the client.

### Step 1: Create the root virtual environment

```powershell
py -m venv .venv
```

Skip this step if the root virtual environment already exists.

### Step 2: Activate the root virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Requests

```powershell
python -m pip install requests
```

### Step 4: Run the client

Make sure all five backend applications are running.

```powershell
python client.py
```

The client sends HTTP requests to all five applications and displays their responses.

## 9. Learning Outcomes

Through this project, we demonstrate:

- Understanding Python modules and packages.
- Creating custom reusable Python packages.
- Importing functions from custom modules.
- Understanding third-party Python libraries.
- Installing packages using pip.
- Managing multiple virtual environments.
- Managing application-specific dependencies using requirements files.
- Building backend APIs using FastAPI.
- Validating request data using Pydantic.
- Communicating with multiple backend applications using Requests.
- Understanding HTTP methods and status codes.
- Reusing common functionality across multiple applications.

## 10. Conclusion

This project demonstrates how Python modules, custom packages and third-party libraries help developers create reusable and maintainable applications.

By building five independent FastAPI applications and communicating with them through a separate Requests client, we gain practical experience with backend development, package management, virtual environments and API communication.