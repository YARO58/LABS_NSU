import os
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, url_for
from flask_login import LoginManager, login_required, login_user, logout_user

from models import Student, University, User, db
app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key-change-me")
os.makedirs(app.instance_path, exist_ok=True)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(app.instance_path, 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    universities = University.query.all()
    students = Student.query.all()
    return render_template('index.html', universities=universities, students=students)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if User.query.filter_by(username=username).first():
            flash('Пользователь уже существует')
        else:
            user = User(username=username)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            flash('Пользователь создан')
            return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and user.check_password(request.form['password']):
            login_user(user)
            flash('Вы вошли')
            return redirect(url_for('index'))
        else:
            flash('Неверный логин или пароль')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из')
    return redirect(url_for('index'))

@app.route('/university/<int:uni_id>')
def detail(uni_id):
    uni = University.query.get_or_404(uni_id)
    return render_template('university_detail.html', university=uni)

@app.route('/universities')
def university_list():
    universities = University.query.all()
    return render_template('university_list.html', universities=universities)

@app.route('/university/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        full_name = request.form['full_name']
        short_name = request.form['short_name']
        founded_date = datetime.strptime(request.form['founded_date'], "%Y-%m-%d").date()

        uni = University(full_name=full_name, short_name=short_name, founded_date=founded_date)
        db.session.add(uni)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('university_form.html')

@app.route('/university/<int:uni_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(uni_id):
    uni = University.query.get_or_404(uni_id)
    if request.method == 'POST':
        uni.full_name = request.form['full_name']
        uni.short_name = request.form['short_name']
        uni.founded_date = datetime.strptime(request.form['founded_date'], "%Y-%m-%d").date()

        db.session.commit()
        return redirect(url_for('detail', uni_id=uni.id))

    return render_template('university_form.html', university=uni)

@app.route('/university/<int:uni_id>/delete', methods=['POST'])
def delete(uni_id):
    uni = University.query.get_or_404(uni_id)
    db.session.delete(uni)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/students')
def student_list():
    students = Student.query.all()
    return render_template('student_list.html', students=students)

@app.route('/student/<int:student_id>')
def student_detail(student_id):
    student = Student.query.get_or_404(student_id)
    return render_template('student_detail.html', student=student)

@app.route('/student/add', methods=['GET', 'POST'])
@login_required
def student_add():
    universities = University.query.all()
    if request.method == 'POST':
        full_name = request.form['full_name']
        birth_date = datetime.strptime(request.form['birth_date'], "%Y-%m-%d").date()
        enrollment_year = int(request.form['enrollment_year'])
        university_id = int(request.form['university_id'])

        student = Student(
            full_name=full_name,
            birth_date=birth_date,
            enrollment_year=enrollment_year,
            university_id=university_id
        )
        db.session.add(student)
        db.session.commit()
        return redirect(url_for('student_list'))

    return render_template('student_form.html', universities=universities)

@app.route('/student/<int:student_id>/edit', methods=['GET', 'POST'])
@login_required
def student_edit(student_id):
    student = Student.query.get_or_404(student_id)
    universities = University.query.all()
    if request.method == 'POST':
        student.full_name = request.form['full_name']
        student.birth_date = datetime.strptime(request.form['birth_date'], "%Y-%m-%d").date()
        student.enrollment_year = int(request.form['enrollment_year'])
        student.university_id = int(request.form['university_id'])

        db.session.commit()
        return redirect(url_for('student_detail', student_id=student.id))

    return render_template('student_form.html', student=student, universities=universities)

@app.route('/student/<int:student_id>/delete', methods=['POST'])
def student_delete(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('student_list'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
