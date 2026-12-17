import random
n = int(input("Best of..? "))
    
score = 0
for i in range(1,n+1):
    user = input("Enter r for rock, p for paper, s for scissors: ")

    comp_val = random.randint(1,100)
    comp = ''

    # making computer choose from r, p and s
    if(comp_val <= 33 ):
        comp = 'r'
    elif(comp_val > 33 and comp_val <=66):
        comp = 'p'
    else:
        comp = 's'
    
    # making the winning decision
    if((user == 'r' and comp == 'p') or (user == 's' and comp == 'r') or (user == 'p' and comp == 's')):
        score = score -1
    elif((user == 'r' and comp == 'r') or (user == 'p' and comp == 'p') or (user == 's' and comp == 's')):
        score =  score + 0
    else:
        score = score + 1
        
    # Printing the result
    print("You:",user," Computer:",comp)
    print("Score: ",score)
    
print("\nYour Final score: ", score)
print('')