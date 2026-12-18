from fastapi import FastAPI, HTTPException
import psycopg2
from pydantic import BaseModel

app = FastAPI()

connection = psycopg2.connect(
    host='localhost',
    port='5433',
    database='postgres',
    user = 'postgres',
    password = 'rutvik'

)

class Student(BaseModel):
    id: int
    name: str
    course: str

#Get All students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows= cursor.fetchall()
    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
    cursor.close()
    return result

#Get student by id
@app.get('/students/{id}')  
def get_student_by_id(id: int):
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id = %s', (id,))
        row = cursor.fetchone()
        cursor.close()
        if row:
            return {
                'id': row[0],
                'name': row[1],
                'course': row[2]
            }
    except:
        raise HTTPException(status_code=404, details='ID Not Found')

 # Create Student Record
@app.post('/students')
def create_student_record(student: Student):
    try:
        cursor = connection.cursor()
        cursor.execute('INSERT INTO students VALUES (%s, %s, %s)',(student.id, student.course,student.name))
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200, detail='Student Record Successfully Created!')

    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, details='ID Already Exists')

# Update Student Record
@app.put('/students/{id}')
def update_student(id: int, student: Student):
    try:
        cursor = connection.cursor()
        cursor.execute('UPDATE students SET id=%s, name=%s, course=%s WHERE id=%s',(student.id,student.name,student.course,id))
        if(cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code = 404, details='Invalid ID')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200, detail='Student Record Updated Successfully')
    except psycopg2.IntegrityError:
        raise HTTPException(status_code=400, detail='New ID Already Exists')