def ask():
    info_list = {}
    name = input("What is your name?\n")
    age = input("Your age?\n")
    dept = input("Which department are you in?\n")
    fac = input("What faculty are you under?\n")
    sch_name = input("What is the name of your school?\n")
    dob = input("Your date of birth in dd-mm-yyyy format?\n")

    print("required information has been documented.\n Here's a structured format of your info...\n")

    check_list = [
        name,
        age,
        dept,
        fac,
        sch_name,
        dob
    ]

    for index, data in enumerate(check_list):
        temp = data.strip()
        if data == "" or data is None:
            check_list[index] = "Empty"
    
    info_list["name"] = check_list[0]
    info_list["age"] = check_list[1]
    info_list["deptartment"] = check_list[2]
    info_list["faculty"] = check_list[3]
    info_list["Name of school"] = check_list[4]
    info_list["Date of birth"] = check_list[5]

    for key, value in info_list.items():
        print(f"{key}: {value}")


ask()

