class User:
    def __init__(self, id):
        self._id = id

    @property
    def id(self):
        return self._id

u1 = User(101)
print("ID:", u1.id)
