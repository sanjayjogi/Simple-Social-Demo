# 🚀 Simple Social

![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![ImageKit](https://img.shields.io/badge/ImageKit-Media-blue)
![JWT](https://img.shields.io/badge/Auth-JWT-orange)
![Async](https://img.shields.io/badge/DB-Async-purple)

Simple Social is a lightweight social media demo application built using **FastAPI**, **Streamlit**, and **ImageKit**.

## 🌐 Live Demo  
👉 https://simplesocial.streamlit.app


## 🏗 Architecture Diagram

![Architecture Diagram](assets/architecture.png)

Users can:

✔ Sign up & log in  
✔ Upload images & videos  
✔ Add captions  
✔ View posts in a feed  
✔ Delete their own posts  

This project demonstrates a full-stack Python architecture combining an async API backend with an interactive UI.

---

## 🧱 Tech Stack

### **Backend**
- FastAPI
- SQLAlchemy (Async)
- FastAPI Users (JWT Authentication)
- PostgreSQL / SQLite (Development)

### **Frontend**
- Streamlit

### **Media Storage**
- ImageKit

---

## ✨ Features

- JWT-based authentication
- User registration & login
- Image & video uploads
- Caption support
- Feed sorted by latest posts
- Owner-only delete functionality
- Cloud media storage (ImageKit)
- Async database operations

---

## 📂 Project Structure

```
Simple-Social/
│
├── app/
│   ├── app.py          # FastAPI application
│   ├── db.py           # Database models & session
│   ├── users.py        # Authentication setup
│   ├── images.py       # ImageKit configuration
│   ├── schemas.py      # Pydantic schemas
│
├── frontend.py         # Streamlit UI
├── main.py             # Uvicorn entry point
├── requirements.txt
└── README.md
```

---
## ⚙️ Environment Variables

Create a `.env` file in the project root:

```
JWT_SECRET=your_long_random_secret
IMAGEKIT_PRIVATE_KEY=your_private_key
IMAGEKIT_URL_ENDPOINT=https://ik.imagekit.io/your_id
```

---

## 🗄 Database Configuration

### Development (SQLite)

```python
DATABASE_URL = "sqlite+aiosqlite:///./test.db"
```
### Production (PostgreSQL)
```python
DATABASE_URL = "postgresql+asyncpg://USER:PASSWORD@HOST:PORT/DBNAME"
```

## ▶️ Running the Frontend (Streamlit)

Start the Streamlit UI:

```bash
streamlit run frontend.py
```

Frontend URL:

```
http://localhost:8501
```

---

## 📸 Upload Flow

Streamlit → FastAPI → ImageKit → Stored URL → Database → Feed

All media files are stored in ImageKit, ensuring CDN delivery and scalability.

---

## 🔐 Authentication

Handled using **FastAPI Users**:

- JWT strategy
- Secure password hashing
- `/auth/register`
- `/auth/jwt/login`
- `/users/me`

---

## ❗ Important Notes

- SQLite is for development only
- Use PostgreSQL in production
- Store secrets in environment variables
- ImageKit private key is required for uploads
- Windows users must ensure files are properly closed after upload

---

## 🚀 Deployment Strategy (Recommended)

| Component | Platform |
|----------|-----------|
| Backend  | Render / Railway |
| Frontend | Streamlit Cloud |
| Database | PostgreSQL |
| Media    | ImageKit |

---

## 🎯 Purpose of Project

This project demonstrates:

✔ Async FastAPI backend design  
✔ JWT authentication flows  
✔ Cloud media storage integration  
✔ Interactive Streamlit UI  
✔ Real-world debugging scenarios  

---

## 📜 License

This project is intended for educational & demonstration purposes.

---

## 👋 Author

Built to explore FastAPI, Streamlit, and modern Python full-stack patterns.
