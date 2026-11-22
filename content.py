"""Content for each topic, written in all 8 UI formats.

To add a topic later: add one entry to TOPICS with the same 8 format keys.
Every format carries the same information so only the layout differs.
"""

import pandas as pd

EMOTIONS = ["happy", "sad", "angry"]

FORMATS = [
    "paragraph",
    "bullets",
    "table",
    "cards",
    "steps",
    "chart",
    "qa",
    "summary",
]

FORMAT_LABELS = {
    "paragraph": "Paragraph",
    "bullets": "Bullet points",
    "table": "Table",
    "cards": "Cards",
    "steps": "Step by step",
    "chart": "Chart / diagram",
    "qa": "Q&A",
    "summary": "Summary + details",
}

TOPICS = {
    "phones": {
        "query": "Find me a good latest phone",
        "paragraph": (
            "For a good recent phone, think in three tiers. Phone A is a flagship, around $900 to "
            "$1,200, with the best camera, the fastest chip and all-day battery, but it costs the "
            "most. Phone B is an upper mid-range model, around $500 to $700, with a very good "
            "camera, smooth performance and all-day battery, and it is the best balance of price "
            "and quality for most people. Phone C is a budget model, around $200 to $300, with a "
            "decent camera and the longest battery life, and it suits basic daily use. If you "
            "are unsure, Phone B is the safest pick."
        ),
        "bullets": [
            "Phone A (flagship): about $900-1,200, best camera, fastest chip, all-day battery",
            "Phone B (upper mid-range): about $500-700, very good camera, smooth, all-day battery",
            "Phone C (budget): about $200-300, decent camera, longest battery life",
            "Best overall balance: Phone B",
            "Best for photography: Phone A",
            "Best for low price: Phone C",
        ],
        "table": {
            "columns": ["Phone", "Type", "Price (USD)", "Camera", "Battery", "Best for"],
            "rows": [
                ["Phone A", "Flagship", "900-1,200", "Excellent", "All day", "Photos and power users"],
                ["Phone B", "Upper mid-range", "500-700", "Very good", "All day", "Best overall balance"],
                ["Phone C", "Budget", "200-300", "Decent", "1.5 days", "Basic daily use"],
            ],
        },
        "cards": [
            ("Phone A: flagship", "About $900-1,200. Best camera and fastest chip. Best for photos and power users."),
            ("Phone B: upper mid-range", "About $500-700. Very good camera, smooth and all-day battery. Best balance."),
            ("Phone C: budget", "About $200-300. Decent camera and the longest battery. Best for basic use."),
            ("Our pick", "Phone B is the safest choice for most people."),
        ],
        "steps": [
            "Set your budget: under $300, $500-700, or $900 and above.",
            "Decide what matters most: camera, battery, speed or price.",
            "Budget under $300 and battery matters: shortlist Phone C.",
            "Want a good balance of everything: shortlist Phone B.",
            "Want the best camera and speed and can pay more: shortlist Phone A.",
            "Compare your shortlist in a store or in reviews, then buy.",
        ],
        "chart": {
            "kind": "bar",
            "caption": "Typical price of each option (USD, midpoint of the range).",
            "data": pd.DataFrame(
                {"Price (USD)": [1050, 600, 250]},
                index=["Phone A (flagship)", "Phone B (upper mid)", "Phone C (budget)"],
            ),
        },
        "qa": [
            ("Which phone is best overall?", "Phone B, the upper mid-range model, gives the best balance of price and quality."),
            ("Which has the best camera?", "Phone A, the flagship, at about $900-1,200."),
            ("Which is cheapest?", "Phone C, the budget model, at about $200-300, with the longest battery."),
            ("I am not sure what I need. What should I pick?", "Phone B is the safest choice for most people."),
        ],
        "summary": {
            "summary": "Phone B (about $500-700) is the best all-round pick; Phone A is best for cameras, Phone C is best for price.",
            "details": [
                ("Phone A: flagship", "About $900-1,200. Best camera, fastest chip, all-day battery."),
                ("Phone B: upper mid-range", "About $500-700. Very good camera, smooth, all-day battery."),
                ("Phone C: budget", "About $200-300. Decent camera, longest battery life."),
            ],
        },
    },
    "schools": {
        "query": "Find me good schools in my area",
        "paragraph": (
            "To find a good school nearby, compare a few options on fees, distance and strengths. "
            "School A is a large private school with the strongest facilities and activities, but "
            "it has the highest fees. School B is a mid-fee school with the strongest academic "
            "results, about 25 minutes away. School C is a small, low-fee school close to home, "
            "good for younger children but with fewer facilities. Visit your top two or three "
            "choices, talk to current parents and check recent results before deciding."
        ),
        "bullets": [
            "School A: large private school, highest fees, best facilities and activities",
            "School B: mid fees, strongest academic results, about 25 minutes away",
            "School C: small, low fees, close to home, fewer facilities",
            "Compare fees, distance, results and facilities",
            "Visit your top 2-3 choices",
            "Talk to current parents and check recent results",
        ],
        "table": {
            "columns": ["School", "Fees", "Distance", "Main strength", "Watch out for"],
            "rows": [
                ["School A", "High", "10 min", "Facilities and activities", "Cost"],
                ["School B", "Medium", "25 min", "Academic results", "Longer commute"],
                ["School C", "Low", "5 min", "Close and affordable", "Fewer facilities"],
            ],
        },
        "cards": [
            ("School A", "High fees, 10 min away. Best facilities and activities."),
            ("School B", "Medium fees, 25 min away. Strongest academic results."),
            ("School C", "Low fees, 5 min away. Small, close and affordable."),
            ("Before you decide", "Visit 2-3 schools, talk to parents and check recent results."),
        ],
        "steps": [
            "Decide your priorities: academics, fees, distance or facilities.",
            "List schools within a distance you can manage daily.",
            "Shortlist 2-3 that fit your fee range.",
            "Compare their recent results and facilities.",
            "Visit each shortlisted school and talk to current parents.",
            "Choose, then apply before the deadline.",
        ],
        "chart": {
            "kind": "graphviz",
            "caption": "A simple path from priorities to choosing a school.",
            "dot": (
                "digraph G { rankdir=LR; node [shape=box, style=rounded]; "
                "a [label=\"Set priorities\"]; b [label=\"List nearby schools\"]; "
                "c [label=\"Shortlist 2-3\"]; d [label=\"Compare results\\nand fees\"]; "
                "e [label=\"Visit and ask parents\"]; f [label=\"Choose and apply\"]; "
                "a -> b -> c -> d -> e -> f; }"
            ),
        },
        "qa": [
            ("Which school has the best academics?", "School B, with the strongest results, about 25 minutes away."),
            ("Which is cheapest?", "School C, a small low-fee school close to home."),
            ("Which has the best facilities?", "School A, but it has the highest fees."),
            ("How do I decide?", "Visit your top 2-3 choices, talk to current parents and check recent results."),
        ],
        "summary": {
            "summary": "School B is best for academics, School A for facilities, School C for low fees and distance.",
            "details": [
                ("School A", "High fees, 10 min away. Best facilities and activities."),
                ("School B", "Medium fees, 25 min away. Strongest academic results."),
                ("School C", "Low fees, 5 min away. Small and affordable, fewer facilities."),
            ],
        },
    },
}