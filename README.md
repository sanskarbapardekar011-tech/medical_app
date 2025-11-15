# Medical App – User Signup & Login System (Django)

A Django web application that supports **signup**, **login**, **user type detection**, and **separate dashboards** for **Patients** and **Doctors**.  
Built using Django 5, Bootstrap 5 UI, SQLite database, and Django’s built-in authentication system.

---

## 🚀 Features

### ✔ User Signup  
Signup form includes:
- First Name  
- Last Name  
- Profile Picture Upload  
- Username  
- Email  
- Password + Confirm Password  
- Address (line1, city, state, pincode)  
- User Type: **Doctor** / **Patient**

### ✔ Validation
- Password = Confirm Password  
- Django model validation  
- Clean form structure using Django ModelForms  

### ✔ Login  
- Users log in using username + password  
- System detects user type  
- Redirects:
  - Doctor → `/doctor-dashboard/`
  - Patient → `/patient-dashboard/`

### ✔ Dashboards  
Displays:
- Profile picture  
- First & last name  
- Email  
- Address  
- User type  

### ✔ Clean UI (Bootstrap 5)
All pages use responsive Bootstrap UI:
- Signup page  
- Login page  
- Patient dashboard  
- Doctor dashboard  

---

## 📁 Project Structure

medical_app/
│ manage.py
│ db.sqlite3
│
├── medical_app/
│ ├── settings.py
│ ├── urls.py
│ └── ...
│
├── accounts/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ ├── urls.py
│ └── ...
│
└── templates/
├── signup.html
├── login.html
├── patient_dashboard.html
└── doctor_dashboard.html


---

## ⚙️ Installation & Setup

### 1. Clone the repository
```sh
git clone https://github.com/<your-username>/medical_app.git
cd medical_app

2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate    # Windows

3. Install dependencies
pip install django pillow

4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Start the development server
python manage.py runserver

6. Open in browser

Signup → http://127.0.0.1:8000/signup/

Login → http://127.0.0.1:8000/login/