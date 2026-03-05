"""
BINCOM PYTHON DEVELOPER TEST
Complete solution covering all requirements.
NOTE: PostgreSQL section uses psycopg2 - install with: pip install psycopg2-binary
"""

import random
import statistics
from collections import Counter
import re

# ─────────────────────────────────────────────
# RAW DATA
# ─────────────────────────────────────────────

raw_data = {
    "MONDAY":    "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "TUESDAY":   "ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE",
    "WEDNESDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE",
    "THURSDAY":  "BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "FRIDAY":    "GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE",
}

# Flatten all colours into one list (strip & uppercase for consistency)
all_colours = []
for day, colours in raw_data.items():
    for c in colours.split(","):
        all_colours.append(c.strip().upper())

colour_freq = Counter(all_colours)

print("=" * 60)
print("       BINCOM ICT — DRESS COLOUR ANALYSIS")
print("=" * 60)
print(f"\nTotal colour entries : {len(all_colours)}")
print(f"Unique colours found : {sorted(colour_freq.keys())}\n")
print("Frequency table:")
for colour, count in sorted(colour_freq.items(), key=lambda x: -x[1]):
    print(f"  {colour:<12} {count}")
print()

# ─────────────────────────────────────────────
# 1. MEAN COLOUR
#    Numerical mean of frequencies → closest colour
# ─────────────────────────────────────────────

freq_values   = list(colour_freq.values())
mean_freq     = statistics.mean(freq_values)
# Pick the colour whose frequency is closest to the mean
mean_colour   = min(colour_freq, key=lambda c: abs(colour_freq[c] - mean_freq))

print("─" * 60)
print(f"1. MEAN COLOUR")
print(f"   Mean frequency : {mean_freq:.2f}")
print(f"   Colour closest to mean frequency : {mean_colour}  (freq={colour_freq[mean_colour]})")

# ─────────────────────────────────────────────
# 2. MOST WORN COLOUR (MODE)
# ─────────────────────────────────────────────

most_worn_colour = colour_freq.most_common(1)[0]

print("\n─" * 2 + "─" * 58)
print(f"2. MOST WORN COLOUR (MODE)")
print(f"   {most_worn_colour[0]}  —  worn {most_worn_colour[1]} times")

# ─────────────────────────────────────────────
# 3. MEDIAN COLOUR
#    Sort colour list alphabetically, pick middle item
# ─────────────────────────────────────────────

sorted_colours  = sorted(all_colours)
median_index    = len(sorted_colours) // 2
median_colour   = sorted_colours[median_index]

print("\n─" * 2 + "─" * 58)
print(f"3. MEDIAN COLOUR")
print(f"   Sorted list length : {len(sorted_colours)}")
print(f"   Median index       : {median_index}")
print(f"   Median colour      : {median_colour}")

# ─────────────────────────────────────────────
# 4. BONUS — VARIANCE OF COLOUR FREQUENCIES
# ─────────────────────────────────────────────

variance = statistics.variance(freq_values)

print("\n─" * 2 + "─" * 58)
print(f"4. BONUS — VARIANCE OF COLOUR FREQUENCIES")
print(f"   Variance : {variance:.4f}")

# ─────────────────────────────────────────────
# 5. BONUS — PROBABILITY THAT A RANDOM COLOUR IS RED
# ─────────────────────────────────────────────

red_count   = colour_freq.get("RED", 0)
probability = red_count / len(all_colours)

print("\n─" * 2 + "─" * 58)
print(f"5. BONUS — PROBABILITY OF PICKING RED AT RANDOM")
print(f"   RED appears {red_count} times out of {len(all_colours)}")
print(f"   P(RED) = {red_count}/{len(all_colours)} = {probability:.4f}  ({probability*100:.2f}%)")

# ─────────────────────────────────────────────
# 6. SAVE TO POSTGRESQL
#    Requires: pip install psycopg2-binary
#    Update DB_CONFIG with your credentials before running.
# ─────────────────────────────────────────────

print("\n─" * 2 + "─" * 58)
print("6. SAVE COLOURS & FREQUENCIES TO POSTGRESQL")

DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "dbname":   "bincom_db",
    "user":     "postgres",
    "password": "your_password",
}

def save_to_postgresql(freq: dict, config: dict):
    try:
        import psycopg2

        conn   = psycopg2.connect(**config)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS colour_frequency (
                id        SERIAL PRIMARY KEY,
                colour    VARCHAR(50) UNIQUE NOT NULL,
                frequency INTEGER NOT NULL
            );
        """)

        for colour, count in freq.items():
            cursor.execute("""
                INSERT INTO colour_frequency (colour, frequency)
                VALUES (%s, %s)
                ON CONFLICT (colour) DO UPDATE SET frequency = EXCLUDED.frequency;
            """, (colour, count))

        conn.commit()
        cursor.close()
        conn.close()
        print("   ✅  Data saved to PostgreSQL successfully.")

    except ImportError:
        print("   ⚠️  psycopg2 not installed. Run: pip install psycopg2-binary")
    except Exception as e:
        print(f"   ⚠️  PostgreSQL connection skipped: {e}")
        print("       Update DB_CONFIG credentials to enable this feature.")

save_to_postgresql(colour_freq, DB_CONFIG)

# ─────────────────────────────────────────────
# 7. BONUS — RECURSIVE BINARY SEARCH
# ─────────────────────────────────────────────

def recursive_search(arr: list, target: int, low: int = 0, high: int = None) -> int:
    """Returns the index of target in sorted arr, or -1 if not found."""
    if high is None:
        high = len(arr) - 1

    if low > high:          # Base case: not found
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return recursive_search(arr, target, mid + 1, high)
    else:
        return recursive_search(arr, target, low, mid - 1)

print("\n─" * 2 + "─" * 58)
print("7. BONUS — RECURSIVE BINARY SEARCH")
sample_list = sorted([4, 7, 13, 19, 25, 31, 38, 45, 56, 72, 89])
print(f"   Sorted list : {sample_list}")

for target in [25, 7, 100]:
    idx = recursive_search(sample_list, target)
    if idx != -1:
        print(f"   Search {target:>3} → found at index {idx}")
    else:
        print(f"   Search {target:>3} → not found in list")

# ─────────────────────────────────────────────
# 8. RANDOM 4-DIGIT BINARY NUMBER → BASE 10
# ─────────────────────────────────────────────

def random_binary_to_decimal() -> tuple[str, int]:
    """Generate a random 4-digit binary string and convert to base-10."""
    binary_str = "".join(random.choice("01") for _ in range(4))
    decimal    = int(binary_str, 2)
    return binary_str, decimal

print("\n─" * 2 + "─" * 58)
print("8. RANDOM 4-DIGIT BINARY → BASE 10  (5 samples)")
for _ in range(5):
    b, d = random_binary_to_decimal()
    print(f"   Binary: {b}  →  Decimal: {d}")

# ─────────────────────────────────────────────
# 9. SUM OF FIRST 50 FIBONACCI NUMBERS
# ─────────────────────────────────────────────

def fibonacci_sum(n: int) -> tuple[int, list]:
    """Return sum and list of first n Fibonacci numbers."""
    fibs = []
    a, b = 0, 1
    for _ in range(n):
        fibs.append(a)
        a, b = b, a + b
    return sum(fibs), fibs

fib_total, fib_sequence = fibonacci_sum(50)

print("\n─" * 2 + "─" * 58)
print("9. SUM OF FIRST 50 FIBONACCI NUMBERS")
print(f"   First 10 : {fib_sequence[:10]}")
print(f"   Last  10 : {fib_sequence[-10:]}")
print(f"   SUM of first 50 Fibonacci numbers = {fib_total}")

# ─────────────────────────────────────────────
# BONUS — SEQUENCE PATTERN (1s appearing 3 times → output 1)
# ─────────────────────────────────────────────

def apply_triple_one_rule(input_seq: str) -> str:
    """
    For every group of 3 consecutive '1's in the input,
    output a '1' at the position of the 3rd '1'; otherwise '0'.
    """
    output = list("0" * len(input_seq))
    count  = 0
    for i, bit in enumerate(input_seq):
        if bit == "1":
            count += 1
            if count == 3:
                output[i] = "1"
                count = 0
        else:
            count = 0
    return "".join(output)

print("\n─" * 2 + "─" * 58)
print("BONUS — TRIPLE-ONE SEQUENCE RULE")
inp = "0101101011101011011101101000111"
out = apply_triple_one_rule(inp)
expected = "0000000000100000000100000000001"
print(f"   Input    : {inp}")
print(f"   Output   : {out}")
print(f"   Expected : {expected}")
print(f"   Match    : {'✅ YES' if out == expected else '❌ NO'}")

print("\n" + "=" * 60)
print("                  END OF ANALYSIS")
print("=" * 60)
