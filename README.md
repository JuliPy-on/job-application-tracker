# 📊 Job Application Tracker

> A Django-powered web application to track your job applications and stay organized during your job search journey.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-green?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- 📊 **Dashboard** with real-time application statistics
- 🎯 **Status Tracking**: Applied → Viewed → Interview → Offer → Rejected
- 📋 **Smart Clipboard Paste**: Auto-fill company and position from copied job postings
- 📝 **Notes System**: Add custom notes for each application
- 🔗 **URL Storage**: Keep track of job posting links
- ✏️ **Full CRUD**: Create, Read, Update, Delete applications
- 📅 **Date Tracking**: Automatically record when you applied
- 🎨 **Clean UI**: Modern, responsive design with Bootstrap 5
- 🌐 **Bilingual Code**: Comments in both English and Russian for better understanding

---

## 🖼️ Screenshots

### Dashboard
*Main page showing all applications with statistics*

### Add Application
*Smart form with clipboard paste feature*

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12+
- pip
- Virtual environment (recommended)

### Installation

1️⃣ **Clone the repository**
```bash
git clone  https://github.com/JuliPy-on/job-application-tracker.git
cd job-application-tracker
```

2️⃣ **Create and activate virtual environment**
```bash
# Create virtual environment, Создать виртуальное окружение
python3 -m venv venv

# Activate (Mac/Linux), Активировать на Mac/Linux
source venv/bin/activate

# Activate (Windows), Активировать на Windows
venv\Scripts\activate
```

3️⃣ **Install dependencies**
```bash
pip install -r requirements.txt
```

4️⃣ **Run migrations**
```bash
python manage.py migrate
```

5️⃣ **Create a superuser** (for admin access)
```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

6️⃣ **Start the development server**
```bash
python manage.py runserver
```

7️⃣ **Open your browser**

Navigate to: `http://127.0.0.1:8000/`

---

## 💡 Usage

### Adding an Application (Quick Method)

1. Open any job posting in your browser
2. Select all text (`Cmd+A` / `Ctrl+A`) or select the required text manually
3. Copy (`Cmd+C` / `Ctrl+C`)
4. In the app, click **"+ Add Application"**
5. Click **"📋 Paste Job Info from Clipboard"**
6. Fields auto-fill! ✨
7. Adjust if needed and save

### Adding an Application (Manual Method)

1. Click **"+ Add Application"**
2. Fill in the form manually
3. Click **"Add Application"**

### Managing Applications

- **View all**: Main dashboard shows all applications with statistics
- **Edit**: Click ✏️ icon next to any application
- **Delete**: Click 🗑️ icon to remove
- **View link**: Click 🔗 to open job posting

### Admin Panel

Access advanced features at: `http://127.0.0.1:8000/admin/`

---

## 📁 Project Structure
```
job-application-tracker/
├── 📂 job_tracker_project/     # Django project settings
│   ├── settings.py             # Main configuration
│   ├── urls.py                 # Root URL routing
│   └── wsgi.py                 # WSGI config
│
├── 📂 tracker/                 # Main application
│   ├── 📂 migrations/          # Database migrations
│   ├── 📂 templates/           # HTML templates
│   │   └── 📂 tracker/
│   │       ├── base.html       # Base template
│   │       ├── job_list.html   # Dashboard
│   │       ├── job_form.html   # Add/Edit form
│   │       └── job_confirm_delete.html
│   ├── 📂 static/              # Static files
│   │   └── 📂 tracker/
│   │       └── 📂 images/
│   │           └── favicon.svg # Site icon
│   ├── models.py               # Database models
│   ├── views.py                # View functions
│   ├── urls.py                 # App URL routing
│   └── admin.py                # Admin configuration
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Django 6.0** | Backend framework |
| **SQLite** | Database |
| **Bootstrap 5** | Frontend styling |
| **JavaScript (ES6)** | Client-side interactivity |
| **Clipboard API** | Smart paste functionality |

---

## 🎯 Application Statuses

| Status | Badge Color | Meaning |
|--------|-------------|---------|
| 🟨 **Applied** | Yellow | Application submitted |
| 🔵 **Viewed** | Blue | Application was viewed by employer |
| 🟢 **Interview** | Green | Interview scheduled/completed |
| 🟦 **Offer** | Primary Blue | Job offer received |
| 🔴 **Rejected** | Red | Application rejected |

---

## 🔮 Future Enhancements

- [ ] 🔍 Filter applications by status
- [ ] 📊 Export data to CSV/Excel
- [ ] 📧 Email reminders for follow-ups
- [ ] 📈 Analytics dashboard with charts
- [ ] 🔔 Browser notifications for upcoming interviews
- [ ] 🏢 Company research integration
- [ ] 📱 Mobile app version
- [ ] 🌙 Dark mode toggle
- [ ] 🔐 User authentication system (multi-user support)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 Code Style Notes

- All code follows PEP 8 guidelines
- Comments are written in **both English and Russian** for better understanding
```python
  # Get all applications / Получить все заявки
  jobs = JobApplication.objects.all()
```
- Variable names and function names are in English
- User-facing text is in English

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👩‍💻 Author

- GitHub: [@JuliPy-on](https://github.com/JuliPy-on)
- LinkedIn: [Julia Smirnova](https://www.linkedin.com/in/juliasmirnova00)

---

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Team
- Stack Overflow Community
- Everyone who's ever struggled with job hunting 💪

---

## 🖼️ Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)
*Main page showing all applications with statistics*

### Add Application Form
![Add Form](screenshots/add-form.png)
![Add Form](screenshots/add-form().png)
*Smart form with clipboard paste feature*
```

---


<div align="center">

**Made with ❤️ and ☕ by a job seeker, for job seekers**

⭐ Star this repo if it helped you! ⭐

</div>