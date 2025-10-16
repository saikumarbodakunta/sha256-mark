from sha256_impl import sha256

def main():
    # Read the Book of Mark from local file
    with open("book_of_mark.txt", "r", encoding="utf-8") as f:
        mark_text = f.read()

    print("Computing SHA-256 hash for the Book of Mark text...")
    result = sha256(mark_text)
    print("SHA-256 Hash:", result)

    with open("mark_hash.txt", "w", encoding="utf-8") as f:
        f.write(result)

    print("\nHash successfully saved to mark_hash.txt")

if __name__ == "__main__":
    main()

