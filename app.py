import sqlite3

# Connect to database
conn = sqlite3.connect("bus_pass.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS bus_pass (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT,
    from_place TEXT,
    to_place TEXT,
    pass_type TEXT
)
""")
conn.commit()

def add_pass():
    print("\n===== Apply for Bus Pass =====")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    from_place = input("From: ")
    to_place = input("To: ")
    pass_type = input("Pass Type (Daily/Monthly): ")

    cursor.execute("""
    INSERT INTO bus_pass
    (name, age, gender, from_place, to_place, pass_type)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, gender, from_place, to_place, pass_type))

    conn.commit()
    print("\n✅ Bus Pass Generated Successfully!")

def view_passes():
    cursor.execute("SELECT * FROM bus_pass")
    records = cursor.fetchall()

    print("\n========= BUS PASSES =========")

    if len(records) == 0:
        print("No Records Found")
    else:
        for row in records:
            print("----------------------------")
            print("Pass ID :", row[0])
            print("Name    :", row[1])
            print("Age     :", row[2])
            print("Gender  :", row[3])
            print("From    :", row[4])
            print("To      :", row[5])
            print("Pass    :", row[6])

def search_pass():
    pid = input("\nEnter Pass ID: ")

    cursor.execute("SELECT * FROM bus_pass WHERE id=?", (pid,))
    row = cursor.fetchone()

    if row:
        print("\n===== PASS DETAILS =====")
        print("Pass ID :", row[0])
        print("Name    :", row[1])
        print("Age     :", row[2])
        print("Gender  :", row[3])
        print("From    :", row[4])
        print("To      :", row[5])
        print("Pass    :", row[6])
    else:
        print("❌ Pass Not Found")

def delete_pass():
    pid = input("\nEnter Pass ID to Delete: ")

    cursor.execute("DELETE FROM bus_pass WHERE id=?", (pid,))
    conn.commit()

    if cursor.rowcount > 0:
        print("✅ Pass Deleted Successfully")
    else:
        print("❌ Pass Not Found")

while True:
    print("\n==============================")
    print(" CLOUD BASED BUS PASS SYSTEM")
    print("==============================")
    print("1. Apply Bus Pass")
    print("2. View All Passes")
    print("3. Search Pass")
    print("4. Delete Pass")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_pass()

    elif choice == "2":
        view_passes()

    elif choice == "3":
        search_pass()

    elif choice == "4":
        delete_pass()

    elif choice == "5":
        print("\nThank You!")
        break

    else:
        print("Invalid Choice")

conn.close()