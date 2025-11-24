# Basketball Rebound Performance Index Calculator
# This program asks the user for their offensive and defensive rebounds,
# calculates an overall rebound impact score,
# and includes simple error handling for non-numeric input.

print("🏀 Welcome to the Rebound Performance Index Calculator!")

# Ask the user for input
off_reb = input("Enter the number of offensive rebounds you grabbed today: ")
def_reb = input("Enter the number of defensive rebounds you grabbed today: ")

try:
    # Convert input to numeric values
    off_reb = float(off_reb)
    def_reb = float(def_reb)
except ValueError:
    print("Please enter valid numbers for your rebounds.")
    exit()

# Perform the calculation
# Offensive rebounds have a greater impact → weight = 1.5
rebound_score = (off_reb * 1.5) + (def_reb * 1)

# Display results in a clear, friendly way
print("\n📊 Your Rebound Performance Index:")
print(f"Offensive Rebounds: {off_reb}")
print(f"Defensive Rebounds: {def_reb}")
print(f"➡️  Total Rebound Impact Score: {rebound_score:.2f}")

# Final message
print("\nGreat work! Keep hustling on the boards! 🏀")
