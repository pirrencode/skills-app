# Skills App

A simple Python OOP application for managing skills and expertise levels of talents (employees) in an IT company.

Available as both a **CLI** (`skills_app.py`) and a **Flask web app** (`app.py`).

## Features

- Distinguish between **Technologies** (e.g., Python, Cloud, Databases) and **Skills**
- Expertise levels: Junior / Intermediate / Expert / Master
- Create new talents (employees) and assign skills with levels
- Dynamically add new technologies and skills at runtime
- Interactive CLI **and** web UI

## OOP Concepts Demonstrated

- **Classes & Objects**: Technology, Skill, Talent, SkillsManager
- **Composition**: Skills belong to Technologies; Talents have Skills
- **Encapsulation**: Private attributes with properties
- **Enums**: ExpertiseLevel
- **Dynamic addition**: New technologies/skills can be added to existing collections

## Running the Flask Web App (recommended for Codespaces)

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   python app.py
   ```
   or
   ```bash
   flask --app app run --debug --host=0.0.0.0 --port=5000
   ```

3. Open the forwarded port (usually http://localhost:5000) in Codespaces.

The web UI has pages for:
- Adding technologies
- Adding skills
- Adding talents
- Assigning skills with levels
- Listing everything

## Running the original CLI

```bash
python skills_app.py
```

## Sample Data

On startup both versions preload:
- Python → Django, FastAPI
- Cloud → AWS Lambda
- Databases → PostgreSQL
