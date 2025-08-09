import random
print("Let's play a little game, shall we?")
print("I'm sure you've played this before")
print("We will play Rock, Paper, Scissors")
def play():
  print("What difficulty would you like to play?")
  print("Easy(1), or Hard(2)")
  difficulty = int(input("Please type one option: "))
  if difficulty == 1:
      print("You have chosen Easy")
      print("We will play 1 round")
      print("Ready?")
      print("Rock, Paper, Scissors")
      choice = input("Please type one option (Case sensitive): ")
      aichoice = random.choice(["Rock", "Paper", "Scissors"])
      print("3, 2, 1, ")
      print("You chose", choice)
      print("Ai chose", aichoice)
      if choice == aichoice:
        print("It's a tie!")
      if choice == "Rock" and aichoice == "Paper":
        print("You lose!")
      if choice == "Rock" and aichoice == "Scissors":
        print("You win!")
      if choice == "Paper" and aichoice == "Rock":
        print("You win!")
      if choice == "Paper" and aichoice == "Scissors":
        print("You lose!")
      if choice == "Scissors" and aichoice == "Rock":
        print("You lose!")
      if choice == "Scissors" and aichoice == "Paper":
        print("You win!")
  if difficulty == 2: 
    print("You have chosen Hard")
    print("We will play 1 round")
    print("Ready?")
    print("Rock, Paper, Scissors")
    choice = input("Please type one option (Case sensitive): ")
    aichoice = "" # Initialize aichoice
    if choice == "Rock":
      aichoice = "Paper"
    elif choice == "Paper":
      aichoice = "Scissors"
    elif choice == "Scissors":
      aichoice = "Rock"
    else:
      print("Invalid choice. Please choose Rock, Paper, or Scissors.")
      return  # Exit the function if the choice is invalid
    print("3, 2, 1, ")
    print("You chose", choice)
    print("Ai chose", aichoice)
    if choice == aichoice:
      print("It's a tie!")
    if choice == "Rock" and aichoice == "Paper":
      print("You lose!")
    if choice == "Rock" and aichoice == "Scissors":
      print("You win!")
    if choice == "Paper" and aichoice == "Rock":
      print("You win!")
    if choice == "Paper" and aichoice == "Scissors":
      print("You lose!")
    if choice == "Scissors" and aichoice == "Rock":
      print("You lose!")
    if choice == "Scissors" and aichoice == "Paper":
      print("You win!")
    print("Would you like to play again?")
    print("Yes(1), or No(2)?")
    again = int(input("Please type one option: "))
    if again == 1:
      play()
    if again == 2:
      print("Thank you for playing!")
      exit()
play()
