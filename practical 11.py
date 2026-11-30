
# Logical Inference using Propositional Logic

# Input facts
attendance = input("Is attendance above 75%? (yes/no): ").lower()
marks = input("Are marks above 40? (yes/no): ").lower()
fees = input("Are fees paid? (yes/no): ").lower()

# Convert inputs into logical facts
A = attendance == "yes"
M = marks == "yes"
F = fees == "yes"

# Apply logical inference rules
print("\nLogical Inference Results:")

if A:
    print("Fact: Student has sufficient attendance.")

if M:
    print("Fact: Student has passed the examination.")

if F:
    print("Fact: Student has paid the fees.")

# Derive final conclusion
if A and M and F:
    print("\nConclusion: Student is eligible for the examination.")
else:
    print("\nConclusion: Student is not eligible for the examination.")

# Display logical rule
print("\nRule: A AND M AND F -> Eligible")
