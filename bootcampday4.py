
import random
 
"""import bootcampday4module


numbers=random.randint(1,10 )

print(numbers)
print(bootcampday4module.my_favorite_number)
"""
"""""
random_number0to=random.random( )## its already written 0 to 1 thats why we' re not gonna write anything in brackets
## u can also add math operation end of the bracket 
print(random_number0to)
"""""
#float_random_numbers=random.uniform(1,10)
#print(float_random_numbers)

#answer=random.randint(0,1)

#if answer==0:
 #  print("Tails ") 
#else:
#  print("Heads")

## -LISTS-
"""""
Cities_of_Turkey=["Izmır","Ankara","Istanbul","Bursa","Eskişehir","Mardin"]##in this list I can call my one of that city by indexes line 
Cities_of_Turkey[0]="Buca"## u can also edit your index's data 
##. append() you can add new data in the index 
Cities_of_Turkey.append("Gediz")
print(Cities_of_Turkey[-1])
Cities_of_Turkey.extend(["Konya","Amasya","Muğla "])
print(Cities_of_Turkey)
"""

#random_index=random.randint(0,5)
#print(Cities_of_Turkey[random_index]) 

### CHANCE SIMULATOR
"""""
names=["Arslan","Memmed","Bora","Ahmet","Demirkan"]
random_names=random.choice(names)
print(random_names)"""""
"""""
## for not getting index error just test your length with len print(len(Cities_of_Turkey))
Cities_of_Turkey=["Izmır","Ankara","Istanbul","Bursa","Eskişehir","Mardin"]
print(len(Cities_of_Turkey))#---> it is 6 
num_of_cities=len(Cities_of_Turkey)# ---> 6 

print(Cities_of_Turkey[num_of_cities-1])#---> 5 
"""
##ROCK PAPER SCISSORS 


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




    
    

