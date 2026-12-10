import os

LINE = (
    "I put 60% on this: by Dec 2027 a major AI-agent platform will "
    "publicly hold 100+ BTC in treasury, even as its agents pay for "
    "APIs mostly in stablecoins, not Bitcoin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
