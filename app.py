from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "placement_secret_key"


# ---------------- HOME ---------------- #

@app.route('/')
def home():
    return render_template('index.html')


# ---------------- STUDENT REGISTER ---------------- #

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        branch = request.form['branch']
        cgpa = request.form['cgpa']
        password = request.form['password']

        conn = sqlite3.connect('placement.db')
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO students(name,email,branch,cgpa,password)
        VALUES(?,?,?,?,?)
        """, (name, email, branch, cgpa, password))

        conn.commit()
        conn.close()

        return "Registration Successful"

    return render_template('register.html')


# ---------------- STUDENT LOGIN ---------------- #

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('placement.db')
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM students
        WHERE email=? AND password=?
        """, (email, password))

        student = cursor.fetchone()

        conn.close()

        if student:

            session['student_name'] = student[1]
            session['student_id'] = student[0]

            return redirect(url_for('dashboard'))

        else:
            return "Invalid Email or Password"

    return render_template('login.html')


# ---------------- STUDENT DASHBOARD ---------------- #

@app.route('/dashboard')
def dashboard():

    if 'student_name' not in session:
        return redirect(url_for('login'))

    return render_template(
        'dashboard.html',
        name=session['student_name']
    )


# ---------------- STUDENT LOGOUT ---------------- #

@app.route('/logout')
def logout():

    session.pop('student_name', None)
    session.pop('student_id', None)

    return redirect(url_for('login'))


# ---------------- ADMIN LOGIN ---------------- #

@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('placement.db')
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM admins
        WHERE username=? AND password=?
        """, (username, password))

        admin = cursor.fetchone()

        conn.close()

        if admin:

            session['admin'] = username

            return redirect(url_for('admin_dashboard'))

        else:
            return "Invalid Admin Credentials"

    return render_template('admin_login.html')


# ---------------- ADMIN DASHBOARD ---------------- #

@app.route('/admin_dashboard')
def admin_dashboard():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return render_template(
        'admin_dashboard.html',
        students=students
    )


# ---------------- ADMIN LOGOUT ---------------- #

@app.route('/admin_logout')
def admin_logout():

    session.pop('admin', None)

    return redirect(url_for('admin_login'))


@app.route('/delete_student/<int:id>')
def delete_student(id):

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('admin_dashboard'))


@app.route('/add_company', methods=['GET', 'POST'])
def add_company():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    if request.method == 'POST':

        company_name = request.form['company_name']
        role = request.form['role']
        package = request.form['package']
        cgpa_required = request.form['cgpa_required']

        conn = sqlite3.connect('placement.db')
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO companies
        (company_name, role, package, cgpa_required)
        VALUES (?, ?, ?, ?)
        """, (
            company_name,
            role,
            package,
            cgpa_required
        ))

        conn.commit()
        conn.close()

        return "Company Added Successfully"

    return render_template('add_company.html')


@app.route('/view_companies')
def view_companies():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM companies")

    companies = cursor.fetchall()

    conn.close()

    return render_template(
        'view_companies.html',
        companies=companies
    )


@app.route('/student_companies')
def student_companies():

    if 'student_name' not in session:
        return redirect(url_for('login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM companies")

    companies = cursor.fetchall()

    conn.close()

    return render_template(
        'student_companies.html',
        companies=companies
    )

@app.route('/apply/<int:company_id>')
def apply(company_id):

    if 'student_id' not in session:
        return redirect(url_for('login'))

    student_id = session['student_id']

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO applications(student_id, company_id)
    VALUES (?, ?)
    """, (student_id, company_id))

    conn.commit()
    conn.close()

    return "Application Submitted Successfully"


@app.route('/view_applications')
def view_applications():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT students.name, companies.company_name
    FROM applications
    JOIN students
    ON applications.student_id = students.id
    JOIN companies
    ON applications.company_id = companies.id
    """)

    applications = cursor.fetchall()

    conn.close()

    return render_template(
        'view_applications.html',
        applications=applications
    )
# ---------------- MAIN ---------------- #

if __name__ == '__main__':
    app.run(debug=True)