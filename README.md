# Python Advanced — Homework 4: SQLAlchemy Queries (Abfragen)

This project demonstrates how to work with **SQLAlchemy ORM** in Python.  
It covers creating tables, inserting initial data, reading, updating, and performing aggregated queries using `GROUP BY` and `HAVING`.

The database used is **SQLite** and is created locally as `shop.db` when you run the project.

---

## 📘 Topics Covered
- ORM models: `Category`, `Product`
- Relationships (`relationship`, `ForeignKey`)
- CRUD operations: create, read, update
- Aggregations with `func.count` and grouping
- Filtering with `HAVING`
- Local SQLite database

---

## ⚙️ How to Run

```bash
python main.py
```

The script will automatically:
1. Create the database (`shop.db`)
2. Add categories and products
3. Display all categories with their products
4. Update the price of the product **"Smartphone"**
5. Show aggregated counts and filtered categories

---

## 🧩 Project Structure

```
app/
├── db.py          # Database connection and Base model
├── models.py      # ORM models (Category, Product)
├── seed.py        # Task 1: Initial data insertion
├── queries.py     # Tasks 2–5: Read, Update, Group, Having
main.py            # Entry point
requirements.txt   # Dependencies
README.md          # Project description
```

---

## 🧠 Notes
- All data is stored locally in `shop.db`.
- No external database connection required.
- Pure SQLAlchemy ORM solution — **no Pydantic, no Flask**.

---

## 🐙 GitHub Example Commands

```bash
git init
git add .
git commit -m "HW4: SQLAlchemy Queries (Abfragen) — clean SQLAlchemy only"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/sqlalchemy-hw4-abfragen.git
git push -u origin main
```
