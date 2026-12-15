import argparse

from Milestone import Milestone

class Project:
    def __init__(self, name):
        self.name = name
        self.freelancers = []

    def add_freelancer(self, freelancer): #Add a freelancer object
        self.freelancers.append(freelancer)

    def milestones(self):
        for milestone in Milestone.all_milestones:
            print(milestone.name)

    def add_milestone(self, milestone):
        milestone.project = self

# def add_milestone_to_project(args):


escrow = Project("Escrow")
m1 = Milestone("UX Design")
m2 = Milestone("UI Prototyping")

escrow.add_milestone(m1)
escrow.add_milestone(m2)

escrow.milestones()

   
