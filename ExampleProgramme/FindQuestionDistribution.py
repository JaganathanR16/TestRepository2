
'''
python FindQuestionDistribution.py
Total MCQ Question is 197
 Section: "A": 38,
 Section: "B": 30,
 Section: "C": 30,
 Section: "D": 22,
 Section: "E": 31,
 Section: "F": 20,
 Section: "G": 4,
 Section: "H": 22

'''

# Section-wise available questions
sections = {
    "A": 38,
    "B": 30,
    "C": 30,
    "D": 22,
    "E": 31,
    "F": 20,
    "G": 4,
    "H": 22
}

# Total number of questions to pick
total_to_pick = 25

total_available = sum(sections.values())

# ✅ Fix: If total_to_pick matches total_available, return original counts
if total_to_pick == total_available:
    final_allocation = sections.copy()

elif total_to_pick < len(sections):
    # Sort sections by available count descending and pick from top N
    top_sections = sorted(sections.items(), key=lambda x: x[1], reverse=True)[:total_to_pick]
    final_allocation = {k: 1 for k, v in top_sections}

else:
    # Step 1: Assign 1 question to each section initially
    initial_allocation = {section: 1 for section in sections}
    remaining_to_allocate = total_to_pick - len(sections)

    # Step 2: Calculate weights for remaining distribution
    total_weight = sum(sections.values())
    proportional_remaining = {
        section: (available / total_weight) * remaining_to_allocate
        for section, available in sections.items()
    }

    # Step 3: Round down and adjust
    rounded_remaining = {section: int(value) for section, value in proportional_remaining.items()}
    leftover = remaining_to_allocate - sum(rounded_remaining.values())

    fractions = sorted(
        ((section, proportional_remaining[section] - rounded_remaining[section]) for section in sections),
        key=lambda x: x[1],
        reverse=True
    )

    for i in range(leftover):
        rounded_remaining[fractions[i][0]] += 1

    # Step 4: Final allocation = 1 + proportional remainder
    final_allocation = {
        section: initial_allocation[section] + rounded_remaining[section]
        for section in sections
    }

# ✅ Print Output
print(f"\n📊 Section-wise Final Question Distribution (Total: {total_to_pick} Questions):\n")
for section in sorted(final_allocation):
    print(f"Section {section}: {final_allocation[section]} question(s)")

print("\n✅ Total Questions Picked:", sum(final_allocation.values()))
