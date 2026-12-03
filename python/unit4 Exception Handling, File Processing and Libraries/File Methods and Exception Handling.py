try:
    f = open("student.txt", "r")
    print(f.read())
    f.seek(0)
    print(f.readline())
    f.seek(0)
    print(f.readlines())
    print("Position:", f.tell())
    print("File Name:", f.name)
    print("File Mode:", f.mode)
    f.close()
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission denied")
else:
    print("File read successfully")
finally:
    print("File operation completed")