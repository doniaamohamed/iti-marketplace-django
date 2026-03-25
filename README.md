# Marketplace Django App

A simple Django marketplace application built with Python.

## Features
- Products list with name, price, and image
- Product details page
- About Us page
- Contact Us page

## Tech Stack
- Python
- Django 6.0.3

## Setup & Installation

### 1. Clone the repository
git clone https://github.com/yourusername/django-marketplace.git
cd django-marketplace

### 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\Activate.ps1

### 3. Install dependencies
pip install django

### 4. Run the server
cd marketplace
python manage.py migrate
python manage.py runserver

## Pages
- `/products/` — List of all products
- `/products/<id>/` — Product details
- `/about/` — About us
- `/contact/` — Contact us
