# SHL Assessment Recommendation Chatbot

## 📌 Project Overview

The SHL Assessment Recommendation Chatbot is an AI-powered backend application that recommends the most suitable SHL assessments based on a user's hiring or talent evaluation requirements.

The application combines web-scraped SHL assessment data with Google's Gemini AI model to provide intelligent recommendations through a REST API built using FastAPI.

This project was developed as part of an SHL assessment recommendation assignment.

---

# ✨ Features

- AI-powered SHL assessment recommendation using Google Gemini.
- FastAPI backend with interactive Swagger documentation.
- SHL assessment data collected through web scraping.
- CSV-based assessment database.
- REST API for chat-based assessment recommendations.
- Intelligent prompt generation using assessment metadata.
- Health check endpoint for API monitoring.
- Easy to extend with additional SHL assessments.

---

# 🛠 Tech Stack

### Backend
- Python 3
- FastAPI
- Uvicorn

### AI
- Google Gemini API

### Data Processing
- Pandas

### Web Scraping
- Requests
- BeautifulSoup4

### Environment
- Python Dotenv

---

# 📁 Project Structure

```
my-project-agent/
│
├── mainm.py                 # FastAPI Backend
├── scraper.py               # SHL Web Scraper
├── shl_assessments.csv      # Scraped SHL Assessment Data
├── requirements.txt         # Project Dependencies
├── README.md                # Project Documentation
├── .env                     # Gemini API Key (Not pushed to GitHub)
├── .gitignore
└── venv/
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone <repository-url>
```

---

## 2. Move into Project

```bash
cd my-project-agent
```

---

## 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

### Windows

```bash
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

# ▶ Running the Project

Start the FastAPI server:

```bash
python -m uvicorn mainm:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoints

## GET /

Returns a welcome message.

Example Response

```json
{
  "message": "SHL Assessment Recommendation API Running"
}
```

---

## GET /health

Checks API health.

Example Response

```json
{
  "status": "ok"
}
```

---

## POST /chat

Returns AI-generated SHL assessment recommendations.

### Request

```json
{
  "message": "I need a Java developer assessment"
}
```

### Response

```json
{
  "reply": "Gemini generated recommendation...",
  "recommendations": [],
  "end_of_conversation": true
}
```

---

# 🤖 How It Works

1. SHL assessment pages are scraped using BeautifulSoup.
2. Assessment details are stored in a CSV file.
3. FastAPI loads the CSV during startup.
4. User submits a hiring requirement.
5. Gemini AI receives:
   - User query
   - Available SHL assessments
6. Gemini recommends the most relevant assessment.
7. Recommendation is returned through the REST API.

---

# 📊 Sample Query

```json
{
  "message": "Looking for an assessment for a software developer with 3 years of experience."
}
```

---

# 📦 Dependencies

Major packages used:

- FastAPI
- Uvicorn
- Pandas
- Requests
- BeautifulSoup4
- Google Generative AI
- Python Dotenv

---

# 🔒 Environment Variables

| Variable | Description |
|----------|-------------|
| GEMINI_API_KEY | Google Gemini API Key |

---

# 🚀 Future Improvements

- Conversation memory
- Multi-turn recommendations
- MongoDB integration
- Frontend interface
- Docker support
- Deployment on Render or Railway
- Authentication
- Better recommendation ranking
- Structured JSON recommendations

---

# 👨‍💻 Author

**Prashant Trivedi**

B.Tech Computer Science & Engineering (Data Science)

Python • FastAPI • AI • Data Analytics • Web Scraping

---

# 📄 License

This project was created for educational and assessment purposes.

<img width="1366" height="768" alt="Screenshot (142)" src="https://github.com/user-attachments/assets/6f3edf46-6c3d-4419-9fc3-2f81d43e875a" />
<img width="1366" height="768" alt="Screenshot (143)" src="https://github.com/user-attachments/assets/be113a71-55fb-4e8d-a830-4c5b0ce3f896" />
<img width="1366" height="768" alt="Screenshot (144)" src="https://github.com/user-attachments/assets/4723e29b-1d02-48dc-bdbc-7ca1b8bd4027" />
<img width="1366" height="768" alt="Screenshot (145)" src="https://github.com/user-attachments/assets/1fad4ba8-8fd6-43de-968f-020f1412a773" />
