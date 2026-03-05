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

Total colour entries : 95
Unique colours found : ['ARSH', 'BLACK', 'BLEW', 'BLUE', 'BROWN', 'CREAM', 'GREEN', 'ORANGE', 'PINK', 'RED', 'WHITE', 'YELLOW']

Frequency table:
  BLUE         30
  WHITE        16
  GREEN        10
  ORANGE       9
  RED          9
  BROWN        6
  YELLOW       5
  PINK         5
  CREAM        2
  ARSH         1
  BLEW         1
  BLACK        1

────────────────────────────────────────────────────────────
1. MEAN COLOUR
   Mean frequency : 7.92
   Colour closest to mean frequency : ORANGE  (freq=9)

─
───────────────────────────────────────────────────────────
2. MOST WORN COLOUR (MODE)
   BLUE  —  worn 30 times

─
───────────────────────────────────────────────────────────
3. MEDIAN COLOUR
   Sorted list length : 95
   Median index       : 47
   Median colour      : GREEN

─
───────────────────────────────────────────────────────────
4. BONUS — VARIANCE OF COLOUR FREQUENCIES
   Variance : 68.9924

─
───────────────────────────────────────────────────────────
5. BONUS — PROBABILITY OF PICKING RED AT RANDOM
   RED appears 9 times out of 95
   P(RED) = 9/95 = 0.0947  (9.47%)

─
───────────────────────────────────────────────────────────
6. SAVE COLOURS & FREQUENCIES TO POSTGRESQL
   ⚠️  PostgreSQL connection skipped: connection to server at "localhost" (::1), port 5432 failed: Connection refused
	Is the server running on that host and accepting TCP/IP connections?
connection to server at "localhost" (127.0.0.1), port 5432 failed: Connection refused
	Is the server running on that host and accepting TCP/IP connections?

       Update DB_CONFIG credentials to enable this feature.

─
───────────────────────────────────────────────────────────
7. BONUS — RECURSIVE BINARY SEARCH
   Sorted list : [4, 7, 13, 19, 25, 31, 38, 45, 56, 72, 89]
   Search  25 → found at index 4
   Search   7 → found at index 1
   Search 100 → not found in list

─
───────────────────────────────────────────────────────────
8. RANDOM 4-DIGIT BINARY → BASE 10  (5 samples)
   Binary: 1110  →  Decimal: 14
   Binary: 1010  →  Decimal: 10
   Binary: 0011  →  Decimal: 3
   Binary: 1110  →  Decimal: 14
   Binary: 1010  →  Decimal: 10

─
───────────────────────────────────────────────────────────
9. SUM OF FIRST 50 FIBONACCI NUMBERS
   First 10 : [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
   Last  10 : [102334155, 165580141, 267914296, 433494437, 701408733, 1134903170, 1836311903, 2971215073, 4807526976, 7778742049]
   SUM of first 50 Fibonacci numbers = 20365011073

─
───────────────────────────────────────────────────────────
BONUS — TRIPLE-ONE SEQUENCE RULE
   Input    : 0101101011101011011101101000111
   Output   : 0000000000100000000100000000001
   Expected : 0000000000100000000100000000001
   Match    : ✅ YES

============================================================
                  END OF ANALYSIS
============================================================


```

## Notes

- Colour entries are normalised to uppercase and stripped of whitespace before processing.
- The PostgreSQL section gracefully skips if `psycopg2` is not installed or the database is unreachable, printing a warning instead of raising an error.
