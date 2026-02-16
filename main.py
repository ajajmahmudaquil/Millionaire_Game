questions = [
    ["What does CPU stand for?", "Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Control Processing Unit", 2],
    ["Which planet is known as the Red Planet?", "Venus", "Mars", "Jupiter", "Saturn", 2],
    ["Which keyword is used to define a function in Python?", "function", "def", "define", "func", 2],
    ["Who wrote the play Romeo and Juliet?", "Charles Dickens", "William Wordsworth", "William Shakespeare", "Jane  Austen", 3],
    ["What is the largest ocean on Earth?", "Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean", 4],
    ["Which data type is used to store True or False in Python?", "int", "str", "bool", "float", 3],
    ["What is the chemical symbol for Gold?", "Go", "Au", "Gd", "Ag", 2],
    ["How many continents are there on Earth?", "5", "6", "7", "8", 3],
    ["Which gas do plants absorb from the atmosphere?", "Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen", 3],
    ["Which operator is used for exponentiation in Python?", "^", "**", "//", "%%", 2]
]

prizes = [100000, 320000, 400000, 450000,  500000, 1000000, 2000000, 3000000, 4000000, 5000000, 6000000]

i = 0 
for question in questions:
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")

    # Check whether the answer is correct or not
    a = int(input("Enter your answer. 1 for a, 2 for b, 3 for c, 4 for d\n"))
    if(question[5] == a):
        print("Correct Answer")
    else:
        print(f"Incorrect, the correct answer was {question[5]}")
        print("Better luck next time!")
        break 
    print(f"You won {prizes[i]}")
    i +=1  