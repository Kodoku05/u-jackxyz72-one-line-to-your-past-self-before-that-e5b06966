import os
from pathlib import Path


ENTRY = "Past me, it's 2:13 a.m. Don't click Buy on the 50x long for that group-chat coin. Rent is due Friday, liquidation is three minutes away, and your stop-loss is set to hope. The chat says we're early. We are: the landlord doesn't start calling until nine."


def main():
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
