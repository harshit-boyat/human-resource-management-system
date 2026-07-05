import csv
import datetime
# File name
employee_file = "employee.csv"

#Function to add new employee
def add_employee():
    name = input("Enter employee name: ")
    dept = input("Enter department: ")
    desig = input("Enter desiganation: ")
    sal = int(input("Enter salary: "))
    mob = int(input("Enter mobile no."))
    email = input("Enter email id: ")

    # --- Auto Generate Emp_ID ---
    try:                                        
        with open(employee_file, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            rows = list(reader)

            if len(rows) == 0:
                emp_id = 101
            else:
                last_row = rows[-1]
                last_id = int(last_row[0])
                emp_id = last_id + 1
    except FileNotFoundError:
        # If file not found, create it and start from 101
        with open(employee_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Emp_ID", "Name", "Department", "Designation", "Salary", "Phone_No", "Email_ID", "Join_Date"])
        emp_id = 101

    join_date = datetime.date.today()

    # --- Save to CSV file ---
    with open(employee_file, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([emp_id, name, dept, desig, sal, mob, email, join_date])

    print(f"\n✅ Employee '{name}' added 🎊successfully🎊!")
    print(f"Assigned Employee ID: {emp_id}\n")

def display_all_employee():
    print("\nEmployees:\n")

    with open(employee_file, 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)

        if len(rows) == 0:
            print("No employee records found.\n")
            return

        header = rows[0]

        # print header in table format
        print(
            header[0].ljust(10),
            header[1].ljust(15),
            header[2].ljust(15),
            header[3].ljust(15),
            header[4].ljust(10),
            header[5].ljust(15),
            header[6].ljust(20),
            header[7].ljust(12)
        )
        print("-" * 120)

        # print employee rows
        for row in rows[1:]:
            print(
                row[0].ljust(10),
                row[1].ljust(15),
                row[2].ljust(15),
                row[3].ljust(15),
                row[4].ljust(10),
                row[5].ljust(15),
                row[6].ljust(20),
                row[7].ljust(12)
            )

    print("\n")


 #Function to search exiting employee
def search_employee():
    search_name = input("Enter the name to search your emoloyee")
    found = False
    with open(employee_file,'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[1] == search_name:
                print("Employee Found🥳:")
                print("\t".join(row))
                found = True
                break
    if not found:
        print("Employee not found☹️.")
    print()

def update_employee():
    display_all_employee()
    emp_name = input("Enter the name of employee to update: ")
    updated = False
    with open(employee_file, 'r') as file:
        rows = list(csv.reader(file))
    
    for row in rows:
        if row[1] == emp_name:
            print("Leave blank to keep existing value.")
            new_id = int(input(f"Enter new emp_id ({row[0]}): ")) or row[0]
            new_name = input(f"Enter new name ({row[1]}): ") or row[1]
            new_dept = input(f"Enter new department ({row[2]}): ") or row[2]
            new_desi = input(f"Enter new designation ({row[3]}): ") or row[3]
            new_sal = input(f"Enter new salary ({row[4]}): ") or row[4]
            new_phone = (input(f"Enter new phone no.: ({row[5]}): ")) or row[5]
            new_email = input(f"Enter new email: ({row[6]}): ") or row[6]
            new_date = input(f"Enter the new date to change:({row[7]}): ") or row[7]           
            row[:] = [new_id,new_name, new_dept, new_desi, new_sal,new_phone,new_email,new_date]
            updated = True
            break
    
    if updated:
        with open(employee_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print("details updated successfully!✅\n")
    else:
        print("employee not found!☹️\n")

# Function to delete contact
def delete_employee():
    display_all_employee()
    emp_name = input("Enter the name of employee to delete: ")
    deleted = False
    with open(employee_file, 'r') as file:
        rows = list(csv.reader(file))
    
    new_rows = [row for row in rows if row[1] != emp_name]
    
    if len(new_rows) != len(rows):
        deleted = True
        with open(employee_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(new_rows)
    
    if deleted:
        print("employee deleted successfully!\n")
    else:
        print("employee not found!☹️\n")


       

def main_manu():
    while True:
       print("=============================================================")
       print("         **** HUMAN RESOURCE MANAGEMENT SYSTEM ****           ")
       print("=============================================================")
       print("GOOD TO SEE YOU!!😀")
       print("Enter the choice according to below numbers")
       print("1.Add new employee\n2.Display existing employee\n3.Search your employee"
       "\n4.Update employee details\n5.Delete existing employee\n6.About creators\n7.Exit")
       ch = int(input("Enter your choice "))
       if ch==1:
           add_employee()
       elif ch== 2:
           display_all_employee() 
       elif ch==3:
           search_employee()
       elif ch==4:
           update_employee()   
       elif ch==5:
           delete_employee()
       elif ch==6:
           print("Developed by:-\n 1.Harshit Boyat - developer  & Project Concept \n 2.Divyansh khatod - " \
           " developer & Resources Management \n 3.Rohit Tulsani - support & advice")   
       elif ch==7:
           print("Thanks for visit. Goodbye!!🤚")
           break      
       else:
           print("invalid choice")          
main_manu()  
  