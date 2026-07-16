# ==========================================
# AI Recommendation System
# DecodeLabs Internship - Project 3
# ==========================================

recommendations = {
    "movies": {
        "action": ["John Wick", "Avengers", "Mission Impossible"],
        "comedy": ["The Mask", "Mr. Bean", "Free Guy"],
        "romance": ["Titanic", "The Notebook", "La La Land"],
        "horror": ["The Conjuring", "Insidious", "Annabelle"],
        "science fiction": ["Interstellar", "The Martian", "Gravity"]
    },

    "books": {
        "technology": ["Python Crash Course", "Clean Code", "Automate the Boring Stuff"],
        "fiction": ["Harry Potter", "The Hobbit", "The Alchemist"],
        "business": ["Rich Dad Poor Dad", "Atomic Habits", "Think and Grow Rich"]
    },

    "music": {
        "pop": ["Shape of You", "Levitating", "Blinding Lights"],
        "rock": ["Numb", "Believer", "Bohemian Rhapsody"],
        "classical": ["Canon in D", "Moonlight Sonata", "The Four Seasons"]
    }
}

print("=" * 50)
print("      AI RECOMMENDATION SYSTEM")
print("=" * 50)

print("\nAvailable Categories:")
print("1. Movies")
print("2. Books")
print("3. Music")

category = input("\nEnter a category: ").lower()

if category in recommendations:

    print("\nAvailable Interests:")

    for item in recommendations[category]:
        print("-", item.title())

    interest = input("\nEnter your interest: ").lower()

    if interest in recommendations[category]:

        print("\nRecommended For You:\n")

        for recommendation in recommendations[category][interest]:
            print("•", recommendation)

    else:
        print("\nSorry! No recommendations found.")

else:
    print("\nInvalid category.")