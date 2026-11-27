# ========== Student Marks Manager ==========
# 1. Add student
# 2. Add marks to a student
# 3. Show one student's report
# 4. Show all students
# 5. Class summary
# 6. Exit


# calculateAverage(marks): returns the average, or 0 if the list is empty
# getGrade(average): returns "A", "B", "C" or "Fail"
# getHighestLowest(marks): returns the highest and lowest mark as a tuple
# addStudent(students, name)
# addMark(students, name, mark)
# showReport(students, name)
# showAllStudents(students)
# showClassSummary(students)

def askName():
    return input("Enter your Name: ").strip().title

def askMarks(): 
    while True:
        marks = input("Enter your Marks: ")
        # isdigit() is False for letters, minus signs, decimals and empty text

        if marks.isdigit():
            marks = marks(int)
            if marks <=100:
                return marks

        print("Invalid mark. Enter a whole number from 0 to 100.")


def addStudent(students, name):
    if name == "":
        print("Name cannot be empty.")
    if name in students:
        print(f"{name} already exists.")
    else:
        students[name] = []
        print("Name is added")

def addMark(students, name, mark):
    students[name].append(mark)

def calculateAverage(marks):
    if len(marks) == 0:
        print("marks not assign yet")
    return sum(marks)/len(marks)
     
def getGrade(average):
    if average >=90: return "A" 
    elif average >=80: return "B" 
    elif average >=65: return "C"
    elif average >=50: return "E"
    else: return "Fail"

def getHighestLowest(marks):
    return max(marks), min(marks)

def showReport(students, name):
    if name not in students:
        return print(f"{name} is not exist")
    marks = students.get(name)
    avgMarks = calculateAverage(marks)
    grade = getGrade(avgMarks)
    highest,lowest = getHighestLowest(marks)

    print(f"\nReport for {name}")
    print(f"Marks: {marks}")
    print(f"Number of marks: {len(marks)}")
    print(f"Average: {avgMarks:.2f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")
    print(f"Grade: {grade}")

def showAllStudents(students):
    if len(students) == 0:
        print("there is no Student")
    for name in sorted(Students):
        marks = students.get(name)
        avgMarks = calculateAverage(marks)
        grade = getGrade(avgMarks)
        highest,lowest = getHighestLowest(marks)
        print(f"{name:<12}{len(marks):>6}{grade:>8}{highest:>8}{lowest:>8}{avgMarks:>10.2f}")
    
Students = {
    "Ali": [20, 40, 22, 40]
}

while True:
    # Show the menu
    print("\n========== Student Marks Manager ==========")
    print("1. Add student")
    print("2. Add marks to a student")
    print("3. Show one student's report")
    print("4. Show all students")
    print("5. Class summary")
    print("6. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        name = askName()
        addStudent(Students, name)

    elif choice == "2":
        name = askName()
        if name in Students:
            mark = askMarks()
            addMark(Students, name, mark)
            print(f"Mark {mark} added to {name}.")
        else:
            print("Student not found.")

    elif choice == "3":
        name = askName()
        showReport(Students, name)

    elif choice == "4":
        showAllStudents(Students)