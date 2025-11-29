🥛 Surves Dairy – Online Dairy Product Ordering System

Complete Django Web Application (Production-Ready)

Live Website: https://survesdairy.pythonanywhere.com

📌 Overview

Surves Dairy is a full-stack online ordering system built for a real dairy business.
Customers can order Desi Eggs, Desi Chicken, Gir Gai Milk, and Gir Gai Ghee through a clean and modern website.

The system supports:

Add to Cart

Checkout

COD & UPI (manual verification)

Order management

Admin dashboard

Automatic WhatsApp/SMS alerts to the owner when a new order is placed

This project is fully deployed on PythonAnywhere with a production-ready Django setup.

🚀 Features
🛒 Customer Features

Homepage displaying all dairy products

Product catalog with pricing & quantity selection

Add to Cart + Cart management

Checkout with:

Full name

Phone

Address

Payment method (COD / UPI)

Order Confirmation Page

Mobile-optimized responsive UI

Contact buttons:

Click to call

WhatsApp message

Google Maps location

🔑 Admin Features

Django Admin Login

Add / Edit products

Manage orders

View order details with:

Product list

Quantities

Prices

Payment status

Mark payment as confirmed

Track all orders chronologically

📲 SMS / WhatsApp Alert (Twilio Integration)

Whenever a customer places an order, the admin receives a message:

New Surves Dairy order #12
Name: John Doe
Phone: 9876543210
Total: ₹450
Payment: COD

Items:
Desi Eggs x12 piece
Gir Gai Milk x2 litre


This ensures the dairy owner never misses an order.

🧰 Tech Stack

Frontend

HTML5

CSS3

JavaScript

Bootstrap

Backend

Python 3

Django 5

SQLite (local) / PythonAnywhere file-based DB

Deployment

PythonAnywhere

WSGI server

Static files via Django collectstatic

Integrations

Twilio API (SMS Notifications)

📁 Project Structure
surves_dairy/
│
├── core/                 # Django project settings
│── store/                # Main application (products, orders, cart)
│── templates/            # HTML templates
│── static/               # CSS, JS, images
│── staticfiles/          # Production static files (PythonAnywhere)
│── db.sqlite3            # Local database
│── requirements.txt      # Dependencies
│── manage.py             # Django entry point

⚙️ Installation (Local Setup)
1️⃣ Clone the repository
git clone https://github.com/RITZ124/surves-dairy.git
cd surves-dairy

2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run migrations
python manage.py migrate

5️⃣ Create superuser
python manage.py createsuperuser

6️⃣ Start server
python manage.py runserver

📦 Environment Variables

Create a .env (or configure via WSGI file / PythonAnywhere):

TWILIO_ACCOUNT_SID=xxxx
TWILIO_AUTH_TOKEN=xxxx
TWILIO_FROM_NUMBER=+1XXXXXXX
ADMIN_PHONE_NUMBER=+918624920565

🛜 Production Deployment (PythonAnywhere)

Steps performed during deployment:

Uploaded Django project via ZIP

Created Python virtualenv

Installed dependencies

Updated WSGI file

Set environment variables

Mapped static files

Ran collectstatic

Reloaded web app

🧪 Order Flow

Customer visits homepage

Adds products to cart

Goes to checkout

Fills shipping details & selects payment method

On submit:

Order is saved

Order items saved

Cart is cleared

Admin receives SMS

Success page is shown
