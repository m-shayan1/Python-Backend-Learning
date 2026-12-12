# Find highest, lowest, average and top 3 scores from a list

scores = [72, 95, 64, 88, 91, 57, 80]

print("All scores:", scores)
print("Highest:", max(scores))
print("Lowest:", min(scores))
print("Average:", round(sum(scores) / len(scores), 2))

sorted_scores = sorted(scores, reverse=True)
print("Top 3 scores:", sorted_scores[:3])
