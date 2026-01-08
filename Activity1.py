class IOString():
    def __init__(self):
        self.strl = ""

    def get_string(self):
        self.strl = input("Enter String : ")

    def print_string(self):
        print("Result is :", self.strl.upper())

strl = IOString()

strl.get_string()
strl.print_string()