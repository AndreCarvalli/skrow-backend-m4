import argparse
from  Project import Project
from User import User
from storage import save

class Freelancer(User):
    def __init__(self, name, role):
        super().__init__(name)
        self.role = role
        self.projects = []

    def add_to_project(self, project):
        self.projects.append(project)
        project.add_freelancer(self)


# CLI COMMAND TO ADD TO PROJECT
def add_freelancer_to_project(args):

    #Fetch the saved freelancers from imported save function
    freelancers = save(args.name, args.role, args.project)

    project = Project(args.project)
    for item in freelancers:
        freelancer = Freelancer(item["name"],item["role"])
        freelancer.add_to_project(project) 

    # This does not read data from the saveddatajson
    for freelancer in project.freelancers:
        print(f"{freelancer.name}-{freelancer.role} has been assigned to: {project.name}")


parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(required=True)

freelancer_parser = subparsers.add_parser("add_role", help="Add freelancer to project")
freelancer_parser.add_argument("name")
freelancer_parser.add_argument("role")
freelancer_parser.add_argument("project")
freelancer_parser.set_defaults(func=add_freelancer_to_project)

args = parser.parse_args()
args.func(args)


# # Testing the code
# event_app = Project("izLit Events")
# house_hunting = Project("CribHunt")

# andrew = Freelancer("Andre Carvalli", "FrontEnd Engineer")
# maya = Freelancer("Maya Jenkins", "Backend Eng..")


# # adding andrew to project
# andrew.add_to_project(event_app)
# maya.add_to_project(event_app)
# andrew.add_to_project(house_hunting) 

# # check for projects
# print(f"Andrew ({andrew.role}) Is in these projects")
# for index, project in enumerate(andrew.projects):
#     print(f"{index+1}. {project.name}")

# # Checking for freelancers in a project
# print(f"In events app there are : {len(event_app.freelancers)} freelancers, namely: ")
# for index, freelancer in enumerate(event_app.freelancers):
#     print(f"{index+1}. {freelancer.name}")


# print(andrew.name)


