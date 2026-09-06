# CRM — CS50x Final Project

Customer relationship management application built as my final project for **Harvard CS50x**.

The system centralizes customers, projects, tasks, payments, notes and lead imports in one web application, with a simple dashboard for commercial and operational follow-up.

## Project purpose

Small businesses often manage customer information across spreadsheets, chats and scattered notes. This project explores how a lightweight CRM can centralize that information and make day-to-day follow-up easier.

## Main features

- Customer management
- Project tracking
- Task management
- Payment tracking
- Notes and follow-up information
- Lead imports from CSV and JSON files
- Dashboard with business metrics
- User authentication
- Persistent relational data storage

## Stack

- **Python**
- **Flask**
- **SQLite**
- **Jinja templates**
- **HTML5**
- **CSS3**
- **JavaScript**

## What I practiced

This project was developed to apply the core concepts covered in CS50x in a complete application:

- Backend development with Python
- HTTP request/response flows
- Authentication
- Relational database design
- SQL queries
- Server-rendered templates
- Form handling and validation
- Application structure
- Frontend integration

## Local development

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.\.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Initialize the database:

```bash
flask --app app init-db
```

Run the application:

```bash
flask --app app run
```

Then open:

```text
http://127.0.0.1:5000
```

## Context

This repository represents an earlier stage of my development path and complements my newer TypeScript/Next.js projects by showing my backend foundations in Python, Flask and SQL.

---

**Author:** [Misael Ledesma](https://github.com/misaelr5)
