
class Project:
    def __init__(self, name):
        self.name = name
        self.freelancers = []

    def add_freelancer(self, freelancer): #Add a freelancer object
        self.freelancers.append(freelancer)

   
