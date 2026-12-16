"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = "2:07 AM: You bought a $189 'anti-impulse-buying' course. I have frozen your dignity, not your card—yet."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
