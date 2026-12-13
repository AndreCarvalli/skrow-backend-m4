from  Project import Project
class Freelancer:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.projects = []

    def add_to_project(self, project):
        self.projects.append(project)
        project.add_freelancer(self)

# Testing the code
event_app = Project("izLit Events")
house_hunting = Project("CribHunt")


andrew = Freelancer("Andre Carvalli", "FrontEnd Engineer")
maya = Freelancer("Maya Jenkins", "Backend Eng..")

# adding andrew to project
andrew.add_to_project(event_app)
maya.add_to_project(event_app)
andrew.add_to_project(house_hunting)

# check for projects
print(f"Andrew ({andrew.role}) Is in these projects")
for index, project in enumerate(andrew.projects):
    print(f"{index+1}. {project.name}")

# Checking for freelancers in a project
print(f"In events app there are : {len(event_app.freelancers)} freelancers, namely: ")
for index, freelancer in enumerate(event_app.freelancers):
    print(f"{index+1}. {freelancer.name}")
