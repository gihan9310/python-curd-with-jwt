from config import create_app, db
from core.error_handlers import errors
from routes.auth_routes import auth_bp
from routes.grade_routes import grade_bp
from routes.student_routes import student_bp

app = create_app()

# Register Blueprints
app.register_blueprint(student_bp)
app.register_blueprint(errors)
app.register_blueprint(auth_bp)
app.register_blueprint(grade_bp)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Create tables in MySQL
        print("✅ Tables created in database")
    app.run(debug=True, port=5000)
