# Returning multiple values from a function

def get_stats(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return min(numbers), max(numbers), average

marks = [67, 82, 91, 74, 58]
lowest, highest, avg = get_stats(marks)

print("Marks:", marks)
print("Lowest:", lowest)
print("Highest:", highest)
print("Average:", round(avg, 2))