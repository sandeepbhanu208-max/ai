print("===== HEALTH ADVISORY EXPERT SYSTEM =====")

print("Answer the following questions (yes/no):")

fever = input("Do you have fever? ").lower()
cough = input("Do you have cough? ").lower()
cold = input("Do you have cold? ").lower()
headache = input("Do you have headache? ").lower()

# Apply rules for health advisory
if fever == "yes" and cough == "yes" and cold == "yes":
    print("\nResult: Symptoms may indicate a common respiratory infection.")

elif fever == "yes" and headache == "yes":
    print("\nResult: Fever-related illness is possible.")

elif cough == "yes" and cold == "yes":
    print("\nResult: Symptoms may indicate a common cold.")

elif headache == "yes":
    print("\nResult: Headache reported. Rest and monitor your symptoms.")

else:
    print("\nResult: No matching rule found.")

print("\nPlease consult a healthcare professional for proper diagnosis.")
