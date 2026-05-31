# 🛒 Smart Grocery Inventory Manager

A modern Streamlit-based inventory management system designed to help users efficiently manage grocery stock, monitor expiry dates, receive low-stock alerts, and generate shopping lists automatically.

---

## 📌 Project Overview

Managing groceries manually often leads to:

* Food wastage due to expired products
* Running out of essential items unexpectedly
* Duplicate purchases
* Poor inventory visibility

The **Smart Grocery Inventory Manager** solves these challenges by providing a centralized platform for inventory tracking, stock monitoring, expiry management, and shopping list generation.

This project demonstrates practical implementation of:

* Inventory Management Systems
* CRUD Operations
* SQLite Database Integration
* Dashboard Analytics
* Alert Generation Logic
* Data Visualization
* Streamlit Application Development

---

## 🚀 Features

### 📦 Inventory Management

* Add grocery items
* Update stock quantities
* Delete inventory records
* Categorize products

### 📉 Low Stock Alerts

* Detect products below minimum stock threshold
* Highlight items requiring restocking

### ⏳ Expiry Monitoring

* Track expiry dates
* Identify products nearing expiration
* Reduce food wastage

### 🛍 Shopping List Generator

* Automatically generate shopping lists
* Recommend items based on inventory levels

### 📊 Dashboard Analytics

* Total inventory overview
* Quantity tracking
* Category distribution visualization
* Interactive charts

### 🔍 Search & Filtering

* Filter by category
* Search inventory items quickly

---

## 🏗 System Architecture

```text
User
 │
 ▼
Streamlit Frontend
 │
 ▼
Business Logic Layer
 │
 ▼
SQLite Database
 │
 ▼
Dashboard & Alerts
```

---

## 🛠 Tech Stack

### Frontend

* Streamlit

### Backend Logic

* Python

### Database

* SQLite

### Data Processing

* Pandas

### Visualization

* Plotly

### Development Tools

* Git
* GitHub
* VS Code

---

## 📂 Project Structure

```text
Smart-Grocery-Inventory-Manager/
│
├── app.py
│
├── database/
│   ├── database.py
│   ├── db.py
│   └── grocery.db
│
├── pages/
│   ├── dashboard.py
│   ├── inventory.py
│   ├── alerts.py
│   └── shopping_list.py
│
├── screenshots/
│   ├── dashboard.png
│   ├── inventory.png
│   ├── alerts.png
│   ├── shopping-list.png
│   └── database.png
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Grocery-Inventory-Manager.git

cd Smart-Grocery-Inventory-Manager
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Database Setup

```bash
python database/db.py
```

### Launch Application

```bash
streamlit run app.py
```

---

## 🌐 Application URLs

```text
Local Streamlit App:
http://localhost:8501
```

---

## 📸 Project Screenshots

### Home Page
<img width="1904" height="593" alt="P4 O s1" src="https://github.com/user-attachments/assets/3a22b177-26bf-40aa-86bd-b1d4ff67fdf8" />

---

### Inventory Management

Add, update, and monitor grocery stock levels.
<img width="1828" height="893" alt="P4 O s2" src="https://github.com/user-attachments/assets/92085052-265f-4ec4-a25b-e171a2090a88" />

---

### Add Grocery Item Form

Simple and user-friendly form for adding new inventory records.
<img width="1918" height="728" alt="Screenshot 2026-05-31 112423" src="https://github.com/user-attachments/assets/069dc04c-2f1d-425a-8f43-bfdc44c56197" />

---

### Dashboard
<img width="1889" height="850" alt="P4 O s3" src="https://github.com/user-attachments/assets/48b49a2a-3612-4a01-ab89-f697c6a6a356" />

---

### Low Stock Alerts

Automatically detects products below minimum stock levels.
<img width="1903" height="872" alt="P4 O s5" src="https://github.com/user-attachments/assets/fb6ecd14-9f87-4df5-8305-f1314cb05323" />

<img width="1839" height="751" alt="P4 O s6" src="https://github.com/user-attachments/assets/883a04bb-1473-4fca-acd3-7ef06d72d92b" />

---

### Shopping List Generator

Generates shopping recommendations based on inventory status.
<img width="1576" height="782" alt="P4 O s7" src="https://github.com/user-attachments/assets/59c8de25-bcd7-4fdf-91f2-c3add0887034" />

---

## 🗄 Database Schema

### grocery_items

| Column      | Type    |
| ----------- | ------- |
| id          | INTEGER |
| item_name   | TEXT    |
| category    | TEXT    |
| quantity    | REAL    |
| unit        | TEXT    |
| min_stock   | REAL    |
| expiry_date | TEXT    |

---

## 🔄 Workflow

```text
User Login
     │
     ▼
Add Grocery Item
     │
     ▼
Store Data in SQLite
     │
     ▼
Monitor Inventory
     │
     ▼
Generate Alerts
     │
     ▼
Create Shopping List
     │
     ▼
Dashboard Analytics
```

---

## 📊 Sample Data

| Item  | Quantity | Unit   | Min Stock |
| ----- | -------- | ------ | --------- |
| Rice  | 5        | kg     | 2         |
| Milk  | 2        | litre  | 1         |
| Bread | 1        | packet | 1         |
| Eggs  | 12       | piece  | 6         |

---

## 🎯 Learning Outcomes

This project helped develop skills in:

* Python Programming
* Streamlit Development
* SQLite Database Management
* CRUD Operations
* Data Analysis using Pandas
* Dashboard Design
* Data Visualization
* Git & GitHub Workflow
* Software Project Documentation

---

## 🔮 Future Enhancements

* User Authentication
* Multi-user Support
* Barcode Scanner Integration
* OCR Receipt Processing
* Email Notifications
* Mobile Application
* AI-Based Stock Prediction
* Cloud Database Integration
* Real-Time Inventory Synchronization

---

## 🧪 Testing

The application was tested for:

* Inventory CRUD Operations
* Dashboard Analytics
* Alert Generation
* Database Connectivity
* Shopping List Generation

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push to GitHub
5. Open a Pull Request

---

## 📄 License

This project is developed for educational and portfolio purposes.

---

## 👩‍💻 Author

**Shweta Singh**

B.Tech – Electronics & Computer Engineering

Passionate about:

* Full Stack Development
* Python Development
* Data Analytics
* Software Engineering

---

⭐ If you found this project useful, consider giving the repository a star.
