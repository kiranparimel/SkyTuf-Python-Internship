# Project 3: Create a Quiz Game using Python.

questions = [
    {
        "question": "1. Which language is used for Python programming?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },

    {
        "question": "2. Which function is used to display output?",
        "options": ["A. input()", "B. print()", "C. show()", "D. display()"],
        "answer": "B"
    },

    {
        "question": "3. Which symbol is used for comments?",
        "options": ["A. @", "B. $", "C. #", "D. &"],
        "answer": "C"
    },

    {
        "question": "4. Which data type stores multiple values?",
        "options": ["A. List", "B. Integer", "C. Float", "D. Boolean"],
        "answer": "A"
    },

    {
        "question": "5. Which loop is used to repeat statements?",
        "options": ["A. if", "B. for", "C. break", "D. return"],
        "answer": "B"
    }
]

score = 0

print("================================")
print("       WELCOME TO QUIZ GAME")
print("================================")

name = input("Enter your name: ")

print("\nHello", name)
print("Answer all 5 questions.\n")

for q in questions:

    print(q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer: ").upper()

    if answer == q["answer"]:
        print("Correct Answer!\n")
        score += 1

    else:
        print("Wrong Answer!")
        print("Correct answer:", q["answer"], "\n")

print("================================")
print("           QUIZ RESULT")
print("================================")

print("Student Name:", name)
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)
print("Total Score:", score, "/", len(questions))

if score >= 4:
    print("Excellent Performance!")

elif score >= 3:
    print("Good Performance!")

else:
    print("Keep Practicing!")