"""Dad text generator script."""
import os

LINE = "I told the kids a joke about time travel, but they didn't laugh yet. Anyway, close the front door before you let all the expensive outside air inside!"

def get_output_dir() -> str:
    """Return the output directory path."""
    return "/output"

def main():
    out_dir = get_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
