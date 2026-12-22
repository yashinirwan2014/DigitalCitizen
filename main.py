import pandas as pd

QUESTIONS = [
    ("What is a digital footprint?",
     ["Only profile pictures", "Records left by online activity", "Only public posts"], 1),
    ("What should you do before sharing a surprising message?",
     ["Forward it immediately", "Check reliable sources", "Assume it is true"], 1),
    ("Which is a safer password habit?",
     ["Reuse one password", "Use a different password for each account", "Share it with friends"], 1),
    ("What is phishing?",
     ["A fake message used to steal information", "A type of printer", "A network cable"], 0),
    ("What is netiquette?",
     ["Rules for good behaviour online", "A computer virus", "A search engine"], 0)
]


def save_score(score):
    try:
        history = pd.read_csv("quiz_history.csv")
    except FileNotFoundError:
        history = pd.DataFrame(columns=["Score", "Total"])

    new_row = pd.DataFrame([[score, len(QUESTIONS)]],
                           columns=["Score", "Total"])
    history = pd.concat([history, new_row], ignore_index=True)
    history.to_csv("quiz_history.csv", index=False)


def start_quiz():
    score = 0

    for number, question in enumerate(QUESTIONS, 1):
        print("\n", number, question[0])
        for option_number, option in enumerate(question[1], 1):
            print(option_number, option)

        choice = int(input("Answer number: ")) - 1
        if choice == question[2]:
            print("Correct answer.")
            score = score + 1
        else:
            print("Correct answer:", question[1][question[2]])

    print("Your score:", score, "/", len(QUESTIONS))
    save_score(score)


def show_history():
    try:
        history = pd.read_csv("quiz_history.csv")
        print(history)
    except FileNotFoundError:
        print("No quiz history is available.")


def main():
    while True:
        print("\nDIGITAL CITIZEN")
        print("1. Start quiz")
        print("2. View history")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            start_quiz()
        elif choice == "2":
            show_history()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
