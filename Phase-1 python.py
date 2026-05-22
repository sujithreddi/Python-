file = open("sample_input.txt", "r")

data = file.readlines()

for line in data:

    if "Name" in line:
        print("Employee Name:", line.split(":")[1].strip())

    elif "Department" in line:
        print("Department:", line.split(":")[1].strip())

    elif "Project" in line:
        print("Project:", line.split(":")[1].strip())

    elif "Location" in line:
        print("Location:", line.split(":")[1].strip())

    elif "Experience" in line:
        print("Experience:", line.split(":")[1].strip())

file.close()