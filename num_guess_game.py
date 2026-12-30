import random

secret_number = random.randint(1,100)

attempts =  5

while True :
    guess = int(input("guess the number betweeen 1 & 100 : "))

    # attempts += 1

    if secret_number < guess :
        print("wrong! too High")


    elif secret_number > guess:
       print("Wrong! too low")


    elif secret_number == guess:
        print("congratulations you won \n the secret number is ",secret_number)
        break


    attempts -= 1
    if  attempts ==0:
       break
    
    print("Attempts remaining:", attempts)


if attempts == 0 and guess != secret_number:
  print("Game over! The number was:", secret_number)
