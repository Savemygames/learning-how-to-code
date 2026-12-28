while True:
    questions :tuple[str] = (
        "Name a real programing language. " , 
        "What are variables used for in Python. ",
        "Which programing language is not interpreted. " ,
        "What is the must poplaur programing language. ")

    options :tuple = (
        ("A. Fastgo. " , "B. Goolang+++. " , "C. Rule++" , "D. Python") , 
        ("A. Variables are used to store data in a program or app. " , "B. Variables are used to remove data from a program or app" , "C. Variables are useless" , "D. Variables are to used to speed up apps and programs"),
        ("A. Python" , "B JavaScript" , "C. C++" , "D. PHP"),
        ("A. C++" , "B. Python" , "C. C#" , "D. Rust"))

    answers :tuple = ("D" , "A" , "C" , "B")

    Incorrect_answers :list[str] = []
    correct_answers :list[str] = []

    score :int = 0

    question_number :int = 0

    for question in questions:
        print()

        print(question)
        print()


        for option in options[question_number]:
            print(option)

        print()

        guess = input("Enter (A , B , C , D): ").upper()

        if guess == answers[question_number]:
            score += 1
            correct_answers.append(guess)
            print()
            print(F"You are correct {answers[question_number]} was the right answer. ")
        elif guess != answers[question_number]:
            Incorrect_answers.append(guess)
            print()
            print("Incorrect...")
            print(f"The right answer was {answers[question_number]}")

        print()
        
        question_number += 1

        if question_number >= len(questions):
            print("       RESULTS:       ")

            print()

            print(f"Incorrect answers: {Incorrect_answers}")

            print()

            print(f"correct answers: {correct_answers}")

            print()

            print(F"Your score was {int(round(score / len(questions) * 100 , 2))}% ")


    print()

    choice :str = input("Do you want to keep playing or close the program. To keep playing type play or press enter. To stop playing type close. ").capitalize()

    print()
    
    if choice == "Play" or choice == "":
        print("Restarting.. program. ")
        continue
    elif choice == "Close":
        print("Closing.. program. ")
        break
    