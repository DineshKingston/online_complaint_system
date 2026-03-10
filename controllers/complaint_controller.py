import os
from flask import request, jsonify
from config.db import get_db_connection
from flask_jwt_extended import get_jwt_identity
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = "uploads"


def submit_complaint():

    user_id = get_jwt_identity()

    title = request.form.get("title")
    description = request.form.get("description")

    file = request.files.get("file")

    file_path = None

    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)

    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO complaints (user_id,title,description,file_path,status)
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (user_id, title, description, file_path, "Pending")

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "Complaint submitted successfully"})

def view_user_complaints():

    user_id = get_jwt_identity()

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM complaints WHERE user_id=%s"

    cursor.execute(query, (user_id,))
    complaints = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(complaints)