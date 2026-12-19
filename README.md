# CST1510 Data App

## Project Overview

This is a Streamlit web application for exploring COVID-19 data by country. It includes interactive dashboards, data management and an AI assistant.

## Features

- User registration and login
- Search and sort data
- View COVID-19 statistics
- Interactive dashboard
- Add, edit and delete records
- Ask AI questions about the dataset

## Project Structure

- `main.py` — Main application
- `pages/` — Streamlit pages
- `app_model/` — Application functions
- `DATA/` — Dataset and database
- `fetch_data.py` — Retrieves data
- `load_data.py` — Loads data into the database
- `requirements.txt` — Python libraries

## How to Run

Install the required libraries:

    python -m pip install -r requirements.txt

Load the data if needed:

    python load_data.py

Start the application:

    python -m streamlit run main.py

## Ask AI

The Ask AI page uses Groq to answer questions based on a summary of the dataset.

Example question

What is the average number of cases?

## Module

CST1510

Week 12 — Intelligence and Deployment