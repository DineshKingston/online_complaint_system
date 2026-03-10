from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS

from routes.auth_routes import auth_bp
from routes.complaint_routes import complaint_bp
from routes.admin_routes import admin_bp

app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = "this_is_a_very_secure_jwt_secret_key_for_project_2026"

jwt = JWTManager(app)
CORS(app)

# Register routes
app.register_blueprint(auth_bp)
app.register_blueprint(complaint_bp)
app.register_blueprint(admin_bp)

@app.route("/")
def home():
    return "Complaint Management System API Running"

if __name__ == "__main__":
    app.run(debug=True)