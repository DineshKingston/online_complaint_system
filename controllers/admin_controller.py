from flask import request, jsonify
from config.db import get_db_connection
from werkzeug.security import generate_password_hash


def create_admin():

    data = request.json

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    hashed_password = generate_password_hash(password)

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "INSERT INTO users (name,email,password,role) VALUES (%s,%s,%s,%s)"
    values = (name, email, hashed_password, "admin")

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Admin created successfully"})

def view_all_complaints():

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM complaints")

    complaints = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(complaints)

def update_complaint_status(id):

    data = request.json
    status = data.get("status")

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "UPDATE complaints SET status=%s WHERE id=%s"

    cursor.execute(query, (status, id))
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Complaint status updated"})