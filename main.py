import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# DATABASE SETUP
conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age TEXT,
class TEXT,
phone TEXT
)
""")

conn.commit()


# LOGIN WINDOW
def login():
    username = user_entry.get()
    password = pass_entry.get()

    if username == "ferdinand" and password == "ferdinand":
        login_window.destroy()
        dashboard()
    else:
        messagebox.showerror("Error", "Invalid Login")


login_window = tk.Tk()
login_window.title("School Management Login")
login_window.geometry("500x500")

tk.Label(login_window, text="School Management System", font=("Arial", 14)).pack(pady=10)

tk.Label(login_window, text="Username").pack()
user_entry = tk.Entry(login_window)
user_entry.pack()

tk.Label(login_window, text="Password").pack()
pass_entry = tk.Entry(login_window, show="*")
pass_entry.pack()

tk.Button(login_window, text="Login", command=login).pack(pady=10)


# DASHBOARD
def dashboard():

    dash = tk.Tk()
    dash.title("Dashboard")
    dash.geometry("700x500")

    tk.Label(dash, text="Dashboard", font=("Arial", 18)).pack(pady=20)

    tk.Button(dash, text="Add Student", width=20, command=add_student_window).pack(pady=10)
    tk.Button(dash, text="View Students", width=20, command=view_students).pack(pady=10)
    
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    stats = tk.Label(dash,
    text=f"Total Students: {total_students}",
    font=("Arial",14))
    stats.pack(pady=10)

    dash.mainloop()


# ADD STUDENT
def add_student():

    name = name_entry.get()
    age = age_entry.get()
    student_class = class_entry.get()
    phone = phone_entry.get()

    if name == "":
        messagebox.showerror("Error", "Name required")
        return

    cursor.execute(
        "INSERT INTO students(name,age,class,phone) VALUES(?,?,?,?)",
        (name, age, student_class, phone)
    )

    conn.commit()

    messagebox.showinfo("Success", "Student Added")

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    class_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)


def add_student_window():

    global name_entry, age_entry, class_entry, phone_entry

    window = tk.Toplevel()
    window.title("Add Student")
    window.geometry("600x600")

    tk.Label(window, text="Name").pack()
    name_entry = tk.Entry(window)
    name_entry.pack()

    tk.Label(window, text="Age").pack()
    age_entry = tk.Entry(window)
    age_entry.pack()

    tk.Label(window, text="Class").pack()
    class_entry = tk.Entry(window)
    class_entry.pack()

    tk.Label(window, text="Phone").pack()
    phone_entry = tk.Entry(window)
    phone_entry.pack()

    tk.Button(window, text="Add Student", command=add_student).pack(pady=10)


# VIEW STUDENTS
def view_students():

    view = tk.Toplevel()
    view.title("Students List")
    view.geometry("700x500")

    tree = ttk.Treeview(view)

    tree["columns"] = ("ID", "Name", "Age", "Class", "Phone")

    tree.column("#0", width=0, stretch=tk.NO)
    tree.column("ID", anchor=tk.CENTER, width=50)
    tree.column("Name", anchor=tk.W, width=120)
    tree.column("Age", anchor=tk.CENTER, width=50)
    tree.column("Class", anchor=tk.CENTER, width=80)
    tree.column("Phone", anchor=tk.CENTER, width=120)

    tree.heading("#0", text="")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Class", text="Class")
    tree.heading("Phone", text="Phone")

    tree.pack(fill="both", expand=True)

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    
    

    for row in rows:
        tree.insert("", tk.END, values=row)
        
    def search_student():

        keyword = search_entry.get()

        for row in tree.get_children():
            tree.delete(row)

        cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%'+keyword+'%',))
        rows = cursor.fetchall()

        for row in rows:
            tree.insert("", tk.END, values=row)
            
    
    
    
    
    search_frame = tk.Frame(view)
    search_frame.pack(pady=10)

    tk.Label(search_frame,text="Search Student").pack(side=tk.LEFT)

    search_entry = tk.Entry(search_frame)
    search_entry.pack(side=tk.LEFT,padx=5)

    tk.Button(search_frame,text="Search",command=search_student).pack(side=tk.LEFT)
    
    
    
    
    def update_student():

        selected = tree.focus()

        if selected == "":
            messagebox.showerror("Error","Select student")
            return

        values = tree.item(selected,"values")

        update_win = tk.Toplevel()
        update_win.title("Update Student")

        name = tk.Entry(update_win)
        name.insert(0,values[1])
        name.pack()

        age = tk.Entry(update_win)
        age.insert(0,values[2])
        age.pack()

        student_class = tk.Entry(update_win)
        student_class.insert(0,values[3])
        student_class.pack()

        phone = tk.Entry(update_win)
        phone.insert(0,values[4])
        phone.pack()

        def save_update():

            cursor.execute("""
            UPDATE students
            SET name=?,age=?,class=?,phone=?
            WHERE id=?
            """,(name.get(),age.get(),student_class.get(),phone.get(),values[0]))

            conn.commit()

            messagebox.showinfo("Updated","Student Updated")
            update_win.destroy()

        tk.Button(update_win,text="Save",command=save_update).pack()
    
    
    tk.Button(view,text="Update Student",command=update_student).pack()
    
    def delete_student():

        selected = tree.focus()

        if selected == "":
            messagebox.showerror("Error", "Select a student")
            return

        values = tree.item(selected, "values")
        student_id = values[0]

        cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        conn.commit()

        tree.delete(selected)

        messagebox.showinfo("Deleted", "Student deleted")

    tk.Button(view, text="Delete Student", command=delete_student).pack(pady=10)


login_window.mainloop()