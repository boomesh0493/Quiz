import random
def generate_question():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    op = random.choice(["+", "-", "*"])
    question = f"What is {a} {op} {b}?"
    if op == "+":
        correct = a + b
    elif op == "-":
        correct = a - b
    else:
        correct = a * b
    options = [correct]
    while len(options) < 4:
        wrong = correct + random.randint(-10, 10)
        if wrong != correct:
            options.append(wrong)
    random.shuffle(options)
    option_labels = ["A", "B", "C", "D"]
    option_dict = {}
    for i in range(4):
        option_dict[option_labels[i]] = options[i]
    for key, value in option_dict.items():
        if value == correct:
            answer = key
    return question, option_dict, answer
def run_quiz():
    score = 0
    total = 5
    print("Welcome to Auto Quiz Game!\n")
    for i in range(1, total + 1):
        q, options, ans = generate_question()
        print(f"Q{i}. {q}")
        for key, value in options.items():
            print(f"{key}. {value}")
        user_answer = input("Enter your answer (A/B/C/D): ").upper()
        if user_answer == ans:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer is {ans}\n")
    accuracy = (score / total) * 100
    print("Quiz Completed!")
    print(f"Score: {score}/{total}")
    print(f"Accuracy: {accuracy:.2f}%")
    if accuracy >= 80:
        print("Rank: Excellent")
    elif accuracy >= 50:
        print("Rank: Good")
    else:
        print("Rank: Average")
if __name__ == "__main__":
    run_quiz()
