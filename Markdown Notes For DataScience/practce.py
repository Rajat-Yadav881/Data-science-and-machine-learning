class Hello:
    def __init__(self, id):
        self.id = id

    def greet(self):
        print(self.id)

hello = Hello(34562)    
str(hello.greet())

