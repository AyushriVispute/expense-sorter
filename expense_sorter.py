expenses = [
    ("Market", 850),
    ("Metro card", 200),
    ("Movie ticket", 400),
]

keywords = {
    "Groceries": ["market", "grocery", "supermarket"],
    "Transport": ["metro", "bus", "taxi", "fuel"],
    "Entertainment": ["movie", "cinema", "concert"],
}

totals = {}
for description, amount in expenses:
    text = description.lower()
    category = next(
        (name for name, words in keywords.items()
         if any(word in text for word in words)),
        "Other",
    )
    totals[category] = totals.get(category, 0) + amount
    print(f"{description}: ₹{amount} → {category}")

print("\nTotals:")
for category, total in totals.items():
    print(f"{category}: ₹{total}")