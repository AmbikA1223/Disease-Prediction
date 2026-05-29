# Disease Prediction System

print("Disease Prediction System")
print("Select symptoms:")

fever = input("Do you have fever? (yes/no): ")
cough = input("Do you have cough? (yes/no): ")
headache = input("Do you have headache? (yes/no): ")

if fever == "yes" and cough == "yes":
    print("Possible Disease: Flu")

elif headache == "yes" and fever == "yes":
    print("Possible Disease: Viral Fever")

elif cough == "yes":
    print("Possible Disease: Cold")

else:
    print("You seem healthy")