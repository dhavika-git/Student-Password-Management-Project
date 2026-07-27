'''
Teacher:
1. Add student
2. view all student
3. check result
4. exit           '''




import json


# Load existing data
try:
   with open("students.json", "r") as file:
       Student = json.load(file)
except FileNotFoundError:
   Student = {}




while True:
   print("\n Student management system ")
   print("\n 1. Add student details \n 2. View Student \n 3. Check Result \n 4. Exit")


   choice = input("Choose the option: ")


   if choice == "1":
       name = input("Student Name: ")
       marks = int(input("Student Marks: "))
       Student[name] = marks


       with open("students.json", "w") as file:
           json.dump(Student, file)




       print(f"Student name: {name}, Marks: {marks}, is succesfully added.")




   elif choice == "2":
       name = input("Student Name: ")
      
       if name in Student:
           print("Details: ", name,":" , marks)
          
       else:
           print(" Student not found.")
       print("Invalid input")
      
   elif choice == "3":
       name = input("Student Name: ")


       if name in Student:
           marks = Student[name]
           if marks >= 60:
               print("Pass")
           else:
               print("Fail")


       else:
           print("Student not found")


   elif choice == "4":
       print("Exiting..")
       break


'''___________________________________________________________________'''
'''
Password management programe
1. dictonary
2. loop
3. condition
4. module : random
5. file handling       '''


import json
try:
   with open ("Cridentials.json", "r") as file:
       Cridentials = json.load(file)
except FileNotFoundError:
   Cridentials = {}




print("\nPassword management system")
print("\n 1. Sign In \n 2. Login In \n 3. Change Passsword ")
choice = input("Choose option: ")


if choice == "1":
   print("Enter the details")
   User_Name = input("User Name: ")
   Password = input("Password: ")


   Cridentials[User_Name] = Password


   with open ("Cridentials.json", "w") as file:
       json.dump(Cridentials, file)


   print(" Account created successfully. Thankyou!")


elif choice == "2":
   print("Enter the details")
   User_Name = input("User Name: ")
   Password = input("Password: ")


   if User_Name in Cridentials and Cridentials[User_Name] == Password:
       print(" Login successful.")
   else:
       for i in range (0,2):
          
           print("Try again")
           User_Name = input("User Name: ")
           Password = input("Password: ")
           if i == 1:
               print("3 attampts are done. plz try later!")


else :
   choice == "3"
   print("Enter the details")
   User_Name = input("User Name: ")
   Password = input("Password: ")


   if User_Name in Cridentials and Cridentials[User_Name] == Password:
       new_password = input('Enter New Password: ')


       Cridentials[User_Name] = new_password
   with open("Cridentials.json", "w") as file:
       json.dump(Cridentials, file)
