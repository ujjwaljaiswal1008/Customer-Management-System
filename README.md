# 🧾 Customer Management System (CMS)

A GUI-based Customer Management System built using **Python (Tkinter)** and **MySQL**.  
This project allows users to manage customer records with full **CRUD operations**.

---

## 🚀 Features

- Add new customers
- Auto-generated Customer ID
- Search customer by ID
- Update customer details
- Delete customer with confirmation
- Display all customers in tabular format
- Input validation (age, mobile number)
- MySQL database integration

---

## 🛠️ Tech Stack

- Python
- Tkinter (GUI)
- MySQL
- PyMySQL

---

## 📸 Screenshots

### 🔹 Main Interface
![Main UI](screenshots/main_ui.png)

### 🔹 Display All Customers
![Display All](screenshots/display_all.png)

---

## 🗄️ Database Schema

```sql
CREATE TABLE customers (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50),
    age INT,
    mobile VARCHAR(15)
);
