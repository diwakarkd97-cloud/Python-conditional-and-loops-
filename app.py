# #Task  32.1:

# name = input("What is your name? ")
# Marks = float(input("What are your marks? "))
# if Marks >= 90:
#     Grade = "A"
# elif Marks >= 75 and Marks < 90:
#     Grade = "B" 
# elif Marks >= 50 and Marks < 75:
#     Grade = "C" 
# else:
#     Grade = "fail"

# print("Student Grade Report")
# print("----------------------")
# print("Name: ", name)
# print("Marks: ", Marks)
# print("Grade: ", Grade)


#Task 32.2:
# print("Multiplication Table ")
# print("----------------------")
# num = int(input("Enter a number: "))

# print("Enter a number: ", num)

# for i in range(1, 11):
#     if i==6:
#         break
#     print(num, "x", i, "=", num*i)


#Task 32.3:

print("Number Printing")
print("----------------------")
i = 1
while i <= 10:
    if i == 5:
        i += 1
        continue
    print("Numbers: ", i)
    i += 1

