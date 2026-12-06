student_scores = [85, 92, 78, 96, 88]

# Calculate the total exam score
total_exam_score = sum(student_scores)

# Calculate the highest exam score
highest_exam_score = max(student_scores)

print("Total exam score:", total_exam_score)
print("Highest exam score:", highest_exam_score)

# Calculate the total exam score using a for loop
total_exam_score_loop = 0
for score in student_scores:
    total_exam_score_loop += score
print("Total exam score (using for loop):", total_exam_score_loop)

# Calculate the highest exam score using a for loop
max_score = 0
for score in student_scores:
    if score > max_score:
        max_score = score
print("Highest exam score (using for loop):", max_score)

