import csv

students = [
    ["Name", "Database", "account", "Java"],
    ["Aadikshar", 80, 60, 55],
    ["Bipin", 78, 80, 90],
    ["Muskan", 82, 28, 63],
    ["Sameer", 75, 69, 67],
    ["Sanjeeb", 56, 64, 59]
]

with open("students.csv", "w") as file:
    writer = csv.writer(file)
    writer.writerows(students)

with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for idx, entries in enumerate(reader):
        if idx > 0:
            total = 0
            for idx, entry in enumerate(entries):
                if idx > 0:
                    total += int(entry)
            average = total / (len(entries) - 1)
            print(f"{entries[0]}'s average score is",round(average, 2))
                