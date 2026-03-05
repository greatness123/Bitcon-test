# Bincom Python Developer Test

A complete solution to the Bincom ICT Python developer assessment. The script analyses weekly dress colour data across five days and demonstrates several programming concepts.

## Requirements

- Python 3.10+
- `psycopg2-binary` (only needed for the PostgreSQL section)

```bash
pip install psycopg2-binary
```

## Usage

```bash
python bincom_test.py
```

## What It Does

The script loads a hardcoded dataset of dress colours recorded Monday–Friday and performs the following tasks:

### 1. Mean Colour
Computes the mean of all colour frequencies, then identifies the colour whose frequency is closest to that mean.

### 2. Most Worn Colour (Mode)
Finds the colour that appears most frequently across the entire week.

### 3. Median Colour
Sorts all colour entries alphabetically and returns the middle element.

### 4. Variance of Colour Frequencies
Calculates the statistical variance across the frequency counts of all colours.

### 5. Probability of RED
Computes the probability that a randomly selected colour entry is RED — expressed as a fraction and percentage.

### 6. Save to PostgreSQL
Saves each colour and its frequency to a `colour_frequency` table in a PostgreSQL database. Update the `DB_CONFIG` dictionary with your credentials before running.

```python
DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "dbname":   "bincom_db",
    "user":     "postgres",
    "password": "your_password",
}
```

The table is created automatically if it does not exist. Duplicate entries are handled with an `ON CONFLICT … DO UPDATE` upsert.

### 7. Recursive Binary Search
Implements a recursive binary search algorithm and demonstrates it on a sorted list with three test targets (found, found, and not found).

### 8. Random 4-Digit Binary → Decimal
Generates five random 4-digit binary strings and converts each to its base-10 decimal equivalent.

### 9. Sum of First 50 Fibonacci Numbers
Computes and prints the first 50 Fibonacci numbers along with their total sum.

### Bonus — Triple-One Sequence Rule
Applies a custom rule to a binary string: every third consecutive `1` in a run produces a `1` in the output at that position; all other positions output `0`.

## Output

All results are printed to the terminal in a formatted report:

```
============================================================
       BINCOM ICT — DRESS COLOUR ANALYSIS
============================================================
...
============================================================
                  END OF ANALYSIS
============================================================
```

## Notes

- Colour entries are normalised to uppercase and stripped of whitespace before processing.
- The PostgreSQL section gracefully skips if `psycopg2` is not installed or the database is unreachable, printing a warning instead of raising an error.
