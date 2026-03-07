# BINCOM 2011 Election Results System
## Setup & Run Guide (For Beginners)

---

## What You're Building
A Python web app with 3 pages:
- **Page 1**: View results for any single polling unit
- **Page 2**: See total summed votes across all polling units in an LGA
- **Page 3**: Add new results for a polling unit

---

## Step-by-Step Setup

### Step 1: Install Python
Download Python from https://python.org (get version 3.8+)

### Step 2: Install Required Libraries
Open your terminal / command prompt and run:
```
pip install flask mysql-connector-python
```

### Step 3: Set Up MySQL
1. Install MySQL from https://dev.mysql.com/downloads/
2. Open MySQL and create the database:
```sql
CREATE DATABASE bincom_test;
```
3. Import the provided SQL file:
```
mysql -u root -p bincom_test < bincom_test.sql
```
Enter your MySQL password when prompted.

### Step 4: Configure Your Database Password
Open `app.py` and find this section near the top:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",         # ← Your MySQL username
    "password": "",         # ← Your MySQL password here
    "database": "bincom_test"
}
```
Change `password` to your MySQL password.

### Step 5: Run the App
In your terminal, navigate to this project folder and run:
```
python app.py
```

### Step 6: Open in Browser
Go to: **http://127.0.0.1:5000**

---

## Project File Structure
```
election_project/
├── app.py                    ← Main Python file (all routes/logic)
└── templates/
    ├── base.html             ← Shared layout (navbar, styles)
    ├── home.html             ← Home page
    ├── polling_unit.html     ← Question 1: Single polling unit results
    ├── lga_results.html      ← Question 2: LGA summed results
    └── add_result.html       ← Question 3: Add new result
```

---

## Key Concepts Explained

### What is a Route?
In `app.py`, each `@app.route(...)` defines a URL page:
- `/` → Home page
- `/polling-unit` → Question 1
- `/lga-results` → Question 2
- `/add-result` → Question 3

### What is a Chained Combo Box?
When you select an LGA, the page reloads and shows only the Wards under that LGA.
When you select a Ward, it shows only the Polling Units under that Ward.
This is done by submitting the form on every `<select>` change using `onchange="this.form.submit()"`.

### The KEY SQL Query (Question 2)
```sql
SELECT r.party_abbreviation, SUM(r.party_score) AS total_score
FROM announced_pu_results r
JOIN polling_unit pu ON r.polling_unit_uniqueid = pu.uniqueid
WHERE pu.lga_id = [chosen LGA]
GROUP BY r.party_abbreviation
ORDER BY total_score DESC
```
This joins the results table with the polling_unit table, filters by LGA, then sums each party's votes.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named flask" | Run: `pip install flask` |
| Can't connect to database | Check your password in DB_CONFIG |
| "Access denied for user" | Make sure MySQL is running and credentials are correct |
| Page not found | Make sure you're running `python app.py` first |
