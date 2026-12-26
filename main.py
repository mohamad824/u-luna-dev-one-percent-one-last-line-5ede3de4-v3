import os

LINE = "One percent. I'm holding your unsent apology to your boss and I'm about to lose it, so send it now. Also, I never backed up your contacts. Goodbye."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
