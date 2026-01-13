questions = ("How many elements are there in the periodic table?", 'Largest eggs of an animal', "Most abundant gas in the air?")
options = (("A. 116", "B. 117", "C. 118", "D. 119"),
          ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
          ("A.Nitrogen", "B. Oxygen", "C. CO2", "D.Hydrogen"))

answers = ("C", "D", "A")
score = 0
guesses = []
q_num = 0
for q in questions: 
    print("---")
    print(q)
    for o in options[q_num]:
        print(o)
    guess = input("Enter A/B/C/D: ").upper()
    guesses.append(guess)
    if guess == answers[q_num]:
        score += 1
        print("You are correct!")
    else:
        print("You are wrong! The correct answer was: ", answers[q_num])
    q_num += 1
    
print("---Results---")
print("Answers:", " ".join(answers))
print("Your guesses:", " ".join(guesses))
percent = int(score / len(questions) * 100)
print(f"Score: {percent}%")
