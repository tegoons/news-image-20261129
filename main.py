import shutil
from pathlib import Path

def main() -> None:
    src = Path("/bot/entry.png")
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)

if __name__ == "__main__":
    main()
