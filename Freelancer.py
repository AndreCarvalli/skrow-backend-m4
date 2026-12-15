from User import User

class Freelancer(User):
    def __init__(self, name, role):
        super().__init__(name)
        self.role = role
        self.projects = []

    def add_to_project(self, project):
        if project not in self.projects:
            self.projects.append(project)
            project.add_freelancer(self)


