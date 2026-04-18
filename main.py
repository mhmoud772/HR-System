from fastapi import FastAPI, Request, Depends, Form, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import func
import models
from database import engine, get_db
from datetime import datetime

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="HR System", description="Arabic HR System built with FastAPI")
templates = Jinja2Templates(directory="templates")

def log_activity(db: Session, text: str, icon: str):
    new_activity = models.Activity(
        text=text,
        icon=icon,
        timestamp=datetime.now().strftime("%I:%M %p - %Y-%m-%d")
    )
    db.add(new_activity)
    db.commit()

# Health check API
@app.get("/health")
def health_check():
    return {"status": "ok"}

# Employee count API
@app.get("/count")
def get_employee_count(db: Session = Depends(get_db)):
    count = db.query(func.count(models.Employee.id)).scalar()
    return {"count": count}

@app.get("/stats")
def get_system_stats(db: Session = Depends(get_db)):
    employee_count = db.query(func.count(models.Employee.id)).scalar()
    attendance_today = db.query(func.count(models.Attendance.id)).filter(
        models.Attendance.date == datetime.now().strftime("%Y-%m-%d")
    ).scalar()
    return {
        "employee_count": employee_count,
        "attendance_today": attendance_today,
        "status": "active"
    }

@app.get("/logs")
def get_system_logs(db: Session = Depends(get_db)):
    activities = db.query(models.Activity).order_by(models.Activity.id.desc()).limit(10).all()
    logs_data = []
    for a in activities:
        logs_data.append({
            "timestamp": a.timestamp,
            "level": "INFO",
            "message": a.text
        })
    return {"logs": logs_data}

@app.post("/action")
async def system_action(request: Request):
    data = await request.json()
    action_type = data.get("action")
    if action_type == "restart":
        return {"status": "success", "message": "تم إعادة التشغيل بنجاح (محاكاة)"}
    elif action_type == "stop":
        return {"status": "success", "message": "تم إيقاف الخدمة بنجاح (محاكاة)"}
    raise HTTPException(status_code=400, detail="إجراء غير مدعوم")

# Pages
@app.get("/")
def dashboard(request: Request, db: Session = Depends(get_db)):
    employee_count = db.query(func.count(models.Employee.id)).scalar()
    activities = db.query(models.Activity).order_by(models.Activity.id.desc()).limit(5).all()
    
    # Calculate some dynamic numbers for the chart area
    attendance_today = db.query(func.count(models.Attendance.id)).filter(
        models.Attendance.date == datetime.now().strftime("%Y-%m-%d")
    ).scalar()
    
    active_percentage = 0
    if employee_count > 0:
        active_percentage = int((attendance_today / employee_count) * 100)
        
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "employee_count": employee_count,
        "activities": activities,
        "attendance_today": attendance_today,
        "active_percentage": active_percentage
    })

@app.get("/employees")
def employees_page(request: Request, db: Session = Depends(get_db)):
    employees = db.query(models.Employee).all()
    return templates.TemplateResponse("employees.html", {"request": request, "employees": employees})

@app.get("/attendance")
def attendance_page(request: Request, db: Session = Depends(get_db)):
    today = datetime.now().strftime("%Y-%m-%d")
    logs = db.query(models.Attendance).order_by(models.Attendance.id.desc()).limit(10).all()
    
    # Check if checked in today
    existing = db.query(models.Attendance).filter(
        models.Attendance.date == today,
        models.Attendance.check_out_time == None
    ).first()
    
    is_checked_in = existing is not None
    check_in_time = existing.check_in_time if existing else None
    
    # Calculate attendance days this month
    current_month = datetime.now().strftime("%Y-%m")
    attendance_days = db.query(func.count(models.Attendance.id)).filter(
        models.Attendance.date.startswith(current_month)
    ).scalar()
    
    return templates.TemplateResponse("attendance.html", {
        "request": request, 
        "logs": logs, 
        "today": today,
        "is_checked_in": is_checked_in,
        "check_in_time": check_in_time,
        "attendance_days": attendance_days
    })

# Employee API endpoints
@app.post("/api/employees")
def add_employee(
    full_name: str = Form(...),
    job_title: str = Form(...),
    department: str = Form(...),
    salary: int = Form(...),
    db: Session = Depends(get_db)
):
    new_employee = models.Employee(
        full_name=full_name,
        job_title=job_title,
        department=department,
        salary=salary
    )
    db.add(new_employee)
    log_activity(db, f"تمت إضافة {full_name} إلى قسم {department}", "person_add")
    db.commit()
    return {"status": "success", "employee_id": new_employee.id}

@app.delete("/api/employees/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    name = emp.full_name
    db.delete(emp)
    log_activity(db, f"تم حذف الموظف {name}", "person_remove")
    db.commit()
    return {"status": "success"}

# Attendance API endpoints
@app.post("/api/attendance/check_in")
def check_in(db: Session = Depends(get_db)):
    today = datetime.now().strftime("%Y-%m-%d")
    now_time = datetime.now().strftime("%I:%M %p")
    
    # Check if already checked in
    existing = db.query(models.Attendance).filter(
        models.Attendance.date == today,
        models.Attendance.check_out_time == None
    ).first()
    
    if existing:
        return {"status": "already_checked_in"}
        
    new_log = models.Attendance(
        date=today,
        check_in_time=now_time,
        status="حاضر الآن"
    )
    db.add(new_log)
    log_activity(db, f"تم تسجيل حضور في {now_time}", "login")
    db.commit()
    return {"status": "success"}

@app.post("/api/attendance/check_out")
def check_out(db: Session = Depends(get_db)):
    today = datetime.now().strftime("%Y-%m-%d")
    now_time = datetime.now().strftime("%I:%M %p")
    
    existing = db.query(models.Attendance).filter(
        models.Attendance.date == today,
        models.Attendance.check_out_time == None
    ).first()
    
    if not existing:
        return {"status": "no_check_in_found"}
        
    existing.check_out_time = now_time
    existing.status = "مكتمل"
    log_activity(db, f"تم تسجيل انصراف في {now_time}", "logout")
    db.commit()
    return {"status": "success"}
