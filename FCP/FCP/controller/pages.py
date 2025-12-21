from .packages import *

@app.route('/', methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    """Renders the login page."""

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        error1 = None
        error2 = None

        if username == "" or password == "" :

            error2 = 'Please enter your username and password'
            flash(error2)

        user = User.query.filter_by(username=username).first()

        if error2 is None:

            if user is None:
                error1 = "Incorrect username"
            elif not user.check_password(password):
                error1 = "Incorrect password"

            if error1 is None:
                session.clear()
                session["logged_in"] = True
                session["user_id"] = user.id
                session["user_role"] = user.role
                session["user_username"] = user.username
                session["user_phone"] = user.phone
                session["user_credit"] = user.credit
                session["user_ldap"] = user.ldap
                session["LastLoginTime"] = datetime.now()  #LastLoginTime

                if session["user_role"] == 0: # 1:= user
                    return redirect(url_for("index"))
                elif session["user_role"] == 1: # 1:= admin
                    return redirect(url_for("administrator"))

            flash(error1)

    return render_template(
        'login.html',
        title='dashboard'
    )

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("logged_in"):
            flash("Please login.")
            return redirect(url_for("dashboard"))
        return f(*args, **kwargs)

    return decorated_function

@app.route("/logout")
def logout():
    """User logout/authentication/session management."""
    session.pop("logged_in", None)
    session.clear()
    flash("You are logged out.")
    return redirect(url_for("dashboard"))

@app.route("/register", methods=('GET', 'POST'))
def register():
    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        retypeـpassword = request.form["retypeـpassword"]

        if request.form.get("terms"):
            terms = True
        else:
            terms = False

        error1 = None
        error2 = None
        error3 = None
        error4 = None
        error5 = "There was a problem, please try again."

        if terms == True :
            if username == "" or password == "" :
                error2 = 'Please enter your username and password.'
            else :
                if password==retypeـpassword :
                    users = User.query.all()
                    for singleUser in users:
                        if singleUser.username == username:
                            error4 = 'This user already exists. Use a different username.'
                else :
                    error3 = "Password and password repetition are not the same."
        else :
            error1 = "Acceptance of terms and conditions is required for registration."

        if error1 is None and error2 is None and error3 is None and error4 is None:
            user = User(username = username, password = generate_password_hash(password), role = 0, credit = 0,ldap = datetime.now())
            db.session.add(user)
            db.session.commit()
            flash("You are registered.")
            return redirect(url_for("dashboard"))
        elif error1!= None :
            flash(error1)
        elif error2!= None :
            flash(error2)
        elif error3!= None :
            flash(error3)
        elif error4!= None :
            flash(error4)
        else :
            flash(error5)


    return render_template("register.html", title='register')

@app.route("/dashboard/index", methods=["GET", "POST"])
@app.route("/dashboard/project", methods=["GET", "POST"])
@login_required
def index():
    """Project index"""
    if not session.get("logged_in"):
        abort(401)

    projects = Project.query.filter(Project.user_id == session["user_id"])

    return render_template("index.html" , title='project',projects=projects)

@app.route("/dashboard/new", methods=["GET", "POST"])
@login_required
def new_project():
    """new project"""
    if not session.get("logged_in"):
        abort(401)

    if request.method == "POST":
        r = random.randint(10000000, 10000000000000)
        Name = request.form["inputName"]
        Description = request.form["inputDescription"]
        Standard = request.form["inputStandard"]
        UserId = session["user_id"]
        project_entry = Project(
        uid=r, user_id=UserId, name=Name, description=Description, standard=Standard, calculation="0", input=None, output=None)
        db.session.add(project_entry)
        db.session.commit()
        pId = r
        error = "New project added"
        flash(error)
        return redirect(url_for("calculation", id = pId))
    
    return render_template("new_project.html" , title='new project')

@app.route("/delete/project/<sid>", methods=['POST', 'GET'])
def delete_project(sid):
    """delete project from the database."""
    if not session.get("logged_in"):
        abort(401)
    try:
        Project.query.filter_by(id=sid).delete()
        db.session.commit()
        error = "Deleted"
        flash(error)
    except Exception as e:
        result = {"status": 0, "message": repr(e)}
        flash(result)
    return redirect(url_for("index"))

@app.route("/calculation/<id>", methods=('GET', 'POST'))
@login_required
def calculation(id):
    project = Project.query.filter(Project.uid == id).first()
    return render_template("calculation.html",pid=project.uid,standard=project.standard)

@app.route("/report/<sid>", methods=('GET', 'POST'))
@login_required
def report(sid):
    project = Project.query.filter(Project.uid == sid).first()
    components = json.loads(project.input)
    data = json.loads(project.output)
    return render_template("report.html",project=project,standard=project.standard,components=components,data=data)

@app.errorhandler(404)
def not_found(e):
  return render_template("error.html")

@app.errorhandler(405)
def method_not_allowed(e):
  return render_template("error.html")

@app.errorhandler(500)
def error_occurs(e):
  return render_template("error.html")