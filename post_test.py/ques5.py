try:
    filename = input("Enter the filename: ")
    with open(filename, 'r') as file:
        data = file.readlines()
        if len(data) == 0:
            print("File is empty!")
        else:
            print("total lines:", len(data))
except FileNotFoundError:
    print("file does not exist")
finally:
    print("operation completed!")