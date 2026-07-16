##ROCK PAPER SCISSORS 
import random

print("Rock","Paper","Scissors")
user=input("Which one would you prefer?").lower()
print("User Chose:")
if user=="rock":
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    
elif user=="paper":
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    
else:print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")

rps=["rock","paper","scissors"]
answer=random.choice(rps)
print("Computer Chose: ")
if answer=="rock":
    
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    
elif answer=="paper":
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    
else:print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    
if user==answer :
    print("İt' s a tie !")

elif (user=="rock" and answer=="scissors") or\
( user=="scissors"and answer=="paper"      )or\
(user=="paper"and answer=="rock"):
    print("You win !")
else:print("Computer win!")