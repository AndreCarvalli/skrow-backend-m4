Skrow is a platform that allows clients and freelancers to create projects 
and handle payments per milestone basis through the platform. A User can create a project and add other users to the project.

#One to many relationship
For this code base, one to many relationship exists between project and milestone. 
One project has many milestones and many milestones belong to a single project

#Many to Many relationship
For this project many Projects have many freelancer and many freelancers can belong to many projects.

#Inheritance 
There exists a User class in the project which is the parent for the Freelancer and Client classes. Freelancer 
class inherits from User class