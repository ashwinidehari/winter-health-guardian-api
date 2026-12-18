# Winter Health & AQI Guardian API

A FastAPI backend service that checks real-time winter weather and air quality (AQI) for any city, saves user health profiles, and generates personalized winter safety precautions using AI.

## Live Demo

- **Primary Live Demo (AWS EC2):** http:// 13.201.224.38 /docs
- **Backup Live Demo (Render):** https:// winter-health-guardian-api . onrender . com /docs

*(Note: The primary server runs on AWS EC2 for instant response. If testing the Render backup link, the first request may take 30–50 seconds to wake up.)*



## What This Project Does

- **Live Weather & AQI Alerts (`GET /health-alert/{city}`):** Fetches current temperature and US AQI data using Open-Meteo APIs and categorizes the health risk level.
- **Personalized AI Health Advice (`GET /ai-advice/{city}`):** Takes the city's live temperature, AQI, and a user's specific condition (like asthma or outdoor running) to suggest 3 practical winter precautions.
- **User Profiles (`POST /users/`, `GET /users/`):** Stores and retrieves user details and health sensitivity notes using SQLAlchemy and SQLite.

## Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **Database:** SQLite with SQLAlchemy ORM
- **External APIs:** Open-Meteo (Weather, Air Quality, Geocoding) & Groq API
- **Hosting:** Render (cloud-ready for AWS EC2 / App Runner)

## Project Files

- `app.py` - Main FastAPI routes and API integration logic
- `models.py` - SQLAlchemy database table definitions
- `database.py` - SQLite connection and session setup
- `requirements.txt` - Required Python packages

## How to Run Locally

1. Clone this repository:
   `git clone https://github.com/ashwinidehari/winter-health-guardian-api.git`


2. Install the required libraries:
   `pip install -r requirements.txt`

3. Create a `.env` file in the project folder and add your Groq API key:
   `GROQ_API_KEY=your_api_key_here`

4. Run the FastAPI server:
   `uvicorn app:app --reload`

