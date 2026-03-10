from flask import request, jsonify
from config.db import get_db_connection
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash


def register_user():

    data = request.json

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    hashed_password = generate_password_hash(password)

    conn = get_db_connection()
    cursor = conn.cursor()

    query = "INSERT INTO users (name,email,password,role) VALUES (%s,%s,%s,%s)"
    values = (name, email, hashed_password, "user")

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "User registered successfully"})

def login_user():

    data = request.json

    email = data.get("email")
    password = data.get("password")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM users WHERE email=%s"
    cursor.execute(query, (email,))

    user = cursor.fetchone()

    if user and check_password_hash(user["password"], password):

        token = create_access_token(
            identity=str(user["id"]),
            additional_claims={"role": user["role"]}
        )

        return jsonify({
            "message": "Login successful",
            "token": token
        })

    return jsonify({"message": "Invalid credentials"}), 401