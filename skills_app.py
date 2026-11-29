#!/usr/bin/env python3
"""
Skills Management Application for IT Company Talents

A simple OOP example demonstrating classes, objects, composition, and enums
for managing technologies, skills, and employee (talent) expertise levels.

Levels: Junior, Intermediate, Expert, Master
"""

from enum import Enum
from typing import Dict, List, Optional


class ExpertiseLevel(Enum):
    """Expertise levels for skills."""
    JUNIOR = 1
    INTERMEDIATE = 2
    EXPERT = 3
    MASTER = 4

    def __str__(self) -> str:
        return self.name.capitalize()


class Technology:
    """Represents a technology area (e.g., Python, Cloud, Databases)."""

    def __init__(self, name: str):
        self.name = name.strip()
        self._skills: List['Skill'] = []

    def add_skill(self, skill: 'Skill') -> bool:
        """Add a skill to this technology if not already present."""
        if skill not in self._skills:
            self._skills.append(skill)
            return True
        return False

    @property
    def skills(self) -> List['Skill']:
        return self._skills.copy()

    def __str__(self) -> str:
        skill_names = [s.name for s in self._skills] or ["(none)"]
        return f"Technology: {self.name} | Skills: {', '.join(skill_names)}"

    def __repr__(self) -> str:
        return f"Technology('{self.name}')"


class Skill:
    """Represents a specific skill belonging to a technology."""

    def __init__(self, name: str, technology: Technology):
        self.name = name.strip()
        self.technology = technology
        # Automatically register with the technology
        technology.add_skill(self)

    def __str__(self) -> str:
        return f"{self.name} ({self.technology.name})"

    def __repr__(self) -> str:
        return f"Skill('{self.name}', {self.technology.name})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Skill):
            return False
        return self.name == other.name and self.technology.name == other.technology.name

    def __hash__(self) -> int:
        return hash((self.name, self.technology.name))


class Talent:
    """Represents an employee (talent) with assigned skills and expertise levels."""

    def __init__(self, name: str, employee_id: Optional[str] = None):
        self.name = name.strip()
        self.employee_id = employee_id or name.replace(" ", "_").lower()
        self._skills: Dict[Skill, ExpertiseLevel] = {}

    def assign_skill(self, skill: Skill, level: ExpertiseLevel) -> None:
        """Assign or update a skill with a given expertise level."""
        self._skills[skill] = level

    def remove_skill(self, skill: Skill) -> bool:
        """Remove a skill from the talent. Returns True if removed."""
        if skill in self._skills:
            del self._skills[skill]
            return True
        return False

    def get_skill_level(self, skill: Skill) -> Optional[ExpertiseLevel]:
        return self._skills.get(skill)

    @property
    def skills(self) -> Dict[Skill, ExpertiseLevel]:
        return self._skills.copy()

    def __str__(self) -> str:
        if not self._skills:
            return f"Talent: {self.name} (ID: {self.employee_id}) | Skills: (none)"
        skill_strs = [f"{skill.name} [{level}]" for skill, level in self._skills.items()]
        return f"Talent: {self.name} (ID: {self.employee_id}) | Skills: {', '.join(skill_strs)}"

    def __repr__(self) -> str:
        return f"Talent('{self.name}')"


class SkillsManager:
    """Main application class that manages technologies, skills, and talents."""

    def __init__(self):
        self.technologies: Dict[str, Technology] = {}
        self.skills: Dict[str, Skill] = {}  # key: "tech_name:skill_name"
        self.talents: Dict[str, Talent] = {}

    def add_technology(self, name: str) -> Technology:
        """Add a new technology. Returns existing if already present."""
        key = name.strip().lower()
        if key not in self.technologies:
            self.technologies[key] = Technology(name.strip())
        return self.technologies[key]

    def add_skill(self, skill_name: str, technology_name: str) -> Skill:
        """Add a new skill under a technology. Creates technology if needed."""
        tech = self.add_technology(technology_name)
        skill_key = f"{tech.name.lower()}:{skill_name.strip().lower()}"
        if skill_key not in self.skills:
            skill = Skill(skill_name.strip(), tech)
            self.skills[skill_key] = skill
        return self.skills[skill_key]

    def add_talent(self, name: str, employee_id: Optional[str] = None) -> Talent:
        """Add a new talent (employee)."""
        talent = Talent(name, employee_id)
        self.talents[talent.employee_id] = talent
        return talent

    def get_technology(self, name: str) -> Optional[Technology]:
        return self.technologies.get(name.strip().lower())

    def get_skill(self, skill_name: str, technology_name: str) -> Optional[Skill]:
        skill_key = f"{technology_name.strip().lower()}:{skill_name.strip().lower()}"
        return self.skills.get(skill_key)

    def list_technologies(self) -> List[Technology]:
        return list(self.technologies.values())

    def list_skills(self) -> List[Skill]:
        return list(self.skills.values())

    def list_talents(self) -> List[Talent]:
        return list(self.talents.values())


def print_menu():
    print("\n" + "="*50)
    print("  IT Skills Management System")
    print("="*50)
    print("1. Add Technology")
    print("2. Add Skill to Technology")
    print("3. Add Talent (Employee)")
    print("4. Assign Skill to Talent")
    print("5. List all Technologies & Skills")
    print("6. List all Talents")
    print("7. Show Talent Details")
    print("0. Exit")
    print("="*50)


def get_expertise_level() -> ExpertiseLevel:
    print("\nSelect expertise level:")
    for i, level in enumerate(ExpertiseLevel, 1):
        print(f"  {i}. {level}")
    while True:
        try:
            choice = int(input("Enter choice (1-4): "))
            if 1 <= choice <= 4:
                return list(ExpertiseLevel)[choice - 1]
            print("Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    manager = SkillsManager()

    # Optional: preload some sample data for demonstration
    print("Loading sample data...")
    manager.add_skill("Django", "Python")
    manager.add_skill("FastAPI", "Python")
    manager.add_skill("AWS Lambda", "Cloud")
    manager.add_skill("PostgreSQL", "Databases")
    print("Sample technologies and skills loaded.\n")

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter technology name: ").strip()
            if name:
                tech = manager.add_technology(name)
                print(f"Technology '{tech.name}' added/confirmed.")
            else:
                print("Name cannot be empty.")

        elif choice == "2":
            tech_name = input("Enter technology name: ").strip()
            skill_name = input("Enter skill name: ").strip()
            if tech_name and skill_name:
                skill = manager.add_skill(skill_name, tech_name)
                print(f"Skill '{skill.name}' added under '{skill.technology.name}'.")
            else:
                print("Both names are required.")

        elif choice == "3":
            name = input("Enter talent name: ").strip()
            if name:
                talent = manager.add_talent(name)
                print(f"Talent '{talent.name}' added with ID: {talent.employee_id}")
            else:
                print("Name cannot be empty.")

        elif choice == "4":
            talents = manager.list_talents()
            if not talents:
                print("No talents available. Add one first.")
                continue
            print("\nAvailable talents:")
            for i, t in enumerate(talents, 1):
                print(f"  {i}. {t.name} ({t.employee_id})")
            try:
                t_idx = int(input("Select talent number: ")) - 1
                talent = talents[t_idx]
            except (ValueError, IndexError):
                print("Invalid selection.")
                continue

            skills = manager.list_skills()
            if not skills:
                print("No skills available. Add some first.")
                continue
            print("\nAvailable skills:")
            for i, s in enumerate(skills, 1):
                print(f"  {i}. {s}")
            try:
                s_idx = int(input("Select skill number: ")) - 1
                skill = skills[s_idx]
            except (ValueError, IndexError):
                print("Invalid selection.")
                continue

            level = get_expertise_level()
            talent.assign_skill(skill, level)
            print(f"Assigned '{skill.name}' at {level} level to {talent.name}.")

        elif choice == "5":
            techs = manager.list_technologies()
            if not techs:
                print("No technologies yet.")
            else:
                print("\n--- Technologies & Skills ---")
                for tech in techs:
                    print(tech)
                    for skill in tech.skills:
                        print(f"    - {skill.name}")

        elif choice == "6":
            talents = manager.list_talents()
            if not talents:
                print("No talents yet.")
            else:
                print("\n--- Talents ---")
                for talent in talents:
                    print(talent)

        elif choice == "7":
            talents = manager.list_talents()
            if not talents:
                print("No talents available.")
                continue
            print("\nAvailable talents:")
            for i, t in enumerate(talents, 1):
                print(f"  {i}. {t.name}")
            try:
                t_idx = int(input("Select talent number: ")) - 1
                talent = talents[t_idx]
                print("\n" + str(talent))
                if talent.skills:
                    print("\nDetailed skills:")
                    for skill, level in talent.skills.items():
                        print(f"  - {skill.name} ({skill.technology.name}): {level}")
            except (ValueError, IndexError):
                print("Invalid selection.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
