eaext = True

def score_grader():
    print("Welcome to score grader!\n You enter your numeric scores and receive the grade according to our standards")

    global next
    while(next):
        score = float(input("Input numerical score (0-100): "))

        val = grade(score)
        print(f"The grade for {score} is {val}")

        again = input("Do you want to grade another score? (y/n)")
        confirm = again.lower().strip()
        if confirm == "y" or confirm == "yes":
            score_grader()
        elif confirm == "n" or confirm == "no":
            next = False
            print("that is all for now!")



def grade(score):
    if score <= 100 and score >= 70:
        return "A"
    elif score <= 69 and score >= 60:
        return "B"
    elif score <= 59 and score >= 50:
        return "C"
    elif score <= 49 and score >= 45:
        return "D"
    elif score <= 44 and score >= 40:
        return "E"
    elif score <= 39:
        return "F"
    else:
        return "out of bounds"

score_grader()
