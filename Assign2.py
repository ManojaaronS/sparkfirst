# Python Video 11 - 21 Topics sample program
class Student:
    def __init__(self, name, age, **marks): # Class,Method, Constructors, args, kwargs
        self.iname = name
        self.iage = age
        self.imarks = marks
        print("Name :", self.iname)
        print("AGE  :", self.iage)
    def display(self):                           # For loop with dictionaries
        print("\n----- Subject and details ------ \n")
        for k,v in self.imarks.items():
            print(f"Subject : {k.upper()} \nMarks   : {v}")
    def valdtn(self):                         # IF condition & aggregation
        print("\n----- Total and Grade ------ \n")
        total = sum (self.imarks.values())
        print(f" Total Obtained : {total}")
        if int(total) >= 175:
            print(' Your got Grade : A')
        else:
            print(' Your got Grade : B')
    def dict_disp(self):                        # Slice exmaples
        dict_kval = ("City","Chenai","Street",5, "Area",1,6,9,3)
        print("\n----- Slice in example  ------ \n")
        print(dict_kval[1:3])
        print(dict_kval[2::2])
        print(dict_kval[:-5])
s1 = Student("Shanvi", 21, English=87, Tamil=96, Maths=88)
s1.display(), s1.valdtn(), s1.dict_disp()                # Object