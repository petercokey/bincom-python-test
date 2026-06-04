# Name: Peter Okezue
# Bincom Python Developer Test

import random
from collections import Counter

# HTML DATA (FROM BINCOM PAGE)

html_data = """
<td>GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN</td>
<td>ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE</td>
<td>GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE</td>
<td>BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN</td>
<td>GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE</td>
"""


# EXTRACT COLORS
def extract_colors(html):
    rows = html.split("<td>")
    colors = []

    for row in rows:
        if "," in row:
            line = row.split("</td>")[0]
            parts = line.split(",")

            for color in parts:
                clean = color.strip().upper()

                # Fix data issues
                if clean == "BLEW":
                    clean = "BLUE"
                if clean == "ARSH":
                    continue

                colors.append(clean)

    return colors


# FREQUENCY
def get_frequency(colors):
    return Counter(colors)


# MOST COMMON (MEAN / MODE)
def most_common_color(freq):
    return freq.most_common(1)[0][0]


# MEDIAN
def median_color(colors):
    sorted_colors = sorted(colors)
    n = len(sorted_colors)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_colors[mid - 1], sorted_colors[mid])
    return sorted_colors[mid]


# VARIANCE (BONUS)
def variance(colors):
    unique = list(set(colors))
    mapping = {color: i for i, color in enumerate(unique)}

    nums = [mapping[c] for c in colors]
    mean = sum(nums) / len(nums)

    return sum((x - mean) ** 2 for x in nums) / len(nums)


# PROBABILITY OF RED
def probability_red(colors):
    return colors.count("RED") / len(colors)


# RECURSIVE SEARCH
def recursive_search(arr, target, index=0):
    if index >= len(arr):
        return False
    if arr[index] == target:
        return True
    return recursive_search(arr, target, index + 1)


# BINARY → DECIMAL
def binary_to_decimal():
    binary = ''.join(str(random.randint(0, 1)) for _ in range(4))
    decimal = int(binary, 2)
    return binary, decimal


# FIBONACCI SUM
def fibonacci_sum(n):
    a, b = 0, 1
    total = 0

    for _ in range(n):
        total += a
        a, b = b, a + b

    return total


# MAIN
def main():
    colors = extract_colors(html_data)
    freq = get_frequency(colors)

    print("Frequencies:", freq)
    print("Mean Color:", most_common_color(freq))
    print("Most Worn Color:", most_common_color(freq))
    print("Median Color:", median_color(colors))
    print("Variance:", variance(colors))
    print("Probability of RED:", probability_red(colors))

    # Recursive test
    nums = [1, 2, 3, 4, 5]
    print("Search 3:", recursive_search(nums, 3))

    # Binary
    b, d = binary_to_decimal()
    print("Binary:", b, "Decimal:", d)

    # Fibonacci
    print("Fibonacci sum (50):", fibonacci_sum(50))


if __name__ == "__main__":
    main()