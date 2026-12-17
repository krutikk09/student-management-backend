from fastapi import FastAPI
import psycopg2

app = FastAPI()

connection = psycopg2.connect(
    host = 'localhost',
    port = '5432',
    database = 'postgres',
    user = 'postgres',
    password = 'krutik'
)

#get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM STUDENTS')
    rows = cursor.fetchall()
     #print(rows) #{(102, 'elon', 'react'), (103, 'steve', 'ML')}
    result = []
    for row in rows:
        result.append({
            'id' : row[0], 
            'name' : row[1],
            'course' : row[2],
        })
    cursor.close()
    return result   
   
@app.get('/students/{id}')
def get_student(id):
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students WHERE id = %s', (id,))
    row = cursor.fetchone()
    return {
        'id' : row[0],
        'name' : row[1],
        'course' : row[2],
    }
    print(id)
