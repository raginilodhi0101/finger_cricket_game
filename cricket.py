print("Welcome to Finger Cricket Game!!!") 
#instructions
a = int(input('if you know the rules than enter "1" otherwise enter "0" : '))
if a != 1 or a != 0:
    print("Enter only 1 or 0!!")
elif a == 1:
    print("Alright we can start playing :)")
elif a ==0:
    print ("1. Two players play the game.")
    print ("2. Each player enters a number from **1 to 6**.")
    print ("3. If the numbers are **different**, the batsman scores runs equal to their number..")
    print ("4. If the numbers are **same**, the batsman is **OUT**.")
    print ("5. After getting out, players **switch roles**.")
    print ("6. The second player must **score more than the first player to win**. 🏏")
    print(" ")
    print("Alright we can start playing :)")
else:
    print("Enter number '0' & '1' only")

#starting the game 
print ("You will do batting first ") 

#player batting

import random


player_score = 0
while True:
    comp = random.randint(1,6)
    player = int(input("Enter number between 1 and 6:"))
    

    if (player<1 or player >6):
        print("Enter number between 1 and 6 only!!")
    
    elif (player==comp):
        print("Computer chooses:",comp)
        print(" ")
        print("You are OUT!!")
        print("Your total score is:",player_score)
        print("Now computer will do batting!!")
        print(" ")
        break
        
    else:
        print("Computer chooses:",comp)
        player_score +=  player
        print("Your current score is:",player_score)
        
#computer battting

import random


comp_score = 0
while True:
    comp2 = random.randint(1,6)
    player2 = int(input("Enter number between 1 and 6:"))
    

    if (player2<1 or player2 >6):
        print("Enter number between 1 and 6 only!!")
    
    elif (player2==comp2):
        print("Player chooses:",player2)
        print("Computer OUT!!")
        print("Computer total score is:",comp_score)
        break
        
    else:
        print("Player chooses:",player2)
        comp_score += comp2
        print("Computer current score is:",comp_score)

if(comp_score < player_score):
    print("CONGRAULATIONS!! You are the WINNERRRR!!!!!")
elif(comp_score>player_score):
    print("Computer wins, better luck next time:)")
else:
    print("Game is tie!!")