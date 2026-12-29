questions = [
    {
        "question": "1. Which language is used for AI and Machine Learning?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "2. Which data type stores True or False?",
        "options": ["A. Integer", "B. String", "C. Boolean", "D. Float"],
        "answer": "C"
    },
    {
        "question": "3. Which keyword is used to define a function?",
        "options": ["A. function", "B. define", "C. fun", "D. def"],
        "answer": "D"
    },
    {
        "question": "4. Which symbol is used for comments in Python?",
        "options": ["A. #", "B. //", "C. <!--", "D. **"],
        "answer": "A"
    },
    {
        "question": "5. Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. display()", "D. show()"],
        "answer": "B"
    }
]


def run_quiz():
    score = 0

    print("\n================================")
    print("       PYTHON QUIZ APPLICATION")
    print("================================")

    name = input("\nEnter your name: ")

    for question in questions:
        print("\n" + question["question"])

        for option in question["options"]:
            print(option)

        answer = input("\nEnter your answer (A/B/C/D): ").upper()

        while answer not in ["A", "B", "C", "D"]:
            print("Invalid choice! Please enter A, B, C or D.")
            answer = input("Enter your answer: ").upper()

        if answer == question["answer"]:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct answer:", question["answer"])

    total = len(questions)
    percentage = (score / total) * 100

    print("\n================================")
    print("           QUIZ RESULTS")
    print("================================")
    print("Student Name:", name)
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Final Score:", str(percentage) + "%")

    if percentage >= 80:
        print("Performance: Excellent!")
    elif percentage >= 50:
        print("Performance: Good!")
    else:
        print("Performance: Keep Practicing!")

    print("\nThank you for participating!")


if __name__ == "__main__":
    run_quiz()