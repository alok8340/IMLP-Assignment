# Creating a text file and writing five records

f = open("students.txt", "w")

f.write("101 Rahul 85\n")
f.write("102 Aman 90\n")
f.write("103 Rohit 78\n")
f.write("104 Raj 88\n")
f.write("105 Mohan 92\n")

f.close()

# Appending two more student records

f = open("students.txt", "a")

f.write("106 Sohan 80\n")
f.write("107 Karan 95\n")

f.close()

# Reading the complete file line by line

f = open("students.txt", "r")

print("Student Records:")

for line in f:
    print(line, end="")

f.close()