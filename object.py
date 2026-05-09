class student :
    name="Penguin"
    grade=10

    def introduction(self):
        print("HI I AM PENGUIN")
        print("I AM IN 10TH GRADE")
    def display(self):
        print("I am",self.name)
        print("I am in",self.grade)

ob=student()
ob.introduction()
ob.display()

