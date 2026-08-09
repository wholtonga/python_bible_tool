import sys
args = sys.argv

OLD_TESTAMENT_BOOKS = [
    "Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges",
    "Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles",
    "2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs",
    "Ecclesiastes","Song of Solomon","Isaiah","Jeremiah","Lamentations",
    "Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah",
    "Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi"
]

NEW_TESTAMENT_BOOKS = [
    "Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians",
    "2 Corinthians","Galatians","Ephesians","Philippians","Colossians",
    "1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus",
    "Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John",
    "3 John","Jude","Revelation"
]

VERSION = "0.1"
TIMESTAMP = "08 August 2026"

def print_version_info():
    print(f"\nPython Bible Tool v.{VERSION} - last update: {TIMESTAMP}")

def get_num_of_ot_books():
    return len(OLD_TESTAMENT_BOOKS)

def get_num_of_nt_books():
    return len(NEW_TESTAMENT_BOOKS)

def get_num_of_books_in_bible():
    return get_num_of_ot_books() + get_num_of_nt_books()

def print_greeting():
    num_ot_books = get_num_of_ot_books()
    num_nt_books = get_num_of_nt_books()
    num_all_books = get_num_of_books_in_bible()

    print("\nWelcome to Python Bible Tool")
    print("============================\n")

    print(f" * Did you know there were {num_ot_books} books in the Old Testament?")
    print(f" * And did you know that there were {num_nt_books} books in the New Testament?")
    print(f" * Together that is {num_all_books} books in the whole Bible!!\n")

    print("Have a great day!\n")

def print_menu():
    print("Select from the following options: \n")
    print(" * Q) Quit Python Bible Tool")

def main():
    if len(args) > 1:
        if args[1] == "--version":
            print_version_info()
            return
    print_greeting()
    print_menu()


main()

