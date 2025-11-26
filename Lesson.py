class Adam:
    def __init__(self, name, age):
        self.z = name
        self.x = age


    def only_name(self):
        return self.z

    def only_age(self):
        return self.x

Adam = Adam('Izat', 16)
print(Adam.only_name(),Adam.only_age())
