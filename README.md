# 🌤️ Weather Alert Pipeline

A real-time weather monitoring pipeline with automated email alerts and an interactive Streamlit dashboard — built with Python, OpenWeatherMap API, and SQLite.

---

## 📌 Project Overview

This project implements an end-to-end data pipeline that continuously collects weather data from multiple cities, stores it in a local database, evaluates configurable thresholds, and automatically sends email alerts when conditions are breached.

This project demonstrates skills in:
- REST API Integration & Data Ingestion
- Pipeline Scheduling & Automation
- Database Design & Management (SQLite)
- Real-time Dashboard Development (Streamlit)
- Secure Credential Management (.env)

---

## 📊 Dashboard Pages

| Page | Description |
|---|---|
| **Live Monitor** | Current weather conditions per city (temperature, humidity, wind speed) |
| **History** | Line charts with weather trends over the last 24 hours |
| **Alerts Log** | Full log of all triggered alerts with city and alert type breakdown |

---

## 🔔 Alert Thresholds

Alerts are automatically triggered and sent via email when any of the following thresholds are breached:

| Condition | Default Threshold |
|---|---|
| High Temperature | > 35°C |
| Low Temperature | < 0°C |
| High Humidity | > 90% |
| High Wind Speed | > 50 km/h |

> All thresholds are fully configurable via `config.py`.

---

## ⚙️ How It Works

```
[OpenWeatherMap API]
        ↓
   fetcher.py       ← collects weather data every X minutes
        ↓
   database.py      ← stores history in SQLite
        ↓
   alerts.py        ← checks thresholds → sends email alert
        ↓
   app.py           ← displays live data and history on Streamlit
```

---

## 🛠️ Tech Stack

- **Language:** Python 3.11+
- **Data Ingestion:** Requests, OpenWeatherMap API
- **Storage:** SQLite, Pandas
- **Alerting:** SMTP (Gmail)
- **Dashboard:** Streamlit, Plotly
- **Security:** python-dotenv
- **Version Control:** Git & GitHub

---

## 📁 Project Structure

- **data/** — SQLite database (`weather_history.db`)
- **src/** — Core modules: `fetcher.py`, `database.py`, `alerts.py`
- **app/** — Streamlit dashboard (`app.py`)
- `scheduler.py` — Runs the pipeline on a schedule
- `config.py` — Loads settings and credentials from `.env`
- `.env.example` — Environment variables template
- `requirements.txt` — Python dependencies
- `README.md` — Project documentation

---

## ⚙️ Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/rafacorte1/weather-alert-pipeline.git
cd weather-alert-pipeline
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Mac/Linux:
```bash
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Copy the `.env.example` file and fill in your credentials:

```bash
cp .env.example .env
```

Then edit `.env` with your values:

```
API_KEY=your_openweathermap_api_key
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECEIVER=your_email@gmail.com
```

> 🔑 Get a free OpenWeatherMap API key at [openweathermap.org](https://openweathermap.org/api)
> 🔐 For Gmail, use an App Password instead of your account password — [learn how here](https://support.google.com/accounts/answer/185833)

**5. Configure monitored cities and thresholds**

Edit `config.py` to set the cities you want to monitor and adjust alert thresholds as needed.

**6. Run the pipeline**

Open two terminals:

Terminal 1 — Start the data pipeline:
```bash
python scheduler.py
```

Terminal 2 — Start the dashboard:
```bash
streamlit run app/app.py
```

---

## 📈 Key Highlights

- Fully automated pipeline running on a configurable interval
- Email alerts triggered in real time when weather thresholds are breached
- Historical data stored locally and visualized interactively
- Secure credential management — no sensitive data exposed in the codebase
- Easily extensible to support more cities, metrics, or alert channels (e.g. Slack)

---

## 👤 Author

**Rafael Corte**
Data Analyst & Automation Specialist

[![LinkedIn](https://img.shields.io/badge/LinkedIn-rafaelcorte-blue?logo=linkedin)](https://linkedin.com/in/rafaelcorte)
[![GitHub](https://img.shields.io/badge/GitHub-rafacorte1-black?logo=github)](https://github.com/rafacorte1)

---

## 📄 License

This project is licensed under the MIT License.
