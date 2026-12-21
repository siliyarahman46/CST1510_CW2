# CST1510 Data App

A Streamlit app for exploring COVID-19 statistics by country. It includes a dashboard, data management, account login, and an AI assistant that answers questions using a summary of the dataset.

## About

This app helps users explore and compare COVID-19 statistics for countries and continents. The data comes from the [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries).

## Features

- Register and log in to an account
- Search and sort COVID-19 records
- View charts and statistics on the Dashboard page
- Add, edit, and delete records on the Manage page
- Ask questions about the dataset on the Ask AI page

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Web app | Streamlit |
| Database | SQLite |
| Data processing | pandas, requests |
| Password security | bcrypt |
| AI service | Groq |

## Getting Started

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

To download and load the data locally:

```bash
python fetch_data.py
python load_data.py
```

Start the app:

```bash
python -m streamlit run main.py
```

## Configuration

The Ask AI page needs a Groq API key. For local use, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key:

```toml
AI_API_KEY = "your-key-here"
```

Keep `.streamlit/secrets.toml` private. For the deployed app, add the key through the app’s Streamlit Cloud secrets settings. Never commit the real key to GitHub.

## Usage

1. Register an account and log in.
2. Use **Data** to search and sort records.
3. Use **Dashboard** to explore charts and statistics.
4. Use **Manage** to add, edit, or delete a record.
5. Use **Ask AI** to ask a question about the dataset.

## Project Structure

```text
CST1510_CW2/
├── main.py
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── app_model/
│   ├── ai.py
│   ├── db.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   └── users.py
├── tests/
│   └── test_project.py
├── DATA/
│   └── raw.csv
├── .streamlit/
│   └── secrets.toml.example
├── fetch_data.py
├── load_data.py
├── requirements.txt
└── README.md
```

## Security

- Passwords are hashed with bcrypt; plain-text passwords are not stored.
- SQL queries use placeholders for user-provided values.
- The real Groq API key is kept out of the GitHub repository.
- `DATA/app.db` is a local database file and is not committed.

## Deployment

The app is deployed on Streamlit Community Cloud:

[Open the CST1510 Data App](https://siliya-covid-data.streamlit.app)

The hosted SQLite database uses local storage, so changes made to accounts or records may not persist after the hosted app restarts.

## Author

**Siliya Manakandathil**  
CST1510 — Middlesex University  
[GitHub repository](https://github.com/siliyarahman46/CST1510_CW2)

## Acknowledgements

- **Data:** [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** Python, Streamlit, pandas, requests, SQLite, and bcrypt
- **Generative AI:** ChatGPT was used for project-code assistance and debugging. Groq powers the Ask AI feature.