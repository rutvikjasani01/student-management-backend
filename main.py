from fastapi import FastAPI
import psycopg2

app = FastAPI()

connection = psycopg2.connect(
    host='localhost',
    port='5433',
    database='postgres',
    user = 'postgres',
    password = 'rutvik'

)

#Get All students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows= cursor.fetchall()
    print(rows)

    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
    return result

#Get student by id
@app.get('/students/{id}')  
def get_student_by_id(id: int):
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students WHERE id = %s', (id,))
    row = cursor.fetchone()
    if row:
        return {
            'id': row[0],
            'name': row[1],
            'course': row[2]
        }
    
