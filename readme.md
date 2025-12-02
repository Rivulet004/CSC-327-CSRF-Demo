# CSRF Demonstration in Django

## Project Overview

This project demonstrates **Cross-Site Request Forgery (CSRF)** vulnerabilities and Django’s built-in protections against them. Using a simple **banking application**, this project allows users to experience:

1. **How CSRF attacks work**  
2. **The impact of missing CSRF protections**  
3. **How Django prevents CSRF attacks using tokens**

The application contains:

- **Insecure Transfer Page** – vulnerable to CSRF attacks  
- **Secure Transfer Page** – protected by Django’s CSRF tokens  

---

## Educational Goals

- Show the mechanics of a CSRF attack using session-based authentication  
- Highlight real-world consequences of unprotected endpoints  
- Demonstrate Django’s CSRF defense in practice  
- Provide a live demonstration environment for learning

---

## Features

- User authentication: Sign up, Login, Logout  
- Automatic balance allocation (new users start with $1000)  
- Secure and insecure money transfer endpoints  
- CSRF attack simulation with attacker HTML pages  
- Bootstrap 5 responsive UI with user-friendly design  
- Dashboard showing current balance and success/error messages

---

## Installation Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Rivulet004/CSC-327-CSRF-Demo.git
cd csrf_demo
````

### 2. Create a virtual environment

```bash
python -m venv .venv
# Activate environment
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

### 6. Open in browser

* Visit `http://127.0.0.1:8000/signup/` to create a new user.
* Visit `http://127.0.0.1:8000/login/` to log in.

---

## Usage Instructions

### **Step 1: Sign Up**

* Fill in a username and password (with confirmation).
* New users start with `$1000` balance.

### **Step 2: Log In**

* Use the same credentials to log in.
* You will be redirected to a default transfer page (secure or insecure).

### **Step 3: Perform Money Transfer**

#### Secure Transfer:

1. Navigate to `/transfer-secure/`
2. Enter recipient username and transfer amount
3. Submit the form – CSRF token is automatically included
4. If token is missing or invalid, Django blocks the request and shows a 403 error

#### Insecure Transfer:

1. Navigate to `/transfer-insecure/`
2. Enter recipient username and transfer amount
3. Submit the form – no CSRF token required
4. This endpoint can be exploited by attacker pages

### **Step 4: Demonstrate CSRF Attack**

* Open `attacker.html` while logged in as a victim user
* The form will auto-submit (or you can manually submit) and transfer money to the attacker
* Visit `secure_attacker.html` to attempt the same attack on the **secure endpoint** – the request will fail

---

## Project Structure

```
csrf_demo/
├── csrf_demo/          # Project settings and URL configuration
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── main/               # App files
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── signup.html
│   │   ├── transfer_secure.html
│   │   └── transfer_insecure.html
│   └── ...
├── attacker.html        # CSRF attack simulation (insecure)
├── secure_attacker.html # CSRF attack simulation (secure)
├── db.sqlite3           # Database
├── manage.py
└── README.md
```

---

## How It Works

### **CSRF Attack**

* Web browsers automatically include cookies in requests
* If a logged-in user visits a malicious website, it can send a **POST request** to your application without the user’s knowledge
* In the insecure endpoint, the attack executes because the server **does not verify the request origin**

### **Django CSRF Protection**

* Django includes `CsrfViewMiddleware` by default
* Forms must include `{% csrf_token %}`
* On submission, Django verifies the token matches the user session
* If missing or invalid, the request is **blocked with a 403 Forbidden response**

### **Demonstration**

* The project includes **attacker HTML pages**:

  * `attacker.html` targets the insecure endpoint
  * `secure_attacker.html` targets the secure endpoint
* Users can see the difference: insecure requests succeed, secure requests are blocked

---

## Security Lessons Learned

* CSRF is a **serious web security threat** for session-based authentication
* All state-changing operations (POST, PUT, DELETE) must be protected
* Always include CSRF tokens for forms in Django
* Testing with attacker pages helps understand real-world risk

---

## Dependencies

* Python 3.13+
* Django 5.2+
* Bootstrap 5 (via CDN)

---

## References

1. [Django CSRF Documentation](https://docs.djangoproject.com/en/5.2/ref/csrf/)
2. [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
3. [CSRF Demo GitHub Example](https://github.com/AdrS/csrf-demo)

---
