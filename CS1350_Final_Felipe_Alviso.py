# Problem 1: Dictionary: Spending by Category
def total_by_category(purchases):
    totals = {}
    for category, amount in purchases:
        totals[category] = totals.get(category, 0) + amount
    return totals

if __name__ == "__main__":
    purchases = [
        ("food", 12.5), ("books", 30.0), ("food", 7.5),
        ("games", 20.0), ("books", 15.0),
    ]
    print(total_by_category(purchases))
    # {'food': 20.0, 'books': 45.0, 'games': 20.0}

# Problem 2: Sets: Class Roster Comparison
def compare_rosters(cs, math):
    cs_set = set(cs)
    math_set = set(math)

    return {
        "both": sorted(cs_set & math_set),
        "either": sorted(cs_set | math_set),
        "exactly_one": sorted(cs_set ^ math_set)
    }


cs = ["alice", "bob", "carol", "dave"]
math = ["carol", "eve", "alice", "frank"]

print(compare_rosters(cs, math))

# Problem 5: Recursion: Palindrome Check
def is_palindrome(s):
    # Base case: an empty or one-character string is a palindrome
    if len(s) <= 1:
        return True
    # First and last characters must match, and the middle must also be a palindrome
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])