import os
filename = "employees.txt"
with open(filename, 'w') as file:
    file.write("khyati -500000\n")
    file.write("manvi -600000\n")
    file.write("gouri-700000\n")
    file.write("Boby Brown -800000\n")
    file.write("ishita -900000\n")
    print("initial file data:")
with open(filename, "r")  as file:
    print(file.read())
with open (filename,"a") as file:
    file.write("kanak -1000000\n")
    file.write("mahi -1100000\n")
    print("updated file data:")
with open(filename, "r") as file:
    print(file.read())
if os.path.exists(filename):
    print("file exists")
os.remove(filename)
print("file deleted")