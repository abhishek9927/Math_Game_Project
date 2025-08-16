import random 
import time 

def generate_question(level):
    if level == "easy":
        a, b = random.randint(1, 20), random.randint(1, 20)
        operator = random.choice(["+", "-"])
    elif level == "medium":
        a, b = random.randint(10, 50), random.randint(5, 30)
        operator = random.choice(["+", "-", "*", "/"])
    else: 
        a, b = random.randint(20, 100), random.randint(2, 20)
        operator = random.choice(["+", "-", "*", "/"])
        if operator == "/":
            a = a * b

    question = f"{a} {operator} {b}"
    correct_answer = round(eval(question), 2)
    return question, correct_answer

def math_game():
    print("Welcome to the Math Challenge Game!") 
    print("Test your math skills with real-time problems.")

    while True:
        level_input = input("choose difficulty (easy/Medium/Hard):").lower()
        if level_input in ["easy", "medium", "hard"]:
            break
        else:
            print("invalid choice. Please choose Easy, Medium or Hard.")


    score = 0
    lives = 3
    total_questions = 0
    correct_answers = 0

    print("\n You have 3 lives. Each wrong answer loses one. Try to score as much as posssible!\n") 

    while lives > 0:
        total_questions += 1
        question, answer = generate_question(level_input)

        print(f"Question {total_questions}: {question}")
        start_time = time.time()

        try:
            user_input = input("Your Answer: ")
            time_taken = time.time() - start_time 
            if time_taken > 15:
                print("Too slow! You took more than 15 seconds. ")
                lives -= 1
                continue

            user_answer = float(user_input)

            if round(user_answer, 2) == answer:
                print("Corrrect!\n")
                score += 10
                correct_answers += 1
            else:
                print(f"Incorrect. Correct Answer was: {answer}\n")
                lives -= 1

        except ValueError:
            print("Invalid input. Please enter a number. \n") 
            lives -= 1


    print("Game over!") 
    print("Your Report:")
    print(f" Correct Answers: {correct_answers}")
    print(f" Wrong/Timeouts: {total_questions - correct_answers}")
    print(f"Final Score: {score}")
    print("Keep practicing and back stronger!")


if __name__ == "__main__":
    math_game()                                   
