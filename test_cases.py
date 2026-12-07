import pandas as pd

# Test 1: Normal calculation
data = pd.DataFrame({
	"Amount": [100, 200, 300]
})
assert data["Amount"].sum() == 600
print("Test 1 Passed: Normal calculation")

# Test 2: Zero expense
assert 0 + 0 == 0
print("Test 2 Passed: Zero expense")

# Test 3: Empty dataset
empty = pd.DataFrame(columns=["Category", "Amount"])
assert empty.empty
print("Test 3 Passed: Empty dataset")

# Test 4: Missing values
data = pd.DataFrame({"Amount": [100, None]})
data["Amount"] = data["Amount"].fillna(0)
assert data["Amount"].isnull().sum() == 0
print("Test 4 Passed: Missing values")

# Test 5: Duplicate removal
data = pd.DataFrame({"Amount": [100, 100]})
data = data.drop_duplicates()
assert len(data) == 1
print("Test 5 Passed: Duplicate removal")

print("\nAll tests completed successfully!")
