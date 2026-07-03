from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# Temporary Employee Storage
employees = []


@app.get("/")
def login_page(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )


@app.post("/login")
def login(
    username: str = Form(...),
    password: str = Form(...)
):
    if username == "admin" and password == "admin123":
        return RedirectResponse("/dashboard", status_code=303)

    return {"message": "Invalid Username or Password"}


@app.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request}
    )


@app.get("/add-emp")
def add_employee_page(request: Request):
    return templates.TemplateResponse(
        "add_employee.html",
        {"request": request}
    )


@app.post("/add-emp")
def save_employee(
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...),
    mobile: str = Form(...),
    gender: str = Form(...),
    dob: str = Form(...),
    department: str = Form(...),
    salary: str = Form(...),
    joining_date: str = Form(...)
):

    employees.append({
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "mobile": mobile,
        "gender": gender,
        "dob": dob,
        "department": department,
        "salary": salary,
        "joining_date": joining_date
    })

    return RedirectResponse(
        url="/employees",
        status_code=303
    )