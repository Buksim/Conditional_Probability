def A_and_B(a, b):

    if a==1:
        Probability_Student = 0.3
    if b==1:
        Probability_Dining = 0.75
    else:
        Probability_Dining = 0.25
        print("Probability Of a Given B:", Probability_Dining)

    if a==2:
        Probability_Student =0.7
        if b==1:
            Probability_Dining = 0.6
        else:
            Probability_Dining = 0.4
        print("Probability Of a Given B:", Probability_Dining)

    Probability_A_and_B = Probability_Student * Probability_Dining
    return round(Probability_A_and_B, 3)

print("Check the Probability Of any Event Occurring. First Enter Your Choices.")

print("Is the Student a Freshman? \n 1. Yes \n 2. No")
a = int(input("Enter Your Choices (1/2):"))

print("Is the Student Dining in the Cafeteria? \n 1. Yes \n 2. No")
b = int(input("Enter Your Choices (1/2): "))

print("The Probability Of Both Events Occurring Is:", A_and_B(a, b))