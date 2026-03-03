students = {
    "Alice":[85,90,84],
    "Bob":[60,65,62],
    "Clara":[95,98,96]
}

def process_scores(student):
    averages =  {}

    for name, scores in students.items():
        avg = round(sum(scores)/len(scores),2)
        averages[name] = avg

    return averages

result = process_scores(students)
print(result)

def classify_grades(averages):
    grades = {}

    for name,avg in averages.items():
        if avg >= 90:
            grades[name] = "A"
        elif avg >= 75:
            grades[name] = "B"
        elif avg >= 60:
            grades[name] = "C"
        else:
            grades[name] = "D"

    return grades

result = process_scores(students)
print(result)

grades = classify_grades(result)
print(grades)
        

