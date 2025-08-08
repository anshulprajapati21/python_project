
# Placement Management System (Console-based)

import json

students = []
companies = []
applications = []

def add_student():
    name = input("Enter student name: ")
    email = input("Enter student email: ")
    cgpa = float(input("Enter student CGPA: "))
    students.append({"name": name, "email": email, "cgpa": cgpa})
    print("Student added successfully.")

def add_company():
    name = input("Enter company name: ")
    role = input("Enter job role: ")
    min_cgpa = float(input("Enter minimum CGPA required: "))
    companies.append({"name": name, "role": role, "min_cgpa": min_cgpa})
    print("Company added successfully.")

def apply_for_company():
    student_email = input("Enter your email: ")
    company_name = input("Enter company name: ")
    student = next((s for s in students if s["email"] == student_email), None)
    company = next((c for c in companies if c["name"] == company_name), None)
    if student and company:
        if student["cgpa"] >= company["min_cgpa"]:
            applications.append({"student": student["email"], "company": company["name"]})
            print("Application submitted.")
        else:
            print("CGPA not eligible.")
    else:
        print("Student or company not found.")

def view_applications():
    print(json.dumps(applications, indent=4))

def main():
    while True:
        print("\n1. Add Student\n2. Add Company\n3. Apply for Company\n4. View Applications\n5. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            add_student()
        elif choice == '2':
            add_company()
        elif choice == '3':
            apply_for_company()
        elif choice == '4':
            view_applications()
        elif choice == '5':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
