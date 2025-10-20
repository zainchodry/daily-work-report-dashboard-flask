# 🧾 Daily Work Report Dashboard (Flask Project)

A **Flask-based web application** for managing and tracking employees’ daily work reports.  
It allows users (employees) to submit their daily work logs with project details, hours worked, and descriptions.  
Admins can view all employees’ reports via a centralized dashboard.  

This project is built for intermediate Flask learners who want to improve **database logic, authentication, and CRUD operations** — while creating something useful for **real-world use**.

---

## 🚀 Features

### 👤 User Features
- Register and log in securely using hashed passwords  
- Submit daily work reports with project name, hours worked, and description  
- View and manage own reports in a personal dashboard  

### 👨‍💼 Admin Features
- Access all employees’ reports  
- Filter and review individual employee logs  
- Monitor daily work performance  

### 🧱 General Features
- Role-based user management (Admin / Employee)  
- Flask-WTF for form handling and validation  
- Flask-Login for secure authentication  
- SQLite database integration  
- Beautiful Bootstrap-based responsive UI  

---

## 🏗️ Tech Stack

| Component | Technology |
|------------|-------------|
| Backend Framework | Flask (Python) |
| Database | SQLite |
| Frontend | HTML, CSS, Bootstrap 5 |
| Authentication | Flask-Login |
| Forms | Flask-WTF |
| ORM | SQLAlchemy |

---

## 📂 Project Structure

```
daily_work_report/
│
├── app.py
├── requirements.txt
├── README.md
├── instance/
│   └── database.db
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── report_form.html
│   └── view_reports.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
```

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/daily-work-report-dashboard-flask.git
cd daily-work-report-dashboard-flask
```

### 2️⃣ Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # for Linux/macOS
venv\Scripts\activate     # for Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Flask app
```bash
python app.py
```

Now open your browser and visit:  
👉 http://127.0.0.1:5000/

---

## 🧠 Learning Outcomes

| Concept | Logic Learned |
|----------|----------------|
| Database Design | One-to-Many relationship (User → Reports) |
| Authentication | Flask-Login (session handling) |
| Validation | Flask-WTF forms with field validators |
| Templates | Jinja for looping & condition rendering |
| CRUD | Add, View, and List Reports |
| Role Logic | Admin vs Employee access |

---

## 🖼️ Screenshots (Add Later)

| Page | Preview |
|------|----------|
| Register | ![Register Page](static/screenshots/register.png) |
| Dashboard | ![Dashboard](static/screenshots/dashboard.png) |

---

## 🧩 Future Enhancements

- Add chart visualization (e.g., weekly report analytics)  
- Admin dashboard with advanced filters  
- Email notifications for daily submission reminders  
- Dark mode UI  

---

## 🤝 Contributing

1. Fork this repository  
2. Create a new feature branch (`git checkout -b feature-name`)  
3. Commit your changes (`git commit -m 'Add new feature'`)  
4. Push to your branch (`git push origin feature-name`)  
5. Create a pull request  

---

## 🛡️ License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 💬 Contact

**Author:** Zain Choudry (enigmatix)  
**Email:** razzaqzain546@gmail.com
**GitHub:** [@enigmatix](https://github.com/zainchodry)