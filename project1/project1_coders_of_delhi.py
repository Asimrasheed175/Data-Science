# ============================================================
# PROJECT 1: Coders of Delhi – Social Network Simulation
# Author  : Asim Rasheed
# Email   : asimrasheed8782@gmail.com
# Description: Pure Python social network with "People You
#              May Know" and "Pages You Might Like" features.
# ============================================================

# ── Raw Data ─────────────────────────────────────────────────
users = {
    1: {"name": "Asim",    "age": 21, "city": "Lahore"},
    2: {"name": "Ali",     "age": 22, "city": "Karachi"},
    3: {"name": "Sara",    "age": 20, "city": "Islamabad"},
    4: {"name": "Hamza",   "age": 23, "city": "Lahore"},
    5: {"name": "Zara",    "age": 21, "city": "Karachi"},
    6: {"name": "Bilal",   "age": 24, "city": "Islamabad"},
    7: {"name": "Fatima",  "age": 22, "city": "Lahore"},
}

# Friendships (bidirectional)
friendships = [
    (1, 2), (1, 3), (1, 4),
    (2, 5), (2, 6),
    (3, 4), (3, 7),
    (4, 5),
    (5, 6),
    (6, 7),
]

# Pages and their followers (user_ids)
pages = {
    "Python Pakistan":    [1, 2, 4, 5],
    "Data Science Hub":  [1, 3, 5, 6],
    "AI & ML Community": [2, 3, 6, 7],
    "Web Dev PK":        [1, 4, 7],
    "Open Source PK":    [2, 5, 6],
}

# ── Step 1: Data Cleaning ─────────────────────────────────────
def clean_users(users):
    """Remove users with missing name or age."""
    cleaned = {}
    for uid, info in users.items():
        if info.get("name") and info.get("age") and info.get("city"):
            info["name"] = info["name"].strip().title()
            info["city"] = info["city"].strip().title()
            cleaned[uid] = info
    return cleaned

def build_friend_map(friendships):
    """Build adjacency list from edge list."""
    friend_map = {uid: set() for uid in users}
    for a, b in friendships:
        friend_map[a].add(b)
        friend_map[b].add(a)
    return friend_map

# ── Step 2: People You May Know ───────────────────────────────
def people_you_may_know(user_id, friend_map, top_n=3):
    """
    Suggest users who share mutual friends but are not
    already connected to user_id.
    """
    my_friends = friend_map[user_id]
    scores = {}

    for friend in my_friends:
        for mutual in friend_map[friend]:
            if mutual != user_id and mutual not in my_friends:
                scores[mutual] = scores.get(mutual, 0) + 1

    # Sort by mutual friend count (descending)
    suggestions = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return suggestions[:top_n]

# ── Step 3: Pages You Might Like ─────────────────────────────
def pages_you_might_like(user_id, pages, friend_map, top_n=3):
    """
    Recommend pages that friends follow but the user does not.
    Uses collaborative filtering logic.
    """
    # Pages the user already follows
    my_pages = set(p for p, followers in pages.items() if user_id in followers)
    my_friends = friend_map[user_id]

    page_scores = {}
    for page, followers in pages.items():
        if page in my_pages:
            continue  # skip pages already followed
        # Count how many friends follow this page
        shared = len(set(followers) & my_friends)
        if shared > 0:
            page_scores[page] = shared

    suggestions = sorted(page_scores.items(), key=lambda x: x[1], reverse=True)
    return suggestions[:top_n]

# ── Step 4: Display Helpers ───────────────────────────────────
def show_profile(user_id, users):
    u = users[user_id]
    print(f"  [{user_id}] {u['name']} | Age: {u['age']} | City: {u['city']}")

def display_suggestions(label, suggestions, lookup):
    print(f"\n  {label}:")
    if not suggestions:
        print("    No suggestions found.")
    for item, score in suggestions:
        name = lookup.get(item, item)
        print(f"    → {name}  (score: {score})")

# ── Main ──────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("   CODERS OF DELHI – SOCIAL NETWORK SIMULATION")
    print("=" * 55)

    # Clean data
    users = clean_users(users)
    friend_map = build_friend_map(friendships)

    # Build lookup maps
    user_names = {uid: info["name"] for uid, info in users.items()}

    # Run for each user
    for uid in users:
        print(f"\n{'─'*55}")
        print(f" User Profile:")
        show_profile(uid, users)

        pymk = people_you_may_know(uid, friend_map)
        display_suggestions(
            "People You May Know",
            [(uid2, score) for uid2, score in pymk],
            user_names
        )

        pylk = pages_you_might_like(uid, pages, friend_map)
        display_suggestions("Pages You Might Like", pylk, {p: p for p in pages})

    print(f"\n{'='*55}")
    print("  Simulation Complete.")
    print("=" * 55)
