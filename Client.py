# inherit from class users
from User import User

class Client(User):
    def __init__(self, name):
        super().__init__(name)


safaricom = Client("Safaricom")

print(safaricom.name)