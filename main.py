


questions=("What is operation system soul",
          "Which operation system safer",
          "what injection is called when user can enter sql query")

options=(("A Windows","B MAC","C LINUX","D Kernal"),
         ("A Windows","B MAC","C LINUX","D Kernal"),
         ("A SQL injection","B API injection","C User injection","D Kernal"),())


questionAnswer=("D","C","A")
guesses=[]
score=0
question_num=0

for question in questions:
    print("--------------------")
    print (question)
    for option in options[question_num]:
        print(option)

    guess=input("Enter your guess :").upper()
    guesses.append(guess)
    if guess==questionAnswer[question_num]:
        score+=1
        print("Your guess is correct")
    else:
        print("Your guess is wrong")
        print(f"The correct answer is {questionAnswer[question_num]}")



    question_num+=1


print("---------------")
print("      Result   ")
print("---------------")

print("Ans")
for ans in questionAnswer:
    print(ans,end=" ")

print()
print("Guesses")
for guess in guesses:
    print(guess,end=" ")

print()
score=int(score/len(questions)*100)
print(f"Your score is {score}%")
