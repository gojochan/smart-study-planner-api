import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # change if needed
        password="ishita@sunflower",
        database="smart_study_planner"
    )

