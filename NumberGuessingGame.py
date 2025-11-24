#2025-11/01 Ha Min Lee 
#Create a number guessing game with limited number of tries, tell user higher or lower
import random
import math

#user defines range, therefore difficulty
startNum = int(input("Give us the lowest number of the range: "))
endNum = int(input("Give us the highest number of the range: "))

#Random number generation
number = random.randrange(startNum, endNum)

#square root of the range rounded up is the number of attempts
numAttempts = math.ceil(math.sqrt(endNum - startNum)) + 1

#Guessing game start
i = 1
while i <= numAttempts :
    try :
        guess = int(input("Your number is between " + str(startNum) + " and " + str(endNum) + ". You have " + str(numAttempts - i + 1) + " attempts. "))
    except ValueError :
        print("Invalid input. Please enter an integer.")
        continue
    if guess < number :
        print("Higher")
    elif guess > number : 
        print("Lower")
    else :
        print("Correct! You guessed in " + str(i) + " attempt(s)!")
        break
    i += 1
else :
    print("Sorry, you ran out of attempts. The number was: " + str(number))