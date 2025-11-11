from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()

class Contact(BaseModel):
    name : str
    email : str
    message : str

def create_connection():
 connection = sqlite3.connect("contact.db")
 return connection

def create_table():
 connection = create_connection()
 cursor = connection.cursor()
 cursor.execute("""
 CREATE TABLE IF NOT EXISTS contact (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 name TEXT NOT NULL,
 email TEXT NOT NULL,
 message TEXT NOT NULL
 )
 """)
 connection.commit()
 connection.close()

create_table()

def create_contact(cnt: Contact):
 connection = create_connection()
 cursor = connection.cursor()
 cursor.execute("INSERT INTO contact (name, email, message) VALUES (?, ?, ?)", (cnt.name, cnt.email, cnt.message))
 connection.commit()
 contact_id = cursor.lastrowid
 connection.close()
 return contact_id

def get_contacts():
    connection = sqlite3.connect("contact.db")
    connection.row_factory = sqlite3.Row 
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM contact")
    rows = cursor.fetchall()
    connection.close()
    return rows

@app.post("/contact_details")
def contact_details(data:Contact):
    try:
        user_id = create_contact(data)
        return {"status": "success", "message": "Contact details added successfully!", "data": {"id": user_id, **data.dict()}}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/get_all_contacts")
def get_all_contacts():
    try:
        contacts = get_contacts()
        return {"status": "success", "message": "Contacts fetched successfully!", "data": contacts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

