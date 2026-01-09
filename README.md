# 💰 Daily Expense Tracker (Streamlit)

A beginner-friendly **Streamlit web application** that helps users track daily expenses, analyze monthly spending, and visualize expense distribution through interactive charts.

This project is built to understand the fundamentals of **Streamlit**, **state management**, **data visualization**, and **GitHub workflow**.

---

## 🚀 Features

- ➕ Add daily expenses with **amount, category, and date**
- 💾 Automatically saves data to a **CSV file**
- 🔍 Filter expenses by **category** and **month**
- 📊 View total spending and number of expenses
- 📈 Category-wise expense visualization using bar charts
- 🧭 Clean and simple dashboard-style UI using Streamlit

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **CSV** (for data storage)
- **Git & GitHub**

---

## 📂 Project Structure

streamlit-expense-tracker/
│
├── expense_app.py # Main Streamlit application
├── requirements.txt # Required Python libraries
├── README.md # Project documentation
└── .gitignore # Ignored files (CSV, cache, etc.)

yaml
Copy code

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/RashmiNadagouda/streamlit-expense-tracker.git
cd streamlit-expense-tracker
2️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
3️⃣ Run the Streamlit app
bash
Copy code
python -m streamlit run expense_app.py
The application will open automatically in your browser at:

arduino
Copy code
http://localhost:8501
📊 Application Overview
Users can add expenses from the sidebar

Data is stored persistently in a CSV file

Filters allow monthly and category-wise analysis

Charts update automatically based on selected filters

📚 What I Learned from This Project
Basics of Streamlit and reactive programming

Using st.session_state to persist data

Creating interactive dashboards using Python

Handling CSV-based data storage

Using Git and GitHub for version control

🌱 Future Enhancements
Monthly and yearly comparison charts

Budget and savings goal tracking

Downloadable monthly reports

User authentication system

Database integration

👩‍💻 Author
Rashmi Nadagouda
GitHub: https://github.com/RashmiNadagouda