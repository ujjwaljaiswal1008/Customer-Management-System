import pymysql
from tkinter import *
from tkinter import messagebox, ttk

# ---------------- MYSQL CONNECTION ----------------
con = pymysql.connect(
    host="localhost",
    user="root",
    password="root123",
    database="db1"
)
cur = con.cursor()

# ---------------- FUNCTIONS ----------------
def clear_entries():
    var_id.set("")
    var_name.set("")
    var_age.set("")
    var_mob.set("")


def add_customer():
    name = var_name.get().strip()
    age = var_age.get().strip()
    mob = var_mob.get().strip()

    # -------- VALIDATION --------
    if not name or not age or not mob:
        messagebox.showerror("Error", "All fields are required")
        return

    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror("Error", "Enter valid age")
        return

    if not mob.isdigit() or len(mob) != 10:
        messagebox.showerror("Error", "Enter valid 10-digit mobile number")
        return

    # -------- INSERT INTO DB --------
    cur.execute(
        "INSERT INTO customers(name, age, mobile) VALUES(%s,%s,%s)",
        (name, age, mob)
    )
    con.commit()

    messagebox.showinfo("Success", "Customer Added Successfully")
    clear_entries()


def search_customer():
    cid = var_id.get().strip()

    if not cid.isdigit():
        messagebox.showerror("Error", "Enter valid Customer ID")
        return

    cur.execute("SELECT * FROM customers WHERE id=%s", (cid,))
    row = cur.fetchone()

    if row:
        var_name.set(row[1])
        var_age.set(row[2])
        var_mob.set(row[3])
    else:
        messagebox.showerror("Not Found", "Customer not found")


def update_customer():
    cid = var_id.get().strip()
    name = var_name.get().strip()
    age = var_age.get().strip()
    mob = var_mob.get().strip()

    if not cid.isdigit():
        messagebox.showerror("Error", "Enter valid Customer ID")
        return

    cur.execute(
        "UPDATE customers SET name=%s, age=%s, mobile=%s WHERE id=%s",
        (name, age, mob, cid)
    )
    con.commit()

    messagebox.showinfo("Updated", "Customer Updated Successfully")
    clear_entries()


def delete_customer():
    cid = var_id.get().strip()

    if not cid.isdigit():
        messagebox.showerror("Error", "Enter valid Customer ID")
        return

    if messagebox.askyesno("Confirm", "Are you sure to delete this customer?"):
        cur.execute("DELETE FROM customers WHERE id=%s", (cid,))
        con.commit()
        messagebox.showinfo("Deleted", "Customer Deleted")
        clear_entries()


def display_all_customers():
    top = Toplevel(root)
    top.title("All Customers")
    top.geometry("600x300")

    tree = ttk.Treeview(top, columns=("ID", "Name", "Age", "Mobile"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Mobile", text="Mobile")

    tree.column("ID", width=80)
    tree.column("Name", width=150)
    tree.column("Age", width=80)
    tree.column("Mobile", width=150)

    tree.pack(fill=BOTH, expand=True)

    cur.execute("SELECT * FROM customers")
    rows = cur.fetchall()

    for row in rows:
        tree.insert("", END, values=row)
    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Treeview.Heading",
                background="#3F51B5",
                foreground="white",
                font=("Segoe UI", 10, "bold"))

    style.configure("Treeview",
                rowheight=25,
                font=("Segoe UI", 10))



# ---------------- GUI ----------------
root = Tk()
root.title("Customer Management System")
root.geometry("600x420")
root.configure(bg="#f2f2f2")   # light gray background

var_id = StringVar()
var_name = StringVar()
var_age = StringVar()
var_mob = StringVar()

# ---------------- STYLES ----------------
label_font = ("Segoe UI", 11)
entry_font = ("Segoe UI", 11)
btn_font = ("Segoe UI", 10, "bold")

# ---------------- LABELS ----------------
Label(root, text="Customer ID", bg="#f2f2f2", font=label_font)\
    .grid(row=0, column=0, padx=15, pady=8, sticky="w")

Label(root, text="Name", bg="#f2f2f2", font=label_font)\
    .grid(row=1, column=0, padx=15, pady=8, sticky="w")

Label(root, text="Age", bg="#f2f2f2", font=label_font)\
    .grid(row=2, column=0, padx=15, pady=8, sticky="w")

Label(root, text="Mobile", bg="#f2f2f2", font=label_font)\
    .grid(row=3, column=0, padx=15, pady=8, sticky="w")

# ---------------- ENTRIES (INCREASED WIDTH) ----------------
Entry(root, textvariable=var_id, font=entry_font, width=30)\
    .grid(row=0, column=1, pady=8)

Entry(root, textvariable=var_name, font=entry_font, width=30)\
    .grid(row=1, column=1, pady=8)

Entry(root, textvariable=var_age, font=entry_font, width=30)\
    .grid(row=2, column=1, pady=8)

Entry(root, textvariable=var_mob, font=entry_font, width=30)\
    .grid(row=3, column=1, pady=8)

# ---------------- BUTTONS ----------------
Button(root, text="Add Customer", font=btn_font, bg="#4CAF50",
       fg="white", width=18, command=add_customer)\
    .grid(row=4, column=0, pady=10)

Button(root, text="Search", font=btn_font, bg="#2196F3",
       fg="white", width=18, command=search_customer)\
    .grid(row=4, column=1)

Button(root, text="Update", font=btn_font, bg="#FFC107",
       fg="black", width=18, command=update_customer)\
    .grid(row=5, column=0)

Button(root, text="Delete", font=btn_font, bg="#F44336",
       fg="white", width=18, command=delete_customer)\
    .grid(row=5, column=1)

Button(root, text="Display All Customers", font=btn_font,
       bg="#673AB7", fg="white", width=40,
       command=display_all_customers)\
    .grid(row=6, column=0, columnspan=2, pady=15)

root.mainloop()

