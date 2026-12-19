import random

LINES = [
    "// TODO: fix this before anyone reads this",
    "if (true) { /* this never happens */ }",
    "// copied from stackoverflow, no questions",
    "while (1) { // wait for miracle }",
    "// i am definitely not responsible for this",
    "try { everything(); } catch { /* ignore */ }",
    "// magical number, don't ask",
    "if (user.isStupid) showAds();",
    "// this line is cursed, leave it alone",
    "// past me owed me money",
]

if __name__ == "__main__":
    print(random.choice(LINES))
