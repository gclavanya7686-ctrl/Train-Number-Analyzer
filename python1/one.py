num = int(input("Enter your Train Number: "))

print("\n--- Train Number Analyzer Report ---")

if num > 0:
    print("Status: Positive Train Number")
elif num < 0:
    print("Status: Negative Train Number")
else:
    print("Status: Zero - No Train Moves Without a Number")

if num % 2 == 0:
    print("Type: Even Number (Runs on Even Tracks)")
else:
    print("Type: Odd Number (Runs on Odd Tracks)")

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Prime Check: Not a Prime Train (Has multiple stops!)")
            break
    else:
        print("Prime Check: Prime Train (Non-stop Express!)")
else:
    print("Prime Check: Not Applicable (Train too small to run)")

if num == 0:
    tag = "Ghost Train"
elif num < 0:
    tag = "Reverse Engine"
elif num % 2 == 0 and num > 50:
    tag = "Superfast Express"
elif num % 2 != 0 and num > 50:
    tag = "Luxury Passenger"
elif num % 2 == 0:
    tag = "Local Train"
else:
    tag = "Mini Express"

print(f"\nTrain Category: {tag}")
print("----------------------------------")