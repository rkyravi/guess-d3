import random  # random number banane ke  liye module

# step 1 : computer ek random number choose karega (1 se 10 ke beech )
number_to_guess = random.randint(1, 10)

# step 2 : Starting guess ko 0 set kar rahe hain 
guess = 0

# step 3 : jab tak guess sahi nahi hota, loop chalta rahega 
while guess != number_to_guess:
     guess = int(input("guess a number between 1 and 10: "))
     if guess < number_to_guess:
          print("too low! try again.")
     elif guess > number_to_guess:
          print("too high! try again.")
     else:
          print("awesome you guessed it! The number was", number_to_guess)