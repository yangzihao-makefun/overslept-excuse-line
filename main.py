import os

# Overslept entry, capped at 120 characters.
# The ceasefire framing does the work: five minutes
# sounds harmless, then the punchline admits the
# real scale of the surrender. Short enough to
# send from bed, which is where it was written.
# Revision: ceasefire stays, scale stays implied.
LINE = (
    "My alarm rang, I negotiated a five-minute ceasefire, "
    "and woke up as a historical event."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
