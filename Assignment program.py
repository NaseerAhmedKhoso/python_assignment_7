name=input("Enter Name:")
age=int(input("Enter age:"))
score=int(input("Enter exam score:"))
income=int(input("Enter family income:"))

if age<16:
    print(name,"Sorry,too young")
else:
    print()

if score<60:
    print(name,"Your Exam score too low")
else:
    print()

if age>=16 and score>=60:
    if income<30000:
        print(name,"Admitted with full scholarship")
    elif income<790000:
        print(name,"Admitted with parial scholarship")
    elif income>=80000:
        print(name,"Admitted without scholarship")
else:
    print()