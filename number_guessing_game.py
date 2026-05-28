import random 
name = input("Enter your name for play the game : ")
def game (name):
    score = 100
    count = 1
    num = random.randint(1, 10)
    user_num = int(input(f"Dear {name}, Please enter a number between 1 and 10 :  "))
    while(num != user_num):
        if num < user_num :
            user_num = int(input(f"Enter the number again and should be less than previous number {(user_num)} :  "))
            count += 1
        elif num > user_num :    
            user_num = int(input(f"Enter the number again and should be greater than previous number {(user_num)} :  "))
            count += 1
        
    if count == 1:
        final_score = 100
    else:
        final_score = score - count*10
        if final_score < 0 :
            final_score = 0
       
    print("Hurrah ! You won the game.")
    print("Your Score : ",final_score)
    try:
        with open("Hi-Score.txt","r") as f :
            old_score = f.read()
            if old_score =="":
                old_score = 0
            else:
                old_score = int(old_score)
    except FileNotFoundError:
        old_score = 0

    if old_score < final_score: 
        with open("Hi-Score.txt","w") as f :    
            f.write(str(final_score))   
        print("New Score has been updated.")
    elif old_score == final_score:
        print("You have score equal to the Hi-Score.")
    else:
        print("High Score is not Broken")
    print("Hi-Score : ", max(old_score,final_score))
game(name)





