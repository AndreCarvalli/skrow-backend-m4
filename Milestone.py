# from Project import Project

class Milestone:

    all_milestones = []

    def __init__(self, name):
        self.name = name 
        self._project = None
        Milestone.all_milestones.append(self)

    @property
    def project(self):
        return self._project

    @project.setter
    def project(self, value):
        self._project = value

    