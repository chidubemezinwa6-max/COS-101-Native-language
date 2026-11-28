words = {
    "water": "mmiri",
    "food": "nri",
    "school": "ụlọ akwụkwọ",
    "woman": "nwaanyị",
    "drink": "ṅụọ",
    "life": "ndụ",
    "world": "ụwa",
    "hunger": "agụụ",
    "small": "obere",
    "walk": "je ije",
    "end": "njedebe",
    "learn": "mụta",
    "today": "taa",
    "book": "akwụkwọ",
    "house": "ụlọ",
    "rice": "osikapa",
    "fish": "azụ",
    "road": "ụzọ",
    "dog": "nkịta",
    "eat": "rie",
}

print("Choose an English word:")
for number, word in enumerate(words, start=1):
    print(f"{number}. {word}")

while True:
    choice = input("\nType a number (or q to quit): ")

    if choice.lower() == "q":
        print("Goodbye!")
        break
    elif choice.isdigit() and 1 <= int(choice) <= len(words):
        english = list(words)[int(choice) - 1]
        print(f"English: {english}")
        print(f"Igbo: {words[english]}")
    else:
        print("Please choose a number from 1 to 20.")
