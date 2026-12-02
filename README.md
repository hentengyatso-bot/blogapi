# Blog API 🚀

A fully functional RESTful CRUD (Create, Read, Update, Delete) API built with Django and Django REST Framework. This project was built to demonstrate core backend concepts such as database relationships, custom fields, and API documentation.

## ✨ Features
- **Full CRUD Operations:** Create, Read, Update, and Delete blog posts.
- **Relational Database:** One-to-Many relationship linking `Blog Posts` to `Categories`.
- **Rich Text Editing:** Integrated **CKEditor 5** for writing and formatting blog content directly from the admin panel.
- **API Documentation:** Interactive **Swagger UI** for testing endpoints and viewing API schemas.
- **Modern Admin Panel:** Customized Django admin dashboard using **Jazzmin**.
- **CORS Enabled:** Ready to be connected to a React or Vue frontend.
- **Media Uploads:** Configured to handle image uploads from the rich text editor.

## 🛠️ Tech Stack
- **Framework:** Django
- **API:** Django REST Framework (DRF)
- **Documentation:** drf-yasg (Swagger)
- **Rich Text:** django-ckeditor-5
- **Package Manager:** `uv` (Astral)
- **Database:** SQLite (Development)

## 🚀 Setup & Installation

Follow these steps to run this project locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/blogapi.git
   cd blogapi
