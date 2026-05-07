from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

DB_NAME = "hospital.db"

# -------------------------
# Pydantic Model
# -------------------------
class Appointment(BaseModel):
    Gender: str
    Age: int
    Neighbourhood: str
    Scholarship: int
    Hypertension: int
    Diabetes: int
    Alcoholism: int
    Handicap: int
    SMS_received: int
    No_show: str

# -------------------------
# Create Table
# -------------------------
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Gender TEXT,
        Age INTEGER,
        Neighbourhood TEXT,
        Scholarship INTEGER,
        Hypertension INTEGER,
        Diabetes INTEGER,
        Alcoholism INTEGER,
        Handicap INTEGER,
        SMS_received INTEGER,
        No_show TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()

# -------------------------
# Add Data
# -------------------------
@app.post("/add/")
def add_data(data: Appointment):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO appointments
    (Gender, Age, Neighbourhood, Scholarship, Hypertension, Diabetes, Alcoholism, Handicap, SMS_received, No_show)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.Gender,
        data.Age,
        data.Neighbourhood,
        data.Scholarship,
        data.Hypertension,
        data.Diabetes,
        data.Alcoholism,
        data.Handicap,
        data.SMS_received,
        data.No_show
    ))

    conn.commit()
    conn.close()

    return {"message": "Data inserted successfully"}

# -------------------------
# Get All Data
# -------------------------
@app.get("/appointments/")
def get_all():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appointments")
    rows = cursor.fetchall()

    conn.close()

    return rows

# -------------------------
# No Show Data
# -------------------------
@app.get("/no_show/")
def get_no_show():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM appointments WHERE No_show='Yes'")
    rows = cursor.fetchall()

    conn.close()

    return rows

# -------------------------
# No Show Rate
# -------------------------
@app.get("/no_show_rate/")
def no_show_rate():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM appointments")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments WHERE No_show='Yes'")
    no_show = cursor.fetchone()[0]

    conn.close()

    return {
        "total_appointments": total,
        "no_show_count": no_show,
        "no_show_rate": no_show / total if total > 0 else 0
    }