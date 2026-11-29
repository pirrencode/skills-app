#!/usr/bin/env python3
"""
Flask web application for the Skills Management System.

Reuses the OOP classes from skills_app.py.
Run with: flask --app app run --debug
or: python app.py
"""

from flask import Flask, render_template_string, request, redirect, url_for, flash
from skills_app import SkillsManager, ExpertiseLevel

app = Flask(__name__)
app.secret_key = "skills-app-secret-key-change-me"

# Global in-memory manager
manager = SkillsManager()

# Preload sample data
manager.add_skill("Django", "Python")
manager.add_skill("FastAPI", "Python")
manager.add_skill("AWS Lambda", "Cloud")
manager.add_skill("PostgreSQL", "Databases")


BASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>IT Skills Management</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; line-height: 1.5; }
        h1 { color: #1a73e8; }
        nav { margin: 1rem 0; }
        nav a { margin-right: 1.2rem; text-decoration: none; color: #1a73e8; }
        nav a:hover { text-decoration: underline; }
        .card { border: 1px solid #ddd; border-radius: 8px; padding: 1rem; margin: 1rem 0; background: #fafafa; }
        form { margin: 1rem 0; }
        label { display: block; margin-top: 0.6rem; font-weight: 500; }
        input, select, button { padding: 0.45rem 0.6rem; margin-top: 0.2rem; font-size: 1rem; }
        button { background: #1a73e8; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #1557b0; }
        .flash { padding: 0.6rem 1rem; background: #e8f0fe; border-radius: 4px; margin: 0.5rem 0; color: #174ea6; }
        ul { padding-left: 1.2rem; }
        hr { border: none; border-top: 1px solid #eee; margin: 1.5rem 0; }
    </style>
</head>
<body>
    <h1>IT Skills Management System</h1>
    <nav>
        <a href="{{ url_for('index') }}">Home</a>
        <a href="{{ url_for('add_technology') }}">Add Technology</a>
        <a href="{{ url_for('add_skill') }}">Add Skill</a>
        <a href="{{ url_for('add_talent') }}">Add Talent</a>
        <a href="{{ url_for('assign_skill') }}">Assign Skill</a>
        <a href="{{ url_for('list_all') }}">List All</a>
    </nav>
    <hr>
    {% with messages = get_flashed_messages() %}
      {% if messages %}
        {% for message in messages %}
          <div class="flash">{{ message }}</div>
        {% endfor %}
      {% endif %}
    {% endwith %}
    {{ content|safe }}
</body>
</html>
"""


def render_page(content: str, **kwargs):
    return render_template_string(BASE_HTML, content=content, **kwargs)


@app.route("/")
def index():
    content = """
    <h2>Welcome</h2>
    <p>Manage technologies, skills, and employee (talent) expertise levels using classes & objects.</p>
    <div class="card">
        <h3>Quick stats</h3>
        <ul>
            <li>Technologies: {{ techs|length }}</li>
            <li>Skills: {{ skills|length }}</li>
            <li>Talents: {{ talents|length }}</li>
        </ul>
    </div>
    """
    return render_page(
        content,
        techs=manager.list_technologies(),
        skills=manager.list_skills(),
        talents=manager.list_talents(),
    )


@app.route("/add-technology", methods=["GET", "POST"])
def add_technology():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            tech = manager.add_technology(name)
            flash(f"Technology '{tech.name}' added/confirmed.")
            return redirect(url_for("list_all"))
        flash("Name cannot be empty.")
    content = """
    <h2>Add Technology</h2>
    <form method="post">
        <label>Technology name: <input type="text" name="name" required></label>
        <button type="submit">Add</button>
    </form>
    """
    return render_page(content)


@app.route("/add-skill", methods=["GET", "POST"])
def add_skill():
    if request.method == "POST":
        tech_name = request.form.get("tech_name", "").strip()
        skill_name = request.form.get("skill_name", "").strip()
        if tech_name and skill_name:
            skill = manager.add_skill(skill_name, tech_name)
            flash(f"Skill '{skill.name}' added under '{skill.technology.name}'.")
            return redirect(url_for("list_all"))
        flash("Both names are required.")
    content = """
    <h2>Add Skill</h2>
    <form method="post">
        <label>Technology name: <input type="text" name="tech_name" required></label>
        <label>Skill name: <input type="text" name="skill_name" required></label>
        <button type="submit">Add Skill</button>
    </form>
    """
    return render_page(content)


@app.route("/add-talent", methods=["GET", "POST"])
def add_talent():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            talent = manager.add_talent(name)
            flash(f"Talent '{talent.name}' added (ID: {talent.employee_id}).")
            return redirect(url_for("list_all"))
        flash("Name cannot be empty.")
    content = """
    <h2>Add Talent (Employee)</h2>
    <form method="post">
        <label>Name: <input type="text" name="name" required></label>
        <button type="submit">Add Talent</button>
    </form>
    """
    return render_page(content)


@app.route("/assign-skill", methods=["GET", "POST"])
def assign_skill():
    talents = manager.list_talents()
    if request.method == "POST":
        try:
            talent_id = request.form.get("talent_id")
            skill_key = request.form.get("skill_key")
            level_name = request.form.get("level")
            talent = next((t for t in talents if t.employee_id == talent_id), None)
            skill = manager.skills.get(skill_key)
            level = ExpertiseLevel[level_name]
            if talent and skill and level:
                talent.assign_skill(skill, level)
                flash(f"Assigned '{skill.name}' ({level}) to {talent.name}.")
                return redirect(url_for("list_all"))
            else:
                flash("Invalid selection.")
        except Exception as e:
            flash(f"Error: {e}")
    content = """
    <h2>Assign Skill to Talent</h2>
    {% if not talents or not skills_dict %}
        <p>Please add talents and skills first.</p>
    {% else %}
    <form method="post">
        <label>Talent:
            <select name="talent_id" required>
                {% for t in talents %}
                <option value="{{ t.employee_id }}">{{ t.name }}</option>
                {% endfor %}
            </select>
        </label>
        <label>Skill:
            <select name="skill_key" required>
                {% for key, s in skills_dict.items() %}
                <option value="{{ key }}">{{ s }}</option>
                {% endfor %}
            </select>
        </label>
        <label>Level:
            <select name="level" required>
                {% for lvl in levels %}
                <option value="{{ lvl.name }}">{{ lvl }}</option>
                {% endfor %}
            </select>
        </label>
        <button type="submit">Assign</button>
    </form>
    {% endif %}
    """
    return render_page(
        content,
        talents=talents,
        skills_dict=manager.skills,
        levels=list(ExpertiseLevel),
    )


@app.route("/list")
def list_all():
    content = """
    <h2>Technologies & Skills</h2>
    {% for tech in techs %}
    <div class="card">
        <strong>{{ tech.name }}</strong>
        <ul>
        {% for skill in tech.skills %}
            <li>{{ skill.name }}</li>
        {% else %}
            <li>(no skills)</li>
        {% endfor %}
        </ul>
    </div>
    {% else %}
    <p>No technologies yet.</p>
    {% endfor %}

    <h2>Talents</h2>
    {% for talent in talents %}
    <div class="card">
        <strong>{{ talent.name }}</strong> (ID: {{ talent.employee_id }})
        <ul>
        {% for skill, level in talent.skills.items() %}
            <li>{{ skill.name }} ({{ skill.technology.name }}): {{ level }}</li>
        {% else %}
            <li>(no skills assigned)</li>
        {% endfor %}
        </ul>
    </div>
    {% else %}
    <p>No talents yet.</p>
    {% endfor %}
    """
    return render_page(
        content,
        techs=manager.list_technologies(),
        talents=manager.list_talents(),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
