
import random

secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 10
previous_guesses = []

print("=== NUMBER GUESSING GAME ===")
print("Am ales un numar intre 1 si 100.")
print("Ai 10 incercari sa il ghicesti!")

while attempts < max_attempts:

    guess = input("\nIntrodu un numar: ")

    if not guess.isdigit():
        print("Te rog introdu un numar valid!")
        continue

    guess = int(guess)

    if guess < 1 or guess > 100:
        print("Numarul trebuie sa fie intre 1 si 100!")
        continue

    if guess in previous_guesses:
        print("Ai incercat deja acest numar!")
        continue

    previous_guesses.append(guess)
    attempts += 1

    if guess == secret_number:
        print("Felicitari! Ai ghicit numarul!")
        print("Incercari:", attempts)
        break

    elif guess < secret_number:
        print("Prea mic! Incearca un numar mai mare.")

    else:
        print("Prea mare! Incearca un numar mai mic.")

    print("Incercari:", attempts, "/", max_attempts)
    
    print("Numere incercate:", sorted(previous_guesses))

else:
    print("\nGAME OVER!")
    print("Numarul secret era:", secret_number)

print("\nJoc terminat!")

