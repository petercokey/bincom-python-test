# Bincom Python Developer Test

## Candidate
**Peter Okezue**

## Overview

This project contains my solution to the Bincom Python Developer Technical Assessment.

The program analyzes a dataset of colors extracted from HTML table data and performs several statistical and algorithmic operations as required by the assessment.

---

## Features Implemented

### 1. Color Extraction
Extracts color values from the provided HTML data.

Additional data cleaning was performed to handle invalid entries:

- `BLEW` → corrected to `BLUE`
- `ARSH` → ignored as invalid data

---

### 2. Color Frequency Distribution

Calculates the frequency of each color using Python's `collections.Counter`.

Example Output:

```python
Counter({
    'BLUE': 30,
    'WHITE': 16,
    'GREEN': 10,
    ...
})
```

---

### 3. Mean / Most Common Color

Determines the most frequently occurring color in the dataset.

```python
most_common_color(freq)
```

---

### 4. Median Color

Calculates the median color after sorting all color entries alphabetically.

```python
median_color(colors)
```

---

### 5. Variance Calculation

Computes the variance of the color dataset.

Since colors are categorical values, each unique color is mapped to a numerical index before variance calculation.

```python
variance(colors)
```

---

### 6. Probability of Selecting RED

Calculates:

\[
P(RED) = \frac{\text{Number of RED occurrences}}{\text{Total colors}}
\]

```python
probability_red(colors)
```

---

### 7. Recursive Search

Implements a recursive algorithm to determine whether a target value exists within a list.

```python
recursive_search(arr, target)
```

Example:

```python
recursive_search([1,2,3,4,5], 3)
```

Returns:

```python
True
```

---

### 8. Binary to Decimal Conversion

Generates a random 4-bit binary number and converts it to decimal.

Example:

```python
Binary: 1010
Decimal: 10
```

---

### 9. Fibonacci Sequence Sum

Calculates the sum of the first 50 Fibonacci numbers.

```python
fibonacci_sum(50)
```

---

## Technologies Used

- Python 3
- collections.Counter
- random module

---

## Project Structure

```text
bincom_python_test.py
README.md
```

---

## Running the Project

Clone the repository:

```bash
git clone https://github.com/petercokey/bincom-python-test.git
```

Navigate into the project directory:

```bash
cd bincom-python-test
```

Run:

```bash
python bincom_python_test.py
```

---

## Sample Output

```text
Frequencies: Counter(...)
Mean Color: BLUE
Most Worn Color: BLUE
Median Color: GREEN
Variance: 6.42
Probability of RED: 0.10
Search 3: True
Binary: 1010 Decimal: 10
Fibonacci sum (50): 20365011073
```

---

## Notes

- The dataset contained a few invalid values (`ARSH`, `BLEW`) which were handled during preprocessing.
- The implementation focuses on readability, correctness, and simplicity.
- All requirements specified in the assessment were completed in a single Python file.

---

## Author

**Peter Okezue**

Python Developer Candidate  
Bincom ICT Solutions Technical Assessment
