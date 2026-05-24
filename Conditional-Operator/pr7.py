marks = eval(input("Enter marks: "))
attendance = eval(input("Enter attendance percentage: "))
sports = input("Sports certificate (yes/no): ")

if marks < 50:
    print("Failed")

elif marks >= 85 and attendance >= 90:
    print("Scholarship Approved")

elif marks >= 70 and attendance >= 95 and sports == "yes":
    print("Scholarship Approved")

else:
    print("Scholarship Not Approved")