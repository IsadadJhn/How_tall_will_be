import os
while True:
    os.system("cls" if os.name == "nt" else "clear")
    def calculate_height(father_height, mother_height, gender):
        if gender.lower() == "male":
            height = (father_height + mother_height + 13) / 2
        else:
            height = (father_height + mother_height - 13) / 2
        return height

    father = float(input("Enter father's height (cm): "))
    mother = float(input("Enter mother's height (cm): "))
    gender = input("Enter child's gender (male/female): ")

    result = calculate_height(father, mother, gender)
    print(f"Estimated adult height: {result:.1f} cm")
    
    continu=input("try again?[y/n]?").lower()
    if continu=="n":
         break

    