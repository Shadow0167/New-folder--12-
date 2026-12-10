import random
secret = random.randint(1,50)
attemps = 0
while attemps < 5:
    guess = int(input("Enter a number between 1 to 50 :"))
    attemps = attemps + 1
    if guess == secret:
        print("You win")
        break
    elif guess > secret + 49 :
        print("You are way too high")
    elif guess > secret + 25 :
        print("Miles too high !!")
    elif guess > secret + 10:
        print("Too high !")
    elif guess > secret + 5:
        print("High !")
    elif guess > secret + 3 :
        print ("Too close !!!")
    elif guess < secret - 25 :
        print("Miles too low !!")
    elif guess < secret - 10:
        print("Too low !")
    elif guess < secret - 5:
        print("Low !")
    else :
        print ("Too close !!!")
            
    
print("The actual number was",secret)