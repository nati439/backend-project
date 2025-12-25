# main.py
from fastapi import FastAPI, Depends
from database import get_connection

app = FastAPI()

# Dependency
def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()

@app.post("/add-row")
def add_row(name: str, db=Depends(get_db)):
    with db.cursor() as cursor:
        cursor.execute("INSERT INTO test_table (name) VALUES (%s)", (name,))
        db.commit()
        row_id = cursor.lastrowid
    return {"status": "success", "added_row": {"id": row_id, "name": name}}

@app.get("/check-db")
def check_db(db=Depends(get_db)):
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM test_table")
        result = cursor.fetchall()
    return {"status": "success", "rows_in_test_table": len(result), "rows": result}