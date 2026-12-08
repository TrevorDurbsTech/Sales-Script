# Final Programming Project
# Trevor Durbin


# A tuple can't be changed, so it works well for game info that stays the same
# Order: (name, price)
gta = ("GTA V", 59.99)
minecraft = ("Minecraft", 29.99)
elden_ring = ("Elden Ring", 59.99)


# list holds all of the games in the store
games = [gta, minecraft, elden_ring]


# The key is the number of copies and the value is the discount
discounts = {2: 5.99, 3: 9.99}

# A set of the platforms the store sells codes for
platforms = {"PC", "PS5", "XBOX"}

# A function that formats a number as money
money = lambda amount: f"${amount:.2f}"


# Defining a class
class Order:
    # __init__ runs when a new object is created
    def __init__(self, email, game, platform, count):
        self.email = email
        self.name, self.price = game  # Unpacking the tuple
        self.platform = platform
        self.count = count

    # First calculation
    def subtotal(self):
        return self.count * self.price

    # Using if and else statements to apply a discount
    def discount(self):
        if self.count >= 3:
            return discounts[3]
        elif self.count == 2:
            return discounts[2]
        else:
            return 0.00

    # Second calculation
    def total(self):
        return self.subtotal() - self.discount()

    # Print receipt for customer
    def print_receipt(self):
        print("\n---ORDER CONFIRMATION---")
        print("The code(s) has been sent to your email:", self.email)
        print("Game Purchased:", self.name)
        print("Platform:", self.platform)
        print("Number of copies purchased:", self.count)
        print("Subtotal:", money(self.subtotal()))
        print("Discount:", money(self.discount()))
        print("Amount Due:", money(self.total()))
        print("Thank you for your purchase!")


# title has a default value, so it is optional when calling the function
def show_menu(game_list, title="GAME STORE"):
    print(f"\n---{title}---")
    for number, (name, price) in enumerate(game_list, start=1):
        print(f"{number}. {name} - {money(price)}")


# Keeps asking until the user types a whole number from 1 to 100
def ask_number(prompt, minimum=1, maximum=100):
    while True:
        answer = input(prompt)
        if answer.isdecimal() and minimum <= int(answer) <= maximum:
            return int(answer)
        print(f"Please enter a number from {minimum} to {maximum}.")


# Keeps asking until the user picks a platform that is in the set
def ask_platform(options):
    choices = ", ".join(sorted(options))
    while True:
        answer = input(f"Which platform? ({choices}): ").upper()
        if answer in options:
            return answer
        print("Sorry, we don't sell codes for that platform.")


# Main program

user_email = input("Please enter your email: ")

show_menu(games)  # Positional argument, uses the default title
game_number = ask_number("Which game would you like?: ", maximum=len(games))  # Keyword argument
game = games[game_number - 1]  # Lists start counting at 0

platform = ask_platform(platforms)
count = ask_number(f"How many copies of {game[0]} would you like?: ")

# Creating an object from the class
order = Order(user_email, game, platform, count)

if count >= 3:
    print(f"You saved {money(order.discount())} on this order for a bulk deal!")
elif count == 2:
    print(f"You saved {money(order.discount())} on this duo deal!")
else:
    print("No savings today!")

order.print_receipt()
