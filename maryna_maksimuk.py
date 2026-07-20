[200~"""
        Contributed by Maryna Maksimuk`
        A personalized version of the number guessing game.
        """

        import random

        def main():
            print("Hello! I'm Maryna's version of the game.")
                print("I'm thinking of a number between 1 and 150.")   # different range
                    
                    number = random.randint(1, 150)
                        attempts = 0
                            
                            while True:
                                    try:
                                                guess = int(input("Your guess: "))
                                                            attempts += 1
                                                                        if guess < number:
                                                                                        print("Too low!")
                                                                                                    elif guess > number:
                                                                                                                    print("Too high!")
                                                                                                                                else:
                                                                                                                                                print(f"Awesome! You got it in {attempts} tries.")
                                                                                                                                                                break
                                                                                                                                                                        except ValueError:
                                                                                                                                                                                    print("Please enter a valid number.")

                                                                                                                                                                                    if __name__ == "__main__":
                                                                                                                            
                                                                                                                                                                                    main()

