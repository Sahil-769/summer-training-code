class Student:
    def __init__(self):
      self.name=""
      self.roll_number=0
      self.marks={}
    def get_data(self):
        self.name=input("Enter the Name : ")
        self.roll_number=int(input("Enter the Roll : "))
        self.marks["English"]=int(input("Enter the English marks : "))
        self.marks["Science"]=int(input("Enter the Science marks : "))
        self.marks["Math"]=int(input("Enter the Maths marks : "))
    def calculate_percentage(self):
        total=sum(self.marks.values())
        percentage= total/3
        return percentage
    def display_data(self):
        print("\n---------Students Details------------")
        print("Name:",self.name)
        print("Roll Number",self.roll_number)
        print("Marks: ")
        for subject, mark in self.marks.items():
            print(subject," : ",mark)
        print("Percentage : ",self.calculate_percentage(),"%")
#main program
stud1=Student()
stud1.get_data()
stud1.display_data()