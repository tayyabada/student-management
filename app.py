import os, sqlite3, secrets
from flask import Flask, g, render_template, request, redirect, url_for, session, abort, flash

def create_app(db_path=None):
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY") or secrets.token_hex(16)
    path = db_path or os.getenv("DB_PATH", "students.db")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with sqlite3.connect(path) as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, name TEXT NOT NULL, roll TEXT UNIQUE NOT NULL);
        CREATE TABLE IF NOT EXISTS courses(id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL, title TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS enrollments(id INTEGER PRIMARY KEY, student_id INTEGER NOT NULL, course_id INTEGER NOT NULL,
          UNIQUE(student_id, course_id));""")

    def db():
        if "db" not in g:
            g.db = sqlite3.connect(path)
            g.db.row_factory = sqlite3.Row
        return g.db

    @app.teardown_appcontext
    def close(_):
        if "db" in g:
            g.db.close()

    @app.before_request
    def csrf():
        if request.method == "POST" and not app.testing:
            if request.form.get("csrf") != session.get("csrf"):
                abort(400)
        session.setdefault("csrf", secrets.token_hex(8))

    def save(sql, args):
        if not all(str(a).strip() for a in args):
            flash("All fields are required.")
            return
        try:
            with db():
                db().execute(sql, args)
        except sqlite3.IntegrityError:
            flash("That record already exists.")

    @app.get("/")
    def index():
        q = lambda s: db().execute(s).fetchall()
        return render_template("index.html",
            students=q("SELECT * FROM students"), courses=q("SELECT * FROM courses"),
            enrollments=q("""SELECT e.id, s.name, c.code FROM enrollments e
                JOIN students s ON s.id=e.student_id JOIN courses c ON c.id=e.course_id"""),
            version=os.getenv("APP_VERSION", "dev"))

    @app.post("/students")
    def add_student():
        save("INSERT INTO students(name,roll) VALUES(?,?)", (request.form.get("name",""), request.form.get("roll","")))
        return redirect(url_for("index"))

    @app.post("/courses")
    def add_course():
        save("INSERT INTO courses(code,title) VALUES(?,?)", (request.form.get("code",""), request.form.get("title","")))
        return redirect(url_for("index"))

    @app.post("/enrollments")
    def enroll():
        save("INSERT INTO enrollments(student_id,course_id) VALUES(?,?)",
             (request.form.get("student_id",""), request.form.get("course_id","")))
        return redirect(url_for("index"))

    @app.post("/students/<int:sid>/delete")
    def delete_student(sid):
        with db():
            db().execute("DELETE FROM enrollments WHERE student_id=?", (sid,))
            db().execute("DELETE FROM students WHERE id=?", (sid,))
        return redirect(url_for("index"))

    @app.get("/health")
    def health():
        return {"status": "ok", "version": os.getenv("APP_VERSION", "dev")}

    return app
