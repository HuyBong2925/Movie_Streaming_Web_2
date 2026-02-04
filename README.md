# 🎬 WebPhim – Online Movie Streaming Platform (Django Fullstack)

![Python](https://img.shields.io/badge/Python-3.13-blue) ![Django](https://img.shields.io/badge/Django-5.0-green) ![MySQL](https://img.shields.io/badge/MySQL-Database-orange) ![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple)

**WebPhim** is a full-featured online movie streaming platform built with **Python Django**.  
The project focuses on automating movie content management via external APIs and optimizing user experience using modern authentication technologies.

---

## 🚀 Key Features

This project integrates several advanced techniques to solve real-world problems:

* **🔐 Hybrid Authentication System:**
    * **Google OAuth2:** One-click login with automatic synchronization of user avatar and email.
    * **SMTP Email Verification:** User registration with email verification (Gmail SMTP) to prevent fake/spam accounts.
    * **Security:** Sensitive data is managed via environment variables (`.env`) to ensure security best practices.

* **🤖 Data Automation (Data Ingestion):**
    * Direct integration with **The Movie Database (TMDB) API**.
    * Automatically fetches and synchronizes movie details, high-quality posters, cast information, and summaries (reducing manual data entry by up to 90%).

* **📺 Optimized User Experience:**
    * **Smart Slug:** Automatically generates SEO-friendly URLs and resolves issues with Chinese/Japanese/Korean movie titles.
    * **Video Player:** Supports multiple sources (MP4 files, embedded Youtube/Hydrax) with fast episode switching.
    * **UI Design:** Fully responsive interface built with Bootstrap 5, compatible with all devices.

---

## 🛠 Tech Stack

| Category | Technologies |
| :--- | :--- |
| **Backend** | Python 3.x, Django Framework |
| **Database** | MySQL (XAMPP / MariaDB) |
| **Frontend** | HTML5, CSS3, Bootstrap 5, Django Template |
| **API Integration** | TMDB (Movie Data), Google Cloud (Authentication) |
| **Services** | Gmail SMTP (Email Service) |
| **Tools** | VS Code, Postman, Git |

---

## 📸 Demo Screenshots

### 1. Home Page
Displays trending movies and newly updated content.
![Home Page](screenshots/home_page.png)

### 2. Movie Detail Page
Movie information is automatically fetched from the TMDB API, including ratings and descriptions.
![Movie Detail](screenshots/movie_detail.png)

### 3. Watch Page
Video player interface with episode selection support.
![Watch Page](screenshots/watch_page.png)

### 4. Login & Register Page
Supports Google login and secure registration form.
![Login Page](screenshots/login_page.png)

### 5. Admin Dashboard
Management area for movies, users, and data import operations.
![Admin Page](screenshots/admin_dashboard.png)

---
