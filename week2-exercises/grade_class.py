'''
Grade Classifier

- Ask user for scores in this format: [score1,score2,score3,...]
- Store the scores and their grades in a list
- Loop over the list of scores
- Use if / elif / else with comparison operators to pick the grade
- Print each score (1 decimal place) with its grade

Grades:
    - A : 90 and above
    - B : 80 to 89
    - C : 70 to 79
    - D : 60 to 69
    - F : below 60
'''

scores = input("Enter scores [score1, score2, ...]: ").strip("[]").split(",")

results = []

for s in scores:
    score = float(s)

    if score >= 90:
        grade = "A"
    elif score >= 90:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    results.append([score, grade])

for score, grade in results:
    print(f"Score {score:.1f} Grade: {grade}")