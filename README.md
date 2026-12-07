# Expense Data Analysis Using Python

## 1. Project Description
This project performs expense data cleaning and analysis using Python, NumPy, Pandas, and Matplotlib.

## 2. Dataset
The fictional dataset contains 16 expense records with four categories:
- Food
- Travel
- Shopping
- Entertainment

It includes missing values and duplicate records.

## 3. Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- VS Code

## 4. Data Cleaning
- Identified missing values.
- Removed duplicate records.
- Filled missing amounts using category-wise median.
- Removed negative expense values.
- Saved the cleaned dataset as clean.csv.

## 5. Data Analysis
- Calculated total expenses.
- Calculated average expenses.
- Identified maximum and minimum expenses.
- Calculated category-wise expense totals.
- Generated a labelled bar chart.

## 6. Observations
- Total Expense: 5480
- Average Expense: 365.33
- Maximum Expense: 1200
- Minimum Expense: 50
- Shopping has the highest total expense.
- Travel has the lowest total expense.

## 7. Execution Instructions

Install the required libraries:

`pip install numpy pandas matplotlib`

Run the main program:

`python main.py`

Run the testing program:

`python test_cases.py`

## 8. Limitations
- The dataset is fictional.
- The dataset contains only 16 records.
- Missing values are estimated using category-wise median.
- The project does not predict future expenses.

## 9. Testing
The project includes normal and boundary tests:
- Normal expense calculation.
- Zero expense.
- Empty dataset.
- Missing values.
- Duplicate removal.

## 10. Conclusion
This project demonstrates data cleaning, data analysis, statistical calculations, and visualization using Python libraries.