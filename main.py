OLD_TESTAMENT_BOOKS = [
    "Genesis",
    "Exodus",
    "Leviticus",
    "Numbers",
    "Deuteronomy",
    "Joshua",
    "Judges",
    "Ruth",
    "1 Samuel",
    "2 Samuel",
    "1 Kings",
    "2 Kings",
    "1 Chronicles",
    "2 Chronicles",
    "Ezra",
    "Nehemiah",
    "Esther",
    "Job",
    "Psalms",
    "Proverbs",
    "Ecclesiastes",
    "Song of Solomon",
    "Isaiah",
    "Jeremiah",
    "Lamentations",
    "Ezekiel",
    "Daniel",
    "Hosea",
    "Joel",
    "Amos",
    "Obadiah",
    "Jonah",
    "Micah",
    "Nahum",
    "Habakkuk",
    "Zephaniah",
    "Haggai",
    "Zechariah",
    "Malachi"
]

NEW_TESTAMENT_BOOKS = [
    "Matthew",
    "Mark",
    "Luke",
    "John",
    "Acts",
    "Romans",
    "1 Corinthians",
    "2 Corinthians",
    "Galatians",
    "Ephesians",
    "Philippians",
    "Colossians",
    "1 Thessalonians",
    "2 Thessalonians",
    "1 Timothy",
    "2 Timothy",
    "Titus",
    "Philemon",
    "Hebrews",
    "James",
    "1 Peter",
    "2 Peter",
    "1 John",
    "2 John",
    "3 John",
    "Jude",
    "Revelation"
]

def get_num_of_ot_books():
    return len(OLD_TESTAMENT_BOOKS)

def get_num_of_nt_books():
    return len(NEW_TESTAMENT_BOOKS)

def get_num_of_books_in_bible():
    return get_num_of_ot_books() + get_num_of_nt_books()

def main():
    print("\nWelcome to Python Bible Tool")
    print("============================\n")

    print(f" * Did you know there were {get_num_of_ot_books()} books in the Old Testament?")
    print(f" * And did you know that there were {get_num_of_nt_books()} books in the New Testament?")
    print(f" * Together that is {get_num_of_books_in_bible()} books in the whole Bible!!\n")
    print("Have a great day!\n")

main()

