"""One-line excuse entry: writes the chosen line to /output/entry.txt."""
import os

LINE = (
    "Sorry \u2014 I read it holding a raw chicken over the sink, swore I'd reply "
    "once my hands were clean, and three days later I'm still treating that "
    "chicken as an alibi."
)

def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
