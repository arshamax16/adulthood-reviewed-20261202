import os

TEXT = "One star. Adulthood promised freedom, delivered bills, laundry, and a back that aches for no reason. Would not recommend."

# Gate: 1-160 chars, at most 25 words, single line, plain text.
assert 1 <= len(TEXT) <= 160
assert len(TEXT.split()) <= 25
assert "\n" not in TEXT

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
        f.write("\n")

if __name__ == "__main__":
    main()
