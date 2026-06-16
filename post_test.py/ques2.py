class person:
    def walk(self):
        print("I am walking")
    def talk(self):
        print("I am talking")
class teacher(person):
    def teach(self):
        print("I am teaching")
class student(person):
    def study(self):
        print("I am studying")

t=teacher()
t.walk()
t.talk()
t.teach()

s=student()
s.walk()
s.talk()
s.study()