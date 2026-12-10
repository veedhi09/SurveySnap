
responses = [
    {"branch": "CSE", "year": 1, "rating": 5, "comment": "Good lab facilities"},
    {"branch": "IT", "year": 1, "rating": 4, "comment": "Helpful teachers"},
    {"branch": "ECE", "year": 2, "rating": 3, "comment": "Need more lab sessions"},
    {"branch": "CSE", "year": 2, "rating": 1, "comment": "Poor lab equipment"},
    {"branch": "MECH", "year": 1, "rating": 4, "comment": "Good experience"},
    {"branch": "IT", "year": 2, "rating": 5, "comment": "Excellent lab work"},
    {"branch": "CIVIL", "year": 1, "rating": 2, "comment": "Needs improvement"},
    {"branch": "CSE", "year": 3, "rating": 4, "comment": "Good teaching"},
    {"branch": "ECE", "year": 1, "rating": 1, "comment": "Bad lab experience"},
    {"branch": "IT", "year": 3, "rating": 3, "comment": "Average facilities"},
    {"branch": "MECH", "year": 2, "rating": 5, "comment": "Useful practical lab"},
    {"branch": "CIVIL", "year": 2, "rating": 4, "comment": "Good campus"},
    {"branch": "CSE", "year": 4, "rating": 2, "comment": "More activities needed"},
    {"branch": "ECE", "year": 3, "rating": 5, "comment": "Excellent teaching"},
    {"branch": "IT", "year": 4, "rating": 1, "comment": "Poor lab facilities"},
    {"branch": "MECH", "year": 3, "rating": 3, "comment": "Average experience"},
    {"branch": "CIVIL", "year": 3, "rating": 5, "comment": "Good lab sessions"},
    {"branch": "CSE", "year": 1, "rating": 3, "comment": "Satisfactory"},
    {"branch": "ECE", "year": 4, "rating": 4, "comment": "Good facilities"},
    {"branch": "MECH", "year": 4, "rating": 2, "comment": "Needs better equipment"}
]

# List comprehension: ratings greater than or equal to 4
high_ratings = [
    (r["branch"], r["rating"])
    for r in responses if r["rating"] >= 4
]

# Set comprehension: branches having at least one rating of 1
low_rating_branches = {
    r["branch"]
    for r in responses if r["rating"] == 1
}

# Dictionary comprehension: average rating of each branch
branches = {r["branch"] for r in responses}

average_ratings = {
    branch: round(
        sum(r["rating"] for r in responses if r["branch"] == branch) /
        sum(1 for r in responses if r["branch"] == branch), 2
    )
    for branch in branches
}

# Nested list comprehension: comments containing "lab"
lab_comments = [
    comment
    for group in [[r["comment"]] for r in responses]
    for comment in group
    if "lab" in comment.lower()
]

# Conditional expression
overall_average = sum(r["rating"] for r in responses) / len(responses)

result = "Good overall satisfaction" if overall_average >= 4 else (
    "Average overall satisfaction" if overall_average >= 3
    else "Poor overall satisfaction"
)

print("SURVEYSNAP - SURVEY ANALYSIS")
print("--------------------------------")

print("\nRatings >= 4:")
print(high_ratings)

print("\nBranches with rating 1:")
print(low_rating_branches)

print("\nAverage rating of each branch:")
print(average_ratings)

print("\nComments containing 'lab':")
print(lab_comments)

print("\nOverall Average:", round(overall_average, 2))
print("Survey Result:", result)
