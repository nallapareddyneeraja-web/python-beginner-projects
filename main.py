name = input("Enter student name: ")
m1 = int(input("Enter subject 1 marks: "))
m2 = int(input("Enter subject 2 marks: "))
m3 = int(input("Enter subject 3 marks: "))
m4 = int(input("Enter subject 4 marks: "))
m5 = int(input("Enter subject 5 marks: "))
total = m1 + m2 + m3 + m4 + m5
percentage = total / 5
print("\n----- student result -----")
print("Name:", name)
print("Total:", total)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage>= 75:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 35:
    print("Grade: D")
else:
    print("Grade: Fail")            
        
