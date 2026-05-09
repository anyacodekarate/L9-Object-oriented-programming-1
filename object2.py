class student :
    school="elpro"
    def __init__(self,name,grade):
        self.name=name
        self.grade=grade
    def display(self):
        print("I am",self.name)
        print("I am in",self.grade)

ob=student("ANYA",8)
ob.display()
ob2=student("AAhana",12)
ob2.display()
print(ob.school)
print(ob2.school)