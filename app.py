from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from flask import make_response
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

        return redirect(url_for('register', success=1))

    success = request.args.get('success')

    return render_template(
        'register.html',
        success=success
    )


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
            return render_template('login.html',error="Invalid Email or Password")

    return render_template('login.html')


# ---------------- STUDENT DASHBOARD ---------------- #

@app.route('/dashboard')
def dashboard():

    if 'student_name' not in session:
        return redirect(url_for('login'))

    student_id = session['student_id']

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    # Total Applications
    cursor.execute(
        "SELECT COUNT(*) FROM applications WHERE student_id=?",
        (student_id,)
    )
    total_applications = cursor.fetchone()[0]

    # Selected
    cursor.execute(
        """
        SELECT COUNT(*) FROM applications
        WHERE student_id=? AND status='Selected'
        """,
        (student_id,)
    )
    selected = cursor.fetchone()[0]

    # Pending
    cursor.execute(
        """
        SELECT COUNT(*) FROM applications
        WHERE student_id=? AND status='Pending'
        """,
        (student_id,)
    )
    pending = cursor.fetchone()[0]


    cursor.execute(
        """
        SELECT COUNT(*) FROM applications
        WHERE student_id=? AND status='Rejected'
        """,
        (student_id,)
    )
    rejected = cursor.fetchone()[0]
    conn.close()

    response = make_response(render_template(
        'dashboard.html',
        name=session['student_name'],
        total_applications=total_applications,
        selected=selected,
        pending=pending,
        rejected=rejected
    ))

    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'

    return response

# ---------------- STUDENT LOGOUT ---------------- #

@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('login'))

# ---------------- ADMIN LOGIN ----------------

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

            session['admin'] = admin[1]
            session['admin_role'] = admin[3]

            return redirect(url_for('admin_dashboard'))

        else:
            return render_template('admin_login.html',error="Invalid Admin Credentials")

    return render_template('admin_login.html')

# ---------------- ADMIN DASHBOARD ----------------

@app.route('/admin_dashboard')
def admin_dashboard():


    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    # Students
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    # Statistics
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM companies")
    total_companies = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM applications")
    total_applications = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM admins")
    total_admins = cursor.fetchone()[0]

    search = request.args.get('search')

    

    print("SEARCH =", search)

    if search:

        cursor.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + search + '%',)
        )

    else:

        cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()



    conn.close()

    return render_template(
        'admin_dashboard.html',
        students=students,
        role=session.get('admin_role'),
        total_students=total_students,
        total_companies=total_companies,
        total_applications=total_applications,
        total_admins=total_admins
    )


# ---------------- ADMIN LOGOUT ---------------- #

@app.route('/admin_logout')
def admin_logout():

    session.clear()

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

        return redirect(url_for('add_company', success=1))

    success = request.args.get('success')

    return render_template(
        'add_company.html',
        success=success
    )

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

    student_id = session['student_id']

    cursor.execute(
        "SELECT company_id, status FROM applications WHERE student_id=?",
        (student_id,)
    )

    applications = cursor.fetchall()

    applied_companies = {}

    for app in applications:
        applied_companies[app[0]] = app[1]

    conn.close()

    success = request.args.get('success')

    return render_template(
        'student_companies.html',
        companies=companies,
        success=success,
        applied_companies=applied_companies
    )
@app.route('/apply/<int:company_id>')
def apply(company_id):



    if 'student_id' not in session:
        return redirect(url_for('login'))

    student_id = session['student_id']

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    # Get Student CGPA
    cursor.execute(
        "SELECT cgpa FROM students WHERE id=?",
        (student_id,)
    )
    student_cgpa = cursor.fetchone()[0]

    # Get Company Required CGPA
    cursor.execute(
        "SELECT cgpa_required FROM companies WHERE id=?",
        (company_id,)
    )
    required_cgpa = cursor.fetchone()[0]

    # Eligibility Check
    if student_cgpa < required_cgpa:

        conn.close()

        return f"""
    <!DOCTYPE html>
    <html>
    <head>

    <title>Not Eligible</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    </head>

    <body class="bg-light">

    <div class="container mt-5">

        <div class="card shadow border-danger">

            <div class="card-body text-center p-5">

                <h1 class="text-danger">
                    ❌ Not Eligible
                </h1>

                <hr>

                <h4 class="mt-4">
                    Your CGPA: {student_cgpa}
                </h4>

                <h4>
                    Required CGPA: {required_cgpa}
                </h4>

                <p class="text-muted mt-3">
                    You do not meet the minimum eligibility criteria for this company.
                </p>

                <a href="/student_companies"
                class="btn btn-primary mt-3">

                    Back To Companies

                </a>

            </div>

        </div>

    </div>

    </body>
    </html>
    """


    cursor.execute(
        """
        SELECT * FROM applications
        WHERE student_id=? AND company_id=?
        """,
        (student_id, company_id)
    )

    existing_application = cursor.fetchone()

    if existing_application:

        conn.close()

        return redirect(url_for('student_companies'))

    # Insert Application
    cursor.execute("""
    INSERT INTO applications(student_id, company_id)
    VALUES (?, ?)
    """, (student_id, company_id))

    conn.commit()
    conn.close()

    return redirect(url_for('student_companies', success=1))


@app.route('/view_applications')
def view_applications():

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT applications.id,
        students.name,
        companies.company_name,
        applications.status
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

@app.route('/update_status/<int:id>/<status>')
def update_status(id, status):

    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE applications SET status=? WHERE id=?",
        (status, id)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('view_applications'))

@app.route('/add_admin', methods=['GET', 'POST'])
def add_admin():


    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    if session.get('admin_role') != 'super_admin':
        return "Access Denied"

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('placement.db')
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO admins(username,password,role)
        VALUES(?,?,?)
        """, (username, password, 'admin'))

        conn.commit()
        conn.close()

        return redirect(url_for('add_admin', success=1))

    success = request.args.get('success')

    return render_template(
        'add_admin.html',
        success=success
    )

@app.route('/view_admins')
def view_admins():


    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    if session.get('admin_role') != 'super_admin':
        return "Access Denied"

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM admins")

    admins = cursor.fetchall()

    conn.close()

    return render_template(
        'view_admins.html',
        admins=admins
    )


@app.route('/delete_admin/<int:id>')
def delete_admin(id):

    
    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    if session.get('admin_role') != 'super_admin':
        return "Access Denied"

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT role FROM admins WHERE id=?",
        (id,)
    )

    admin = cursor.fetchone()

    if admin and admin[0] == 'super_admin':

        conn.close()

        return "Super Admin Cannot Be Deleted"

    cursor.execute(
        "DELETE FROM admins WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('view_admins'))

@app.route('/delete_company/<int:id>')
def delete_company(id):


    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()
    cursor.execute(
    "DELETE FROM applications WHERE company_id=?",
    (id,)
    )

    cursor.execute(
        "DELETE FROM companies WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('view_companies'))


@app.route('/edit_company/<int:id>', methods=['GET', 'POST'])
def edit_company(id):


    if 'admin' not in session:
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect('placement.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        company_name = request.form['company_name']
        role = request.form['role']
        package = request.form['package']
        cgpa_required = request.form['cgpa_required']

        cursor.execute("""
        UPDATE companies
        SET company_name=?,
            role=?,
            package=?,
            cgpa_required=?
        WHERE id=?
        """, (
            company_name,
            role,
            package,
            cgpa_required,
            id
        ))

        conn.commit()
        conn.close()

        return redirect(url_for('view_companies'))

    cursor.execute(
        "SELECT * FROM companies WHERE id=?",
        (id,)
    )

    company = cursor.fetchone()

    conn.close()

    return render_template(
        'edit_company.html',
        company=company
    )

@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

# ---------------- MAIN ---------------- #

if __name__ == '__main__':
    app.run(debug=True)