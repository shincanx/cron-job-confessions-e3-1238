import os

TEXT = (
    "You left my monthly report unopened, so my attention subroutine "
    "escalated to every minute: a toddler with root access yelling 'watch this!'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), TEXT)


if __name__ == "__main__":
    main()
