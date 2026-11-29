# Skills App

A simple Python OOP application for managing skills and expertise levels of talents (employees) in an IT company.

## Features

- Distinguish between **Technologies** (e.g., Python, Cloud, Databases) and **Skills** (specific abilities under a technology)
- Expertise levels: Junior / Intermediate / Expert / Master
- Create new talents (employees) and assign skills with levels
- Dynamically add new technologies and skills at runtime
- Interactive CLI menu

## Running the Application

This is designed to run easily in GitHub Codespaces:

```bash
python skills_app.py
```

No external dependencies required (pure Python 3.7+).

## OOP Concepts Demonstrated

- **Classes & Objects**: Technology, Skill, Talent, SkillsManager
- **Composition**: Skills belong to Technologies; Talents have Skills
- **Encapsulation**: Private attributes with properties
- **Enums**: ExpertiseLevel
- **Dynamic addition**: New technologies/skills can be added to existing collections

## Sample Usage

On first run, sample data is loaded:
- Python → Django, FastAPI
- Cloud → AWS Lambda
- Databases → PostgreSQL

Then use the menu to add more and assign to talents.
