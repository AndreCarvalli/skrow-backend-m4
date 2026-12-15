import os

from Freelancer import Freelancer
from Project import Project
from Milestone import Milestone
from storage import load_data, save_data


# Load saved records
data = load_data()

freelancers = {}
projects = {}


# Recreate freelancers
for item in data["freelancers"]:
    freelancer = Freelancer(item["name"], item["role"])
    freelancers[item["name"]] = freelancer


# Recreate projects
for name in data["projects"]:
    projects[name] = Project(name)


# Restore freelancer-project relationships
for project_name, details in data["projects"].items():
    for name in details["freelancers"]:
        if name in freelancers:
            freelancers[name].add_to_project(
                projects[project_name]
            )

    # Restore project milestones
    for milestone_name in details["milestones"]:
        milestone = Milestone(milestone_name)
        projects[project_name].add_milestone(milestone)



def create_freelancer():
    name = input("Enter freelancer name: ")
    role = input("Enter freelancer role: ")

    if name in freelancers:
        print("Freelancer already exists!")
        return

    freelancer = Freelancer(name, role)
    freelancers[name] = freelancer

    data["freelancers"].append({
        "name": name,
        "role": role
    })

    save_data(data)
    print("Freelancer created successfully!")


def create_project():
    name = input("Enter project name: ")

    if name in projects:
        print("Project already exists!")
        return

    project = Project(name)
    projects[name] = project
    data["projects"][name] = {
        "freelancers": [],
        "milestones": []
    }

    save_data(data)

    print("Project created successfully!")


def add_milestone():
    project_name = input("Enter project name: ")

    if project_name not in projects:
        print("Project not found!")
        return

    milestone_name = input("Enter milestone name: ")
    project = projects[project_name]
    milestone = Milestone(milestone_name)
    project.add_milestone(milestone)
    data["projects"][project_name]["milestones"].append(
        milestone_name
    )

    save_data(data)
    print(f"Milestone added to {project_name} successfully!")


def assign_freelancer():
    name = input("Enter freelancer name: ")
    project_name = input("Enter project name: ")

    if name not in freelancers:
        print("Freelancer not found!")
        return

    if project_name not in projects:
        print("Project not found!")
        return

    freelancer = freelancers[name]
    project = projects[project_name]

    if project in freelancer.projects:
        print("Freelancer already assigned!")
        return

    freelancer.add_to_project(project)
    data["projects"][project_name]["freelancers"].append(name)
    save_data(data)
    print(f"{name} assigned to {project_name} successfully!")



def show_freelancers():
    project_name = input("Enter project name: ")

    if project_name not in projects:
        print("Project not found!")
        return

    project = projects[project_name]
    print(f"\nFreelancers in {project.name}:")

    if not project.freelancers:
        print("No freelancers assigned.")
        return

    for index, freelancer in enumerate(project.freelancers):
        print(
            f"{index + 1}. {freelancer.name} - {freelancer.role}"
        )


def show_milestones():
    project_name = input("Enter project name: ").strip()

    if project_name not in projects:
        print("Project not found!")
        return

    project = projects[project_name]

    print(f"\nMilestones in {project.name}:")

    if not project.project_milestones:
        print("No milestones found.")
        return

    for index, milestone in enumerate(project.project_milestones):
        print(f"{index + 1}. {milestone.name}")


def show_freelancer_projects():
    name = input("Enter freelancer name: ")

    if name not in freelancers:
        print("Freelancer not found!")
        return

    freelancer = freelancers[name]
    total_projects = len(freelancer.projects)

    print(f"\n{freelancer.name} is assigned to {total_projects} project(s).")

    if total_projects > 0:
        print("Projects:")

        for index, project in enumerate(freelancer.projects):
            print(f"{index + 1}. {project.name}")


while True:

    os.system("clear")

    print("\n == S`KROW MENU ==")
    print("0. Create a freelancer")
    print("1. Create a project")
    print("2. Add Milestone to Project")
    print("3. Assign Freelancer to Project")
    print("4. Show Freelancers in project")
    print("5. Show Milestones in project")
    print("6. Show Projects assigned to a freelancer")
    print("7. Exit Code")

    user_choice = input("\nSelect an option from 0-6: ").strip()

    if user_choice == "0":
        create_freelancer()

    elif user_choice == "1":
        create_project()

    elif user_choice == "2":
        add_milestone()

    elif user_choice == "3":
        assign_freelancer()

    elif user_choice == "4":
        show_freelancers()

    elif user_choice == "5":
        show_milestones()

    elif user_choice == "6":
        show_freelancer_projects()

    elif user_choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")

    input("\nPress Enter to continue...")
