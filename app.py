from flask import Flask, render_template, request, redirect, session
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId
from datetime import datetime

from algorithms.genetic import genetic_week_plan
from algorithms.greedy import greedy_daily_plan
from algorithms.priority import priority_schedule
from algorithms.agents import planner_agent, monitor_agent, feedback_agent

app = Flask(__name__)
app.secret_key = "realworld_ai_secret"

client = MongoClient("mongodb://localhost:27017/")
db = client.studyplanner
users = db.users
tasks = db.tasks
undo_stack = db.undo


def login_required(fn):
    def wrap(*args, **kwargs):
        if "user" not in session:
            return redirect("/login")
        return fn(*args, **kwargs)
    wrap.__name__ = fn.__name__
    return wrap


@app.route("/")
def home():
    return redirect("/login")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        users.insert_one({
            "email": request.form["email"],
            "password": generate_password_hash(request.form["password"])
        })
        return redirect("/login")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = users.find_one({"email": request.form["email"]})
        if user and check_password_hash(user["password"], request.form["password"]):
            session["user"] = user["email"]
            return redirect("/dashboard")
    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    user_tasks = list(tasks.find({"user": session["user"]}))

    planner_agent(user_tasks)
    monitor_agent(user_tasks)
    feedback_agent(user_tasks)

    # SAVE AI CHANGES BACK TO DB
    for t in user_tasks:
        tasks.update_one(
            {"_id": t["_id"]},
            {"$set": {
                "priority": t["priority"],
                "topics": t.get("topics", [])
            }}
        )

    weekly_plan = genetic_week_plan(user_tasks)
    priority_plan = priority_schedule(user_tasks)
    daily_plan = greedy_daily_plan(priority_plan, 6)

    return render_template(
        "dashboard.html",
        tasks=user_tasks,
        weekly=weekly_plan,
        daily=daily_plan
    )


@app.route("/add", methods=["POST"])
@login_required
def add():
    tasks.insert_one({
        "user": session["user"],
        "subject": request.form["subject"],
        "hours": int(request.form["hours"]),
        "priority": int(request.form["priority"]),
        "deadline": request.form["deadline"],
        "completed": False,
        "created": datetime.now()
    })
    return redirect("/dashboard")


@app.route("/complete/<id>")
@login_required
def complete(id):
    tasks.update_one({"_id": ObjectId(id)}, {"$set": {"completed": True}})
    return redirect("/dashboard")


@app.route("/delete/<id>")
@login_required
def delete(id):
    task = tasks.find_one({"_id": ObjectId(id)})
    undo_stack.insert_one(task)
    tasks.delete_one({"_id": ObjectId(id)})
    return redirect("/dashboard")


@app.route("/undo")
@login_required
def undo():
    last = undo_stack.find_one(sort=[('_id', -1)])
    if last:
        last.pop("_id")          # 🔴 REQUIRED FIX
        tasks.insert_one(last)
        undo_stack.delete_one(sort=[('_id', -1)])
    return redirect("/dashboard")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
