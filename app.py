"""
BINCOM 2011 Election Results System
====================================
A beginner-friendly Flask web application.

HOW TO RUN:
1. Install dependencies:
   pip install flask mysql-connector-python

2. Import the database:
   mysql -u root -p < bincom_test.sql
   (Enter your MySQL password when prompted)

3. Update DB_CONFIG below with your MySQL credentials

4. Run the app:
   python app.py

5. Open your browser at: http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "bincom_election_secret_key"  # Needed for flash messages

# ============================================================
# DATABASE CONFIGURATION — Change these to match your MySQL setup
# ============================================================
DB_CONFIG = {
    "host": "localhost",
    "user": "root",          # Your MySQL username
    "password": "omole@2007",          # Your MySQL password
    "database": "bincomphptest"
}

def get_db_connection():
    """Creates and returns a database connection."""
    return mysql.connector.connect(**DB_CONFIG)


# ============================================================
# ROUTE 1: Home Page
# ============================================================
@app.route("/")
def home():
    return render_template("home.html")


# ============================================================
# ROUTE 2: Question 1 — View results for a single polling unit
# ============================================================
@app.route("/polling-unit", methods=["GET", "POST"])
def polling_unit():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Load all LGAs for the first dropdown (Delta State = 25)
    cursor.execute("SELECT lga_id, lga_name FROM lga WHERE state_id = 25 ORDER BY lga_name")
    lgas = cursor.fetchall()

    selected_lga = request.form.get("lga_id") or request.args.get("lga_id")
    selected_ward = request.form.get("ward_id") or request.args.get("ward_id")
    selected_pu = request.form.get("pu_uniqueid") or request.args.get("pu_uniqueid")

    wards = []
    polling_units = []
    results = []
    pu_name = None

    # Load wards when an LGA is chosen
    if selected_lga:
        cursor.execute(
            "SELECT ward_id, ward_name FROM ward WHERE lga_id = %s ORDER BY ward_name",
            (selected_lga,)
        )
        wards = cursor.fetchall()

    # Load polling units when a ward is chosen
    if selected_ward:
        cursor.execute(
            """SELECT uniqueid, polling_unit_name 
               FROM polling_unit 
               WHERE ward_id = %s 
               ORDER BY polling_unit_name""",
            (selected_ward,)
        )
        polling_units = cursor.fetchall()

    # Load results when a polling unit is chosen
    if selected_pu:
        cursor.execute(
            "SELECT polling_unit_name FROM polling_unit WHERE uniqueid = %s",
            (selected_pu,)
        )
        pu_row = cursor.fetchone()
        pu_name = pu_row["polling_unit_name"] if pu_row else "Unknown"

        cursor.execute(
            """SELECT party_abbreviation, party_score 
               FROM announced_pu_results 
               WHERE polling_unit_uniqueid = %s
               ORDER BY party_score DESC""",
            (selected_pu,)
        )
        results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "polling_unit.html",
        lgas=lgas,
        wards=wards,
        polling_units=polling_units,
        results=results,
        pu_name=pu_name,
        selected_lga=selected_lga,
        selected_ward=selected_ward,
        selected_pu=selected_pu
    )


# ============================================================
# ROUTE 3: Question 2 — Summed results for all PUs in an LGA
# ============================================================
@app.route("/lga-results", methods=["GET", "POST"])
def lga_results():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Load all LGAs in Delta State
    cursor.execute("SELECT lga_id, lga_name FROM lga WHERE state_id = 25 ORDER BY lga_name")
    lgas = cursor.fetchall()

    selected_lga = request.form.get("lga_id") or request.args.get("lga_id")
    summed_results = []
    lga_name = None
    polling_unit_count = 0

    if selected_lga:
        # Get LGA name
        cursor.execute("SELECT lga_name FROM lga WHERE lga_id = %s", (selected_lga,))
        lga_row = cursor.fetchone()
        lga_name = lga_row["lga_name"] if lga_row else "Unknown"

        # Count how many polling units are in this LGA
        cursor.execute(
            "SELECT COUNT(*) AS total FROM polling_unit WHERE lga_id = %s",
            (selected_lga,)
        )
        polling_unit_count = cursor.fetchone()["total"]

        # KEY QUERY: Sum all party scores from all polling units in this LGA
        # We go: lga → polling_unit → announced_pu_results
        cursor.execute(
            """SELECT r.party_abbreviation, SUM(r.party_score) AS total_score
               FROM announced_pu_results r
               JOIN polling_unit pu ON r.polling_unit_uniqueid = pu.uniqueid
               WHERE pu.lga_id = %s
               GROUP BY r.party_abbreviation
               ORDER BY total_score DESC""",
            (selected_lga,)
        )
        summed_results = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "lga_results.html",
        lgas=lgas,
        summed_results=summed_results,
        lga_name=lga_name,
        selected_lga=selected_lga,
        polling_unit_count=polling_unit_count
    )


# ============================================================
# ROUTE 4: Question 3 — Add results for a new polling unit
# ============================================================
@app.route("/add-result", methods=["GET", "POST"])
def add_result():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Load LGAs
    cursor.execute("SELECT lga_id, lga_name FROM lga WHERE state_id = 25 ORDER BY lga_name")
    lgas = cursor.fetchall()

    # Get all unique party names from existing results
    cursor.execute(
        "SELECT DISTINCT party_abbreviation FROM announced_pu_results ORDER BY party_abbreviation"
    )
    parties = [row["party_abbreviation"] for row in cursor.fetchall()]

    selected_lga = request.form.get("lga_id") or request.args.get("lga_id")
    selected_ward = request.form.get("ward_id") or request.args.get("ward_id")
    selected_pu = request.form.get("polling_unit_uniqueid") or request.args.get("polling_unit_uniqueid")

    wards = []
    polling_units = []

    if selected_lga:
        cursor.execute(
            "SELECT ward_id, ward_name FROM ward WHERE lga_id = %s ORDER BY ward_name",
            (selected_lga,)
        )
        wards = cursor.fetchall()

    if selected_ward:
        cursor.execute(
            """SELECT uniqueid, polling_unit_name 
               FROM polling_unit 
               WHERE ward_id = %s 
               ORDER BY polling_unit_name""",
            (selected_ward,)
        )
        polling_units = cursor.fetchall()

    # Handle form submission (saving results)
    if request.method == "POST" and request.form.get("action") == "save":
        pu_id = request.form.get("polling_unit_uniqueid")
        entered_by = request.form.get("entered_by", "Web User")
        user_ip = request.remote_addr

        if not pu_id:
            flash("Please select a polling unit before submitting.", "error")
        else:
            # Check if results already exist for this polling unit
            cursor.execute(
                "SELECT COUNT(*) AS cnt FROM announced_pu_results WHERE polling_unit_uniqueid = %s",
                (pu_id,)
            )
            existing = cursor.fetchone()["cnt"]

            if existing > 0:
                flash(f"Results for this polling unit already exist ({existing} entries found).", "error")
            else:
                saved_count = 0
                for party in parties:
                    score_key = f"score_{party}"
                    score = request.form.get(score_key, "0").strip()

                    # Skip empty/zero entries
                    if not score:
                        score = 0

                    try:
                        score = int(score)
                    except ValueError:
                        score = 0

                    cursor.execute(
                        """INSERT INTO announced_pu_results 
                           (polling_unit_uniqueid, party_abbreviation, party_score, entered_by_user, user_ip_address, last_updated_by)
                           VALUES (%s, %s, %s, %s, %s, %s)""",
                        (pu_id, party, score, entered_by, user_ip, entered_by)
                    )
                    saved_count += 1

                conn.commit()
                flash(f"Results saved successfully for {saved_count} parties!", "success")
                return redirect(url_for("add_result"))

    cursor.close()
    conn.close()

    return render_template(
        "add_result.html",
        lgas=lgas,
        wards=wards,
        polling_units=polling_units,
        parties=parties,
        selected_lga=selected_lga,
        selected_ward=selected_ward,
        selected_pu=selected_pu
    )


# ============================================================
# Run the app
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("  BINCOM Election System Starting...")
    print("  Open: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True)
