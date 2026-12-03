# Christopher Monarrez M11P4

# Variables

# Defining Bowlinf Handicap Function
def bowling_handicap_calc(game_1,  game_2, game_3, handicap):
    score_tally = (game_1 + game_2 + game_3)
    avg = (score_tally / 3)
    avg_handicap = (avg + handicap)

    return avg, avg_handicap


# Calculations

# User Inputs
last_name = str(input("Enter Last Name: ", ))
game_1 = int(input("Enter first Game Score: "))
game_2 = int(input("Enter Second Games Score: "))
game_3 = int(input("Enter Third Game Score: "))
handicap = float(input("Enter Handicap: "))

# Use Function
avg, avg_handicap = bowling_handicap_calc(game_1, game_2, game_3, handicap)


# Display
print()
print("Last Name: ", last_name)
print("Average Score: ", avg)
print("Average Score With a Handicap: ", avg_handicap)
